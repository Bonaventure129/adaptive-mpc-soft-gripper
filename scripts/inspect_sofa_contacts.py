"""Read-only SOFA scene, contact-field, live-value, and hierarchy inspection helper."""
import numpy as np
import Sofa

_CONTACT_FIELD_KEYWORDS = (
    "collision", "contact", "constraint", "element", "point", "pair",
    "index", "indices", "normal", "force", "lambda", "group", "model",
    "mapping", "listener", "id", "rhs", "tol", "mu",
)


def _read_data(obj, field_name):
    try:
        data = getattr(obj, field_name)
        return data.value
    except Exception as exc:
        return f"Unavailable: {exc}"


def _read_data_summary(obj, field_name, max_items=8):
    val = _read_data(obj, field_name)
    if isinstance(val, str) and val.startswith("Unavailable:"):
        return val
    if hasattr(val, "shape"):
        arr = np.asarray(val)
        flat = arr.ravel()
        preview = flat[:max_items].tolist()
        suffix = "..." if flat.size > max_items else ""
        return f"shape={arr.shape}, dtype={arr.dtype}, head={preview}{suffix}"
    if isinstance(val, (list, tuple)):
        preview = val[:max_items]
        suffix = "..." if len(val) > max_items else ""
        return f"len={len(val)}, head={preview}{suffix}"
    return repr(val)


def _object_type_name(obj):
    for attr in ("getTypeName", "getClassName"):
        fn = getattr(obj, attr, None)
        if callable(fn):
            try:
                val = fn()
                if val:
                    return str(val)
            except Exception:
                pass
    return type(obj).__name__


def _data_field_names(obj):
    names = []
    seen = set()

    def _add(fname):
        if fname and fname not in seen:
            seen.add(fname)
            names.append(fname)

    get_fields = getattr(obj, "getDataFields", None)
    if callable(get_fields):
        try:
            for d in get_fields():
                _add(getattr(d, "name", None))
        except Exception:
            pass

    data = getattr(obj, "__data__", None)
    if data is not None:
        try:
            for fname in data.keys():
                _add(fname)
        except Exception:
            pass

    try:
        for k in dir(obj):
            if k.startswith("_"):
                continue
            try:
                attr = getattr(obj, k)
            except Exception:
                continue
            if not callable(attr):
                _add(k)
    except Exception:
        pass

    return names


def _node_path(path_parts):
    return "/".join(path_parts) if path_parts else "<none>"


def _collect_nodes_recursive(node, out, path_parts=None):
    current_parts = (path_parts or []) + [node.getName()]
    parent_path = _node_path(path_parts or [])
    out.append((node, current_parts, parent_path))
    for child in node.children:
        _collect_nodes_recursive(child, out, current_parts)


def _collect_candidate_mechs(node, path_parts, is_root_node, out, include_self=True):
    """Collect candidate MechanicalObjects without treating root descendants as partners."""
    node_path = _node_path(path_parts)
    if include_self:
        for obj in node.objects:
            if _object_type_name(obj) == "MechanicalObject":
                role = (
                    "candidate_root_self_mech (unverified partner)"
                    if is_root_node
                    else "candidate_self_mech (unverified partner)"
                )
                out.append((node_path, obj, role))
    for child in node.children:
        child_parts = path_parts + [child.getName()]
        child_path = _node_path(child_parts)
        for obj in child.objects:
            if _object_type_name(obj) == "MechanicalObject":
                role = (
                    "candidate_root_child_mech (unverified partner)"
                    if is_root_node
                    else "candidate_pair_child_mech (unverified partner)"
                )
                out.append((child_path, obj, role))
        for grand in child.children:
            _collect_candidate_mechs(
                grand,
                child_parts + [grand.getName()],
                is_root_node=False,
                out=out,
                include_self=True,
            )


def _classify_witness_distance_m(dist_m):
    if dist_m <= 1e-4:
        return "sub-0.1mm heuristic proximity match (not proof of node ID)"
    if dist_m <= 2.5e-3:
        return "geometric proximity candidate (heuristic; does not prove contact)"
    return "no reliable proximity correspondence (heuristic)"


def _normalize_finger_dofs(finger_contact_dofs):
    entries = []
    if finger_contact_dofs is None:
        return entries
    if isinstance(finger_contact_dofs, dict):
        items = list(finger_contact_dofs.items())
    else:
        items = [(f"finger{i}", d) for i, d in enumerate(finger_contact_dofs)]

    for label, dof in items:
        if dof is None:
            continue
        try:
            arr = np.asarray(dof.position.value, dtype=float)
            if arr.ndim == 2 and arr.shape[1] == 3 and len(arr) > 0:
                entries.append((str(label), arr))
        except Exception as exc:
            entries.append((str(label), f"unavailable ({exc})"))
    return entries


