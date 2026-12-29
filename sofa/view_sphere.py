import os
import numpy as np
import Sofa

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MESH = os.path.join(PROJECT, "meshes", "object", "sphere.npz")


def createScene(root):
    root.dt = 0.01
    root.gravity = [0.0, 0.0, 0.0]
    root.addObject("RequiredPlugin", pluginName=[
        "Sofa.Component.IO.Mesh",
        "Sofa.Component.Mapping.Linear",
        "Sofa.Component.StateContainer",
        "Sofa.Component.Topology.Container.Constant",
        "Sofa.Component.Visual",
        "Sofa.GL.Component.Rendering3D",
    ])
    root.addObject("VisualStyle", displayFlags="showVisualModels showWireframe")
    root.addObject("InteractiveCamera", position=[0.10, -0.10, 0.03],
                   lookAt=[0.0, 0.0, 0.0], zNear=0.001, zFar=2.0)

    data = np.load(MESH)
    sphere = root.addChild("sphere")
    sphere.addObject("TetrahedronSetTopologyContainer", name="topology",
                     position=data["nodes"].tolist(),
                     tetrahedra=data["tets"].tolist())
    sphere.addObject("MechanicalObject", name="dofs", template="Vec3",
                     position=data["nodes"].tolist())

    vis = sphere.addChild("visual")
    vis.addObject("MeshTopology", name="surf",
                  position=data["skin_nodes"].tolist(),
                  triangles=data["skin_tris"].tolist())
    vis.addObject("OglModel", src="@surf", color=[0.6, 0.9, 0.2, 0.85])
    vis.addObject("IdentityMapping")
    return root