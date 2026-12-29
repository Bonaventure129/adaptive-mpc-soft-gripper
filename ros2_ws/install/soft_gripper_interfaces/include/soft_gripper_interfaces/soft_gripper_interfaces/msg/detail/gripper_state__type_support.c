// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from soft_gripper_interfaces:msg/GripperState.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "soft_gripper_interfaces/msg/detail/gripper_state__rosidl_typesupport_introspection_c.h"
#include "soft_gripper_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "soft_gripper_interfaces/msg/detail/gripper_state__functions.h"
#include "soft_gripper_interfaces/msg/detail/gripper_state__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `position`
#include "geometry_msgs/msg/point.h"
// Member `position`
#include "geometry_msgs/msg/detail/point__rosidl_typesupport_introspection_c.h"
// Member `velocity`
#include "geometry_msgs/msg/vector3.h"
// Member `velocity`
#include "geometry_msgs/msg/detail/vector3__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  soft_gripper_interfaces__msg__GripperState__init(message_memory);
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_fini_function(void * message_memory)
{
  soft_gripper_interfaces__msg__GripperState__fini(message_memory);
}

size_t soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__size_function__GripperState__pressure(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__pressure(
  const void * untyped_member, size_t index)
{
  const double * member =
    (const double *)(untyped_member);
  return &member[index];
}

void * soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__pressure(
  void * untyped_member, size_t index)
{
  double * member =
    (double *)(untyped_member);
  return &member[index];
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__fetch_function__GripperState__pressure(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__pressure(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__assign_function__GripperState__pressure(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__pressure(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

size_t soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__size_function__GripperState__contact_force(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__contact_force(
  const void * untyped_member, size_t index)
{
  const double * member =
    (const double *)(untyped_member);
  return &member[index];
}

void * soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__contact_force(
  void * untyped_member, size_t index)
{
  double * member =
    (double *)(untyped_member);
  return &member[index];
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__fetch_function__GripperState__contact_force(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__contact_force(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__assign_function__GripperState__contact_force(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__contact_force(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

size_t soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__size_function__GripperState__deformation(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__deformation(
  const void * untyped_member, size_t index)
{
  const double * member =
    (const double *)(untyped_member);
  return &member[index];
}

void * soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__deformation(
  void * untyped_member, size_t index)
{
  double * member =
    (double *)(untyped_member);
  return &member[index];
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__fetch_function__GripperState__deformation(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__deformation(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__assign_function__GripperState__deformation(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__deformation(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

static rosidl_typesupport_introspection_c__MessageMember soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_member_array[9] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "step",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, step),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "time_step",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, time_step),  // bytes offset in struct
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
    offsetof(soft_gripper_interfaces__msg__GripperState, pressure),  // bytes offset in struct
    NULL,  // default value
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__size_function__GripperState__pressure,  // size() function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__pressure,  // get_const(index) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__pressure,  // get(index) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__fetch_function__GripperState__pressure,  // fetch(index, &value) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__assign_function__GripperState__pressure,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "contact_force",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, contact_force),  // bytes offset in struct
    NULL,  // default value
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__size_function__GripperState__contact_force,  // size() function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__contact_force,  // get_const(index) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__contact_force,  // get(index) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__fetch_function__GripperState__contact_force,  // fetch(index, &value) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__assign_function__GripperState__contact_force,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "deformation",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, deformation),  // bytes offset in struct
    NULL,  // default value
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__size_function__GripperState__deformation,  // size() function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_const_function__GripperState__deformation,  // get_const(index) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__get_function__GripperState__deformation,  // get(index) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__fetch_function__GripperState__deformation,  // fetch(index, &value) function pointer
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__assign_function__GripperState__deformation,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, position),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "velocity",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, velocity),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "held",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(soft_gripper_interfaces__msg__GripperState, held),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_members = {
  "soft_gripper_interfaces__msg",  // message namespace
  "GripperState",  // message name
  9,  // number of fields
  sizeof(soft_gripper_interfaces__msg__GripperState),
  false,  // has_any_key_member_
  soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_member_array,  // message members
  soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_init_function,  // function to initialize message memory (memory has to be allocated)
  soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_type_support_handle = {
  0,
  &soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_members,
  get_message_typesupport_handle_function,
  &soft_gripper_interfaces__msg__GripperState__get_type_hash,
  &soft_gripper_interfaces__msg__GripperState__get_type_description,
  &soft_gripper_interfaces__msg__GripperState__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_soft_gripper_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, soft_gripper_interfaces, msg, GripperState)() {
  soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_member_array[6].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Point)();
  soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_member_array[7].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Vector3)();
  if (!soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_type_support_handle.typesupport_identifier) {
    soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &soft_gripper_interfaces__msg__GripperState__rosidl_typesupport_introspection_c__GripperState_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
