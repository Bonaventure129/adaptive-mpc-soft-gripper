// generated from rosidl_typesupport_fastrtps_c/resource/idl__rosidl_typesupport_fastrtps_c.h.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice
#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_


#include <stddef.h>
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "soft_gripper_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "soft_gripper_interfaces/msg/detail/pressure_command__struct.h"
#include "fastcdr/Cdr.h"

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
bool cdr_serialize_soft_gripper_interfaces__msg__PressureCommand(
  const soft_gripper_interfaces__msg__PressureCommand * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
bool cdr_deserialize_soft_gripper_interfaces__msg__PressureCommand(
  eprosima::fastcdr::Cdr &,
  soft_gripper_interfaces__msg__PressureCommand * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
size_t get_serialized_size_soft_gripper_interfaces__msg__PressureCommand(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
size_t max_serialized_size_soft_gripper_interfaces__msg__PressureCommand(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
bool cdr_serialize_key_soft_gripper_interfaces__msg__PressureCommand(
  const soft_gripper_interfaces__msg__PressureCommand * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
size_t get_serialized_size_key_soft_gripper_interfaces__msg__PressureCommand(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
size_t max_serialized_size_key_soft_gripper_interfaces__msg__PressureCommand(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_soft_gripper_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, soft_gripper_interfaces, msg, PressureCommand)();

#ifdef __cplusplus
}
#endif

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
