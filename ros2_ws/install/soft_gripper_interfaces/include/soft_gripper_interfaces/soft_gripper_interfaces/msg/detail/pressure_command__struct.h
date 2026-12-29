// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/pressure_command.h"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__STRUCT_H_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

/// Struct defined in msg/PressureCommand in the package soft_gripper_interfaces.
typedef struct soft_gripper_interfaces__msg__PressureCommand
{
  /// step of the state this command answers
  uint32_t step;
  /// Pa
  double pressure[3];
} soft_gripper_interfaces__msg__PressureCommand;

// Struct for a sequence of soft_gripper_interfaces__msg__PressureCommand.
typedef struct soft_gripper_interfaces__msg__PressureCommand__Sequence
{
  soft_gripper_interfaces__msg__PressureCommand * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} soft_gripper_interfaces__msg__PressureCommand__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__STRUCT_H_