def _batched_min_distances(src_pos, ref_pos, batch_size=256):
    """Compute per-point nearest-neighbor distances in bounded-memory batches."""
    n_src = len(src_pos)
    out = np.empty(n_src, dtype=float)
    ref_sq = np.sum(ref_pos * ref_pos, axis=1)
    for start in range(0, n_src, batch_size):
        end = min(start + batch_size, n_src)
        chunk = src_pos[start:end]
        chunk_sq = np.sum(chunk * chunk, axis=1)[:, None]
        d2 = chunk_sq + ref_sq[None, :] - 2.0 * (chunk @ ref_pos.T)
        np.maximum(d2, 0.0, out=d2)
        out[start:end] = np.sqrt(d2.min(axis=1))
    return out


def _print_nn_summary(p_pair, ref_pos, ref_label, batch_size=256):
    nn_mm = _batched_min_distances(p_pair, ref_pos, batch_size=batch_size) * 1e3
    d_min = float(np.min(nn_mm))
    d_med = float(np.median(nn_mm))
    d_p95 = float(np.percentile(nn_mm, 95))
    cls_med = _classify_witness_distance_m(d_med * 1e-3)
    print(
        f"    heuristic_nn_summary {ref_label}: n={len(nn_mm)} "
        f"min={d_min:.4f}mm med={d_med:.4f}mm p95={d_p95:.4f}mm | {cls_med}"
    )


def _print_dynamic_object_fields(obj, indent="    "):
    fields = _data_field_names(obj)
    matched = [
        f for f in fields
        if any(kw in f.lower() for kw in _CONTACT_FIELD_KEYWORDS)
    ]
    print(f"{indent}fields_all ({len(fields)}): {fields}")
    print(f"{indent}fields_matched ({len(matched)}/{len(fields)}): {matched}")
    for fname in matched:
        print(f"{indent}  {fname}: {_read_data_summary(obj, fname)}")


def inspect_node(node, depth=0, candidates=None, path_parts=None):
    indent = "  " * depth
    current_parts = (path_parts or []) + [node.getName()]
    node_name = node.getName()
    node_path = _node_path(current_parts)
    print(f"\n{indent}NODE: {node_name}  (PATH: {node_path})")

    for obj in node.objects:
        obj_name = obj.getName()
        type_name = _object_type_name(obj)
        print(f"{indent}  OBJECT: {obj_name}")
        print(f"{indent}  TYPE: {type_name}")

        try:
            fields = _data_field_names(obj)
            print(f"{indent}  DATA FIELDS: {fields}")
        except Exception as exc:
            fields = []
            print(f"{indent}  Could not inspect fields: {exc}")

        if candidates is not None:
            hay = f"{obj_name} {type_name}".lower()
            if any(k in hay for k in (
                "collision", "contact", "constraint", "solver",
                "listener", "detection", "response", "bvh", "brute"
            )):
                candidates.append((node_path, obj_name, type_name, fields))

    for child in node.children:
        inspect_node(child, depth + 1, candidates=candidates, path_parts=current_parts)


def inspect_contacts(root, label="scene"):
    candidates = []
    print(f"\n========== SOFA CONTACT INSPECTION ({label}) ==========")
    print(f"Root node: {root.getName()}")
    inspect_node(root, candidates=candidates)

    print("\n--- Candidate Collision / Constraint / Solver Objects ---")
    for node_path, obj_name, type_name, fields in candidates:
        interesting = [
            f for f in fields
            if any(t in f.lower() for t in (
                "contact", "constraint", "force", "lambda", "normal",
                "position", "point", "pair", "element", "mapping", "listener"
            ))
        ]
        print(f"  [{node_path}] {obj_name} ({type_name}) -> {interesting}")

    print("========== END INSPECTION ==========\n")


def inspect_live_contact(root, solver=None, label="live_contact"):
    obj_solver = solver
    if obj_solver is None and hasattr(root, "getObject"):
        obj_solver = root.getObject("BlockGaussSeidelConstraintSolver")

    print(f"\n=== LIVE CONTACT INSPECTION ({label}) ===")
    print("=== SOLVER ===")
    if obj_solver is None:
        print("Solver object not found")
    else:
        for field in (
            "currentNumConstraints",
            "currentNumConstraintGroups",
            "constraintForces",
        ):
            val = _read_data(obj_solver, field)
            if field == "constraintForces" and hasattr(val, "__len__"):
                print(f"{field}: len={len(val)}, value={val}")
            else:
                print(f"{field}: {val}")

    print("\n=== COLLISION MODELS ===")
    for node_name in ("finger0", "finger1", "finger2", "sphere"):
        node = root.getChild(node_name)
        if node is None:
            print("Missing node:", node_name)
            continue

        collision = node.getChild("contact")
        if collision is None:
            collision = node.getChild("collision")
        if collision is None:
            print("No collision child:", node_name)
            continue

        for obj in collision.objects:
            type_name = _object_type_name(obj)
            if "CollisionModel" not in type_name:
                continue
            print(
                node_name,
                type_name,
                "contacts:",
                _read_data(obj, "numberOfContacts"),
                "distance:",
                _read_data(obj, "contactDistance"),
            )
    print("=== END LIVE CONTACT INSPECTION ===\n")


