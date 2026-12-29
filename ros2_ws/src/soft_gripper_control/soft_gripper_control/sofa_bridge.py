"""Passes messages between ROS 2 topics and the SOFA scene (UDP, localhost)."""
import json
import socket

import rclpy
from geometry_msgs.msg import PoseStamped, TwistStamped
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rosgraph_msgs.msg import Clock
from soft_gripper_interfaces.msg import GripperState, PressureCommand
from std_msgs.msg import Bool, Float64MultiArray

LISTEN = ("127.0.0.1", 50051)
SOFA = ("127.0.0.1", 50052)

ARRAYS = {
    "pressure": "/gripper/pressure_state",           # Pa, one per finger
    "contact_forces": "/gripper/contact_forces",     # N, normal, per finger
    "deformation": "/gripper/finger_deformation",    # m, tip displacement
}


class SofaBridge(Node):

    def __init__(self):
        super().__init__("sofa_bridge")
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.bind(LISTEN)
        self.socket.setblocking(False)
        self.arrays = {key: self.create_publisher(Float64MultiArray, topic, 10)
                       for key, topic in ARRAYS.items()}
        self.pose = self.create_publisher(PoseStamped, "/object/pose", 10)
        self.twist = self.create_publisher(TwistStamped, "/object/velocity", 10)
        self.held = self.create_publisher(Bool, "/gripper/grasp_state", 10)
        self.clock = self.create_publisher(Clock, "/clock", 10)
        self.state = self.create_publisher(GripperState, "/gripper/state", 100)
        self.create_subscription(PressureCommand, "/gripper/pressure_command",
                                 self.on_command, 10)
        self.create_timer(0.001, self.poll)
        self.connected = False

    def on_command(self, msg):
        data = {"step": msg.step, "pressure": [float(v) for v in msg.pressure]}
        self.socket.sendto(json.dumps(data).encode(), SOFA)

    def poll(self):
        while True:
            try:
                state = json.loads(self.socket.recv(4096))
            except BlockingIOError:
                return
            self.publish(state)

    def publish(self, state):
        if not self.connected:
            self.get_logger().info("Receiving measurements from SOFA")
            self.connected = True
        clock = Clock()                       # simulation time, not wall time
        seconds = int(state["time"])
        clock.clock.sec = seconds
        clock.clock.nanosec = int((state["time"] - seconds) * 1e9)
        self.clock.publish(clock)

        for key, publisher in self.arrays.items():
            publisher.publish(Float64MultiArray(data=state[key]))

        pose = PoseStamped()
        pose.header.stamp, pose.header.frame_id = clock.clock, "world"
        p = pose.pose.position
        p.x, p.y, p.z = state["position"]
        self.pose.publish(pose)

        twist = TwistStamped()
        twist.header = pose.header
        v = twist.twist.linear
        v.x, v.y, v.z = state["velocity"]
        self.twist.publish(twist)

        self.held.publish(Bool(data=state["held"]))

        full = GripperState()
        full.header = pose.header
        full.step = state["step"]
        full.time_step = state["dt"]
        full.pressure = state["pressure"]
        full.contact_force = state["contact_forces"]
        full.deformation = state["deformation"]
        full.position = pose.pose.position
        full.velocity = v
        full.held = state["held"]
        self.state.publish(full)


def main():
    rclpy.init()
    try:
        rclpy.spin(SofaBridge())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
