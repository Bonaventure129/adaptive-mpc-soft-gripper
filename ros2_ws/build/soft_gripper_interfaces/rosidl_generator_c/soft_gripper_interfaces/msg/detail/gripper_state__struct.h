// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from soft_gripper_interfaces:msg/GripperState.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/gripper_state.h"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__STRUCT_H_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"
// Member 'position'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'velocity'
#include "geometry_msgs/msg/detail/vector3__struct.h"

/// Struct defined in msg/GripperState in the package soft_gripper_interfaces.
/**
  * Everything measured after one simulation step, in one message
 */
typedef struct soft_gripper_interfaces__msg__GripperState
{
  /// simulation time
  std_msgs__msg__Header header;
  uint32_t step;
  /// s
  double time_step;
  /// Pa, applied during this step
  double pressure[3];
  /// N, normal force per finger
  double contact_force[3];
  /// m, fingertip displacement
  double deformation[3];
  /// object position, m
  geometry_msgs__msg__Point position;
  /// object velocity, m/s
  geometry_msgs__msg__Vector3 velocity;
  bool held;
} soft_gripper_interfaces__msg__GripperState;

// Struct for a sequence of soft_gripper_interfaces__msg__GripperState.
typedef struct soft_gripper_interfaces__msg__GripperState__Sequence
{
  soft_gripper_interfaces__msg__GripperState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} soft_gripper_interfaces__msg__GripperState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__STRUCT_H_
