"""Answers each /gripper/state with one pressure command (lockstep).

This is a simple open-loop ramp. The adaptive MPC will replace compute().
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from soft_gripper_interfaces.msg import GripperState, PressureCommand


class PressureController(Node):

    def __init__(self):
        super().__init__("pressure_controller")
        self.target = self.declare_parameter(
            "target", [12000.0, 8000.0, 10000.0]).value      # Pa
        self.ramp_time = self.declare_parameter("ramp_time", 1.0).value  # s
        self.command = None
        self.publisher = self.create_publisher(
            PressureCommand, "/gripper/pressure_command", 10)
        self.create_subscription(GripperState, "/gripper/state",
                                 self.on_state, 10)

    def compute(self, state):
        # Use simulation time only, so that runs are repeatable
        time = state.header.stamp.sec + state.header.stamp.nanosec * 1e-9
        fraction = min((time + state.time_step) / self.ramp_time, 1.0)
        return [fraction * value for value in self.target]

    def on_state(self, state):
        # SOFA resends a state if a reply is lost: answer it the same way
        if self.command is None or state.step != self.command.step:
            self.command = PressureCommand(step=state.step,
                                           pressure=self.compute(state))
        self.publisher.publish(self.command)


def main():
    rclpy.init()
    try:
        rclpy.spin(PressureController())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
