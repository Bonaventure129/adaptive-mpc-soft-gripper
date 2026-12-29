"""The grasp scene with pressure commands and measurements linked to ROS 2.

SOFA does not import rclpy. It exchanges small JSON messages over UDP on this
computer with the sofa_bridge ROS 2 node.
"""
import importlib
import json
import math
import os
import socket
import sys

import Sofa
import Sofa.Core

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SCENE_NAME = os.environ.get("GRIPPER_SCENE", "gripper_deformable")
grasp_scene = importlib.import_module(SCENE_NAME)

BRIDGE = ("127.0.0.1", 50051)        # SOFA sends measurements here
LISTEN = ("127.0.0.1", 50052)        # SOFA receives commands here


class RosLink(Sofa.Core.Controller):
    """Lockstep: SOFA sends state k, then waits for the command answering it."""

    def __init__(self, grasp, logger, **kwargs):
        Sofa.Core.Controller.__init__(self, **kwargs)
        self.grasp, self.logger = grasp, logger
        self.step = 0
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.bind(LISTEN)
        self.socket.settimeout(0.5)
        self.state = {
            "time": 0.0,
            "pressure": [0.0] * 3,
            "contact_forces": [0.0] * 3,
            "deformation": [0.0] * 3,
            "position": [0.0, 0.0, -grasp_scene.SPHERE_DEPTH],
            "velocity": [0.0] * 3,
            "held": False,
            "object_deformation_m": 0.0,
            "object_radial_compression_m": 0.0,
        }

    def exchange(self):
        """Send the current state until its matching command arrives."""
        message = json.dumps(dict(self.state, step=self.step,
                                  dt=grasp_scene.DT)).encode()
        waits = 0
        while True:
            self.socket.sendto(message, BRIDGE)
            try:
                while True:
                    reply = json.loads(self.socket.recv(4096))
                    values = reply["pressure"]
                    if (reply["step"] == self.step and len(values) == 3
                            and all(math.isfinite(v) for v in values)):
                        return values
            except socket.timeout:
                waits += 1
                if waits % 10 == 2:
                    print("Waiting for the bridge and controller...",
                          flush=True)

    def onAnimateBeginEvent(self, event):
        limit = grasp_scene.MAX_PRESSURE
        command = [min(max(v, 0.0), limit) for v in self.exchange()]
        for actuator, value in zip(self.grasp.pressures, command):
            actuator.value.value = [value]
        self.grasp.finger_pressures = command
        self.grasp.pressure = sum(command) / 3

    def onAnimateEndEvent(self, event):
        self.state = self.logger.latest
        self.step += 1


def createScene(root):
    default_prefix = (
        "ros2_deformable" if SCENE_NAME == "gripper_deformable" else "ros2"
    )
    run_name = os.environ.get("GRIPPER_RUN_NAME", default_prefix)
    dt = float(os.environ.get("GRIPPER_DT", grasp_scene.DT))
    object_young = float(
        os.environ.get("GRIPPER_OBJECT_YOUNG", grasp_scene.OBJECT_YOUNG)
    )

    grasp_scene.RUN_NAME = run_name
    grasp_scene.DT = dt
    grasp_scene.OBJECT_YOUNG = object_young

    grasp_scene.createScene(root)

    # Re-apply in case a scene module binds constants at import time
    logger = root.getObject("logger")
    if logger is not None:
        logger.dt = dt
    grasp = root.getObject("controller")
    root.addObject(RosLink(grasp, logger, name="rosLink"))
    return root