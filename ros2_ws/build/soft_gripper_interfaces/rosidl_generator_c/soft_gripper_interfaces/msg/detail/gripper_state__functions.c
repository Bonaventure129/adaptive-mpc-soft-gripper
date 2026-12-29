// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from soft_gripper_interfaces:msg/GripperState.idl
// generated code does not contain a copyright notice
#include "soft_gripper_interfaces/msg/detail/gripper_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `position`
#include "geometry_msgs/msg/detail/point__functions.h"
// Member `velocity`
#include "geometry_msgs/msg/detail/vector3__functions.h"

bool
soft_gripper_interfaces__msg__GripperState__init(soft_gripper_interfaces__msg__GripperState * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    soft_gripper_interfaces__msg__GripperState__fini(msg);
    return false;
  }
  // step
  // time_step
  // pressure
  // contact_force
  // deformation
  // position
  if (!geometry_msgs__msg__Point__init(&msg->position)) {
    soft_gripper_interfaces__msg__GripperState__fini(msg);
    return false;
  }
  // velocity
  if (!geometry_msgs__msg__Vector3__init(&msg->velocity)) {
    soft_gripper_interfaces__msg__GripperState__fini(msg);
    return false;
  }
  // held
  return true;
}

void
soft_gripper_interfaces__msg__GripperState__fini(soft_gripper_interfaces__msg__GripperState * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // step
  // time_step
  // pressure
  // contact_force
  // deformation
  // position
  geometry_msgs__msg__Point__fini(&msg->position);
  // velocity
  geometry_msgs__msg__Vector3__fini(&msg->velocity);
  // held
}

bool
soft_gripper_interfaces__msg__GripperState__are_equal(const soft_gripper_interfaces__msg__GripperState * lhs, const soft_gripper_interfaces__msg__GripperState * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__are_equal(
      &(lhs->header), &(rhs->header)))
  {
    return false;
  }
  // step
  if (lhs->step != rhs->step) {
    return false;
  }
  // time_step
  if (lhs->time_step != rhs->time_step) {
    return false;
  }
  // pressure
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->pressure[i] != rhs->pressure[i]) {
      return false;
    }
  }
  // contact_force
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->contact_force[i] != rhs->contact_force[i]) {
      return false;
    }
  }
  // deformation
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->deformation[i] != rhs->deformation[i]) {
      return false;
    }
  }
  // position
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->position), &(rhs->position)))
  {
    return false;
  }
  // velocity
  if (!geometry_msgs__msg__Vector3__are_equal(
      &(lhs->velocity), &(rhs->velocity)))
  {
    return false;
  }
  // held
  if (lhs->held != rhs->held) {
    return false;
  }
  return true;
}

bool
soft_gripper_interfaces__msg__GripperState__copy(
  const soft_gripper_interfaces__msg__GripperState * input,
  soft_gripper_interfaces__msg__GripperState * output)
{
  if (!input || !output) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__copy(
      &(input->header), &(output->header)))
  {
    return false;
  }
  // step
  output->step = input->step;
  // time_step
  output->time_step = input->time_step;
  // pressure
  for (size_t i = 0; i < 3; ++i) {
    output->pressure[i] = input->pressure[i];
  }
  // contact_force
  for (size_t i = 0; i < 3; ++i) {
    output->contact_force[i] = input->contact_force[i];
  }
  // deformation
  for (size_t i = 0; i < 3; ++i) {
    output->deformation[i] = input->deformation[i];
  }
  // position
  if (!geometry_msgs__msg__Point__copy(
      &(input->position), &(output->position)))
  {
    return false;
  }
  // velocity
  if (!geometry_msgs__msg__Vector3__copy(
      &(input->velocity), &(output->velocity)))
  {
    return false;
  }
  // held
  output->held = input->held;
  return true;
}

soft_gripper_interfaces__msg__GripperState *
soft_gripper_interfaces__msg__GripperState__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  soft_gripper_interfaces__msg__GripperState * msg = (soft_gripper_interfaces__msg__GripperState *)allocator.allocate(sizeof(soft_gripper_interfaces__msg__GripperState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(soft_gripper_interfaces__msg__GripperState));
  bool success = soft_gripper_interfaces__msg__GripperState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
soft_gripper_interfaces__msg__GripperState__destroy(soft_gripper_interfaces__msg__GripperState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    soft_gripper_interfaces__msg__GripperState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
soft_gripper_interfaces__msg__GripperState__Sequence__init(soft_gripper_interfaces__msg__GripperState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  soft_gripper_interfaces__msg__GripperState * data = NULL;

  if (size) {
    if (size > SIZE_MAX / sizeof(soft_gripper_interfaces__msg__GripperState)) {
      return false;
    }
    data = (soft_gripper_interfaces__msg__GripperState *)allocator.zero_allocate(size, sizeof(soft_gripper_interfaces__msg__GripperState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = soft_gripper_interfaces__msg__GripperState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        soft_gripper_interfaces__msg__GripperState__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
soft_gripper_interfaces__msg__GripperState__Sequence__fini(soft_gripper_interfaces__msg__GripperState__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      soft_gripper_interfaces__msg__GripperState__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

soft_gripper_interfaces__msg__GripperState__Sequence *
soft_gripper_interfaces__msg__GripperState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  soft_gripper_interfaces__msg__GripperState__Sequence * array = (soft_gripper_interfaces__msg__GripperState__Sequence *)allocator.allocate(sizeof(soft_gripper_interfaces__msg__GripperState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = soft_gripper_interfaces__msg__GripperState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
soft_gripper_interfaces__msg__GripperState__Sequence__destroy(soft_gripper_interfaces__msg__GripperState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    soft_gripper_interfaces__msg__GripperState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
soft_gripper_interfaces__msg__GripperState__Sequence__are_equal(const soft_gripper_interfaces__msg__GripperState__Sequence * lhs, const soft_gripper_interfaces__msg__GripperState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!soft_gripper_interfaces__msg__GripperState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
soft_gripper_interfaces__msg__GripperState__Sequence__copy(
  const soft_gripper_interfaces__msg__GripperState__Sequence * input,
  soft_gripper_interfaces__msg__GripperState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    if (input->size > SIZE_MAX / sizeof(soft_gripper_interfaces__msg__GripperState)) {
      return false;
    }
    const size_t allocation_size =
      input->size * sizeof(soft_gripper_interfaces__msg__GripperState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    soft_gripper_interfaces__msg__GripperState * data =
      (soft_gripper_interfaces__msg__GripperState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!soft_gripper_interfaces__msg__GripperState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          soft_gripper_interfaces__msg__GripperState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!soft_gripper_interfaces__msg__GripperState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
