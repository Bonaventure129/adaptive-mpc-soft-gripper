"""Live plots of pressure, contact force and object height."""
import time

import matplotlib.pyplot as plt
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from soft_gripper_interfaces.msg import GripperState

COLOURS = ["tab:blue", "tab:orange", "tab:green"]


class Dashboard(Node):

    def __init__(self):
        super().__init__("dashboard")
        self.save_path = self.declare_parameter("save_path", "").value
        self.rows, self.step, self.changed = [], -1, False
        self.create_subscription(GripperState, "/gripper/state",
                                 self.on_state, 100)
        self.figure, axes = plt.subplots(3, 1, sharex=True, figsize=(7, 8))
        titles = ["Pressure (kPa)", "Normal contact force (N)",
                  "Object height (mm)"]
        for axis, title in zip(axes, titles):
            axis.set_ylabel(title)
            axis.grid(True, alpha=0.3)
        axes[2].set_xlabel("Simulation time (s)")
        self.lines = [axis.plot([], [], color=colour, label=f"finger {i}")[0]
                      for axis in axes[:2]
                      for i, colour in enumerate(COLOURS)]
        self.lines.append(axes[2].plot([], [], color="black")[0])
        axes[0].legend(loc="upper left")
        self.axes = axes

    def on_state(self, state):
        if state.step < self.step:          # SOFA was restarted
            self.rows = []
        if state.step == self.step:         # a resent state
            return
        self.step, self.changed = state.step, True
        t = state.header.stamp.sec + state.header.stamp.nanosec * 1e-9
        self.rows.append([t, *(state.pressure / 1000.0),
                          *state.contact_force, state.position.z * 1000.0])

    def draw(self):
        if not self.changed:
            return
        self.changed = False
        columns = list(zip(*self.rows))
        for line, values in zip(self.lines, columns[1:]):
            line.set_data(columns[0], values)
        state = "step " + str(self.step)
        self.figure.suptitle(f"Soft gripper, {state}, t = {columns[0][-1]:.2f} s")
        for axis in self.axes:
            axis.relim()
            axis.autoscale_view()
        self.figure.canvas.draw_idle()       # without this the window stays blank
        if self.save_path:
            self.figure.savefig(self.save_path, dpi=110)


def main():
    rclpy.init()
    node = Dashboard()
    plt.show(block=False)
    last = 0.0
    try:
        while rclpy.ok() and plt.fignum_exists(node.figure.number):
            rclpy.spin_once(node, timeout_sec=0.02)
            if time.monotonic() - last > 0.5:
                node.draw()
                last = time.monotonic()
            node.figure.canvas.flush_events()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