def inspect_contact_hierarchy(root, label="hierarchy"):
    """Print contact/constraint nodes, full paths, complete/filtered fields, and DOFs."""
    print(f"\n=== DYNAMIC CONTACT HIERARCHY ({label}) ===")

    nodes = []
    _collect_nodes_recursive(root, nodes)

    matched_any = False
    for node, path_parts, parent_path in nodes:
        objects = list(node.objects)
        relevant = [
            obj for obj in objects
            if any(
                key in _object_type_name(obj)
                for key in ("FrictionContact", "UnilateralLagrangianConstraint")
            )
        ]
        if not relevant:
            continue

        matched_any = True
        is_root_node = len(path_parts) == 1
        node_path = _node_path(path_parts)
        print(f"\nNODE: {node.getName()}")
        print(f"  PATH: {node_path}")
        print(f"  PARENT_PATH: {parent_path}")

        for obj in relevant:
            print(f"  OBJECT: {obj.getName()} ({_object_type_name(obj)})")
            _print_dynamic_object_fields(obj, indent="    ")

        mech_entries = []
        _collect_candidate_mechs(
            node, path_parts, is_root_node=is_root_node, out=mech_entries, include_self=True
        )

        for mech_path, mech, role in mech_entries:
            mech_type = _object_type_name(mech)
            print(
                f"  CANDIDATE_MECH [{role}] type={mech_type} "
                f"name={mech.getName()} PATH={mech_path}"
            )
            for field in ("position", "lambda", "constraint_dx", "solution", "RHS"):
                print(f"    {field}: {_read_data_summary(mech, field)}")

    if not matched_any:
        print("No FrictionContact or UnilateralLagrangianConstraint nodes found.")
    print("\n=== END DYNAMIC CONTACT HIERARCHY ===\n")


def inspect_contact_pairs(
    root,
    sphere_col_dofs=None,
    finger_contact_dofs=None,
    label="pairs",
):
    """Inspect contact-bearing nodes with complete/filtered fields and NN summaries."""
    print(f"\n=== CONTACT PAIR & CONSTRAINT INDEX INSPECTION ({label}) ===")

    all_nodes = []
    _collect_nodes_recursive(root, all_nodes)

    skin_pos = None
    if sphere_col_dofs is not None:
        try:
            arr = np.asarray(sphere_col_dofs.position.value, dtype=float)
            if arr.ndim == 2 and arr.shape[1] == 3 and len(arr) > 0:
                skin_pos = arr
        except Exception as exc:
            print(f"Could not read sphere_col_dofs positions: {exc}")

    finger_entries = _normalize_finger_dofs(finger_contact_dofs)
    for label_f, val_f in finger_entries:
        if isinstance(val_f, str):
            print(f"Could not read {label_f} contact positions: {val_f}")

    for node, path_parts, parent_path in all_nodes:
        objs = list(node.objects)
        friction_objs = [o for o in objs if "FrictionContact" in _object_type_name(o)]
        unilateral_objs = [
            o for o in objs if "UnilateralLagrangianConstraint" in _object_type_name(o)
        ]
        if not friction_objs and not unilateral_objs:
            continue

        is_root_node = len(path_parts) == 1
        node_path = _node_path(path_parts)
        print(f"\nNODE: {node.getName()}")
        print(f"  PATH: {node_path}")
        print(f"  PARENT_PATH: {parent_path}")

        for o in friction_objs + unilateral_objs:
            print(f"  OBJECT: {o.getName()} ({_object_type_name(o)})")
            _print_dynamic_object_fields(o, indent="    ")

        mech_targets = []
        _collect_candidate_mechs(
            node, path_parts, is_root_node=is_root_node, out=mech_targets, include_self=True
        )

        for mech_path, mech, role in mech_targets:
            mech_type = _object_type_name(mech)
            print(
                f"  Mech [{role}] type={mech_type} "
                f"path={mech_path}:{mech.getName()} | "
                f"pos={_read_data_summary(mech, 'position')} | "
                f"lambda={_read_data_summary(mech, 'lambda')}"
            )
            try:
                p_pair = np.asarray(mech.position.value, dtype=float)
                if p_pair.ndim != 2 or p_pair.shape[1] != 3 or len(p_pair) == 0:
                    continue
                if skin_pos is not None:
                    _print_nn_summary(p_pair, skin_pos, "sphere_skin_nodes")
                for label_f, f_pos in finger_entries:
                    if isinstance(f_pos, np.ndarray):
                        _print_nn_summary(p_pair, f_pos, f"{label_f}_contact_nodes")
            except Exception as exc:
                print(f"    correspondence check skipped: {exc}")

    print("=== END CONTACT PAIR INSPECTION ===\n")