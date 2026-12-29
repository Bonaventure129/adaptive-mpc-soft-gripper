import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/ugbah-awele-bonaventure/soft_gripper_project/ros2_ws/install/soft_gripper_control'
