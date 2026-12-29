// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "soft_gripper_interfaces/msg/detail/pressure_command__rosidl_typesupport_introspection_c.h"
#include "soft_gripper_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "soft_gripper_interfaces/msg/detail/pressure_command__functions.h"
#include "soft_gripper_interfaces/msg/detail/pressure_command__struct.h"


#ifdef __cplusplus
extern "C"
{
#endif

void soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  soft_gripper_interfaces__msg__PressureCommand__init(message_memory);
}

void soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_fini_function(void * message_memory)
{
  soft_gripper_interfaces__msg__PressureCommand__fini(message_memory);
}

size_t soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__size_function__PressureCommand__pressure(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__get_const_function__PressureCommand__pressure(
  const void * untyped_member, size_t index)
{
  const double * member =
    (const double *)(untyped_member);
  return &member[index];
}

void * soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__get_function__PressureCommand__pressure(
  void * untyped_member, size_t index)
{
  double * member =
    (double *)(untyped_member);
  return &member[index];
}

void soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__fetch_function__PressureCommand__pressure(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__get_const_function__PressureCommand__pressure(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__assign_function__PressureCommand__pressure(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__get_function__PressureCommand__pressure(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

static rosidl_typesupport_introspection_c__MessageMember soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_member_array[2] = {
  {
    "step",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__PressureCommand, step),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "pressure",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__PressureCommand, pressure),  // bytes offset in struct
    NULL,  // default value
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__size_function__PressureCommand__pressure,  // size() function pointer
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__get_const_function__PressureCommand__pressure,  // get_const(index) function pointer
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__get_function__PressureCommand__pressure,  // get(index) function pointer
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__fetch_function__PressureCommand__pressure,  // fetch(index, &value) function pointer
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__assign_function__PressureCommand__pressure,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_members = {
  "soft_gripper_interfaces__msg",  // message namespace
  "PressureCommand",  // message name
  2,  // number of fields
  sizeof(soft_gripper_interfaces__msg__PressureCommand),
  false,  // has_any_key_member_
  soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_member_array,  // message members
  soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_init_function,  // function to initialize message memory (memory has to be allocated)
  soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_type_support_handle = {
  0,
  &soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_members,
  get_message_typesupport_handle_function,
  &soft_gripper_interfaces__msg__PressureCommand__get_type_hash,
  &soft_gripper_interfaces__msg__PressureCommand__get_type_description,
  &soft_gripper_interfaces__msg__PressureCommand__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_soft_gripper_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, soft_gripper_interfaces, msg, PressureCommand)() {
  if (!soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_type_support_handle.typesupport_identifier) {
    soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &soft_gripper_interfaces__msg__PressureCommand__rosidl_typesupport_introspection_c__PressureCommand_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
