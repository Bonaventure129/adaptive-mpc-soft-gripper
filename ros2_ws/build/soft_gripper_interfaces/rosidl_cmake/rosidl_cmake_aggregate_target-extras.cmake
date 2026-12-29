# generated from rosidl_cmake/cmake/rosidl_cmake_aggregate_target-extras.cmake.in

# Create a convenience aggregate target soft_gripper_interfaces::soft_gripper_interfaces
# that links all generated interface targets, so downstream packages can use
# a single modern CMake target name instead of ${soft_gripper_interfaces_TARGETS}.
if(soft_gripper_interfaces_TARGETS AND NOT TARGET soft_gripper_interfaces::soft_gripper_interfaces)
  add_library(soft_gripper_interfaces::soft_gripper_interfaces INTERFACE IMPORTED)
  set_target_properties(soft_gripper_interfaces::soft_gripper_interfaces PROPERTIES
    INTERFACE_LINK_LIBRARIES "${soft_gripper_interfaces_TARGETS}")
endif()
