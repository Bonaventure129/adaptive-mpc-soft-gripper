// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice
#include "soft_gripper_interfaces/msg/detail/pressure_command__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
soft_gripper_interfaces__msg__PressureCommand__init(soft_gripper_interfaces__msg__PressureCommand * msg)
{
  if (!msg) {
    return false;
  }
  // step
  // pressure
  return true;
}

void
soft_gripper_interfaces__msg__PressureCommand__fini(soft_gripper_interfaces__msg__PressureCommand * msg)
{
  if (!msg) {
    return;
  }
  // step
  // pressure
}

bool
soft_gripper_interfaces__msg__PressureCommand__are_equal(const soft_gripper_interfaces__msg__PressureCommand * lhs, const soft_gripper_interfaces__msg__PressureCommand * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // step
  if (lhs->step != rhs->step) {
    return false;
  }
  // pressure
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->pressure[i] != rhs->pressure[i]) {
      return false;
    }
  }
  return true;
}

bool
soft_gripper_interfaces__msg__PressureCommand__copy(
  const soft_gripper_interfaces__msg__PressureCommand * input,
  soft_gripper_interfaces__msg__PressureCommand * output)
{
  if (!input || !output) {
    return false;
  }
  // step
  output->step = input->step;
  // pressure
  for (size_t i = 0; i < 3; ++i) {
    output->pressure[i] = input->pressure[i];
  }
  return true;
}

soft_gripper_interfaces__msg__PressureCommand *
soft_gripper_interfaces__msg__PressureCommand__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  soft_gripper_interfaces__msg__PressureCommand * msg = (soft_gripper_interfaces__msg__PressureCommand *)allocator.allocate(sizeof(soft_gripper_interfaces__msg__PressureCommand), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(soft_gripper_interfaces__msg__PressureCommand));
  bool success = soft_gripper_interfaces__msg__PressureCommand__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
soft_gripper_interfaces__msg__PressureCommand__destroy(soft_gripper_interfaces__msg__PressureCommand * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    soft_gripper_interfaces__msg__PressureCommand__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
soft_gripper_interfaces__msg__PressureCommand__Sequence__init(soft_gripper_interfaces__msg__PressureCommand__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  soft_gripper_interfaces__msg__PressureCommand * data = NULL;

  if (size) {
    if (size > SIZE_MAX / sizeof(soft_gripper_interfaces__msg__PressureCommand)) {
      return false;
    }
    data = (soft_gripper_interfaces__msg__PressureCommand *)allocator.zero_allocate(size, sizeof(soft_gripper_interfaces__msg__PressureCommand), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = soft_gripper_interfaces__msg__PressureCommand__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        soft_gripper_interfaces__msg__PressureCommand__fini(&data[i - 1]);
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
soft_gripper_interfaces__msg__PressureCommand__Sequence__fini(soft_gripper_interfaces__msg__PressureCommand__Sequence * array)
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
      soft_gripper_interfaces__msg__PressureCommand__fini(&array->data[i]);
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

soft_gripper_interfaces__msg__PressureCommand__Sequence *
soft_gripper_interfaces__msg__PressureCommand__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  soft_gripper_interfaces__msg__PressureCommand__Sequence * array = (soft_gripper_interfaces__msg__PressureCommand__Sequence *)allocator.allocate(sizeof(soft_gripper_interfaces__msg__PressureCommand__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = soft_gripper_interfaces__msg__PressureCommand__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
soft_gripper_interfaces__msg__PressureCommand__Sequence__destroy(soft_gripper_interfaces__msg__PressureCommand__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    soft_gripper_interfaces__msg__PressureCommand__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
soft_gripper_interfaces__msg__PressureCommand__Sequence__are_equal(const soft_gripper_interfaces__msg__PressureCommand__Sequence * lhs, const soft_gripper_interfaces__msg__PressureCommand__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!soft_gripper_interfaces__msg__PressureCommand__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
soft_gripper_interfaces__msg__PressureCommand__Sequence__copy(
  const soft_gripper_interfaces__msg__PressureCommand__Sequence * input,
  soft_gripper_interfaces__msg__PressureCommand__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    if (input->size > SIZE_MAX / sizeof(soft_gripper_interfaces__msg__PressureCommand)) {
      return false;
    }
    const size_t allocation_size =
      input->size * sizeof(soft_gripper_interfaces__msg__PressureCommand);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    soft_gripper_interfaces__msg__PressureCommand * data =
      (soft_gripper_interfaces__msg__PressureCommand *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!soft_gripper_interfaces__msg__PressureCommand__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          soft_gripper_interfaces__msg__PressureCommand__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!soft_gripper_interfaces__msg__PressureCommand__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
