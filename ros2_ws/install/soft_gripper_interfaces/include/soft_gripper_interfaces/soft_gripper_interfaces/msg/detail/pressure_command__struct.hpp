// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/pressure_command.hpp"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__STRUCT_HPP_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__soft_gripper_interfaces__msg__PressureCommand __attribute__((deprecated))
#else
# define DEPRECATED__soft_gripper_interfaces__msg__PressureCommand __declspec(deprecated)
#endif

namespace soft_gripper_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct PressureCommand_
{
  using Type = PressureCommand_<ContainerAllocator>;

  explicit PressureCommand_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->step = 0ul;
      std::fill<typename std::array<double, 3>::iterator, double>(this->pressure.begin(), this->pressure.end(), 0.0);
    }
  }

  explicit PressureCommand_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : pressure(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->step = 0ul;
      std::fill<typename std::array<double, 3>::iterator, double>(this->pressure.begin(), this->pressure.end(), 0.0);
    }
  }

  // field types and members
  using _step_type =
    uint32_t;
  _step_type step;
  using _pressure_type =
    std::array<double, 3>;
  _pressure_type pressure;

  // setters for named parameter idiom
  Type & set__step(
    const uint32_t & _arg)
  {
    this->step = _arg;
    return *this;
  }
  Type & set__pressure(
    const std::array<double, 3> & _arg)
  {
    this->pressure = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator> *;
  using ConstRawPtr =
    const soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__soft_gripper_interfaces__msg__PressureCommand
    std::shared_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__soft_gripper_interfaces__msg__PressureCommand
    std::shared_ptr<soft_gripper_interfaces::msg::PressureCommand_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PressureCommand_ & other) const
  {
    if (this->step != other.step) {
      return false;
    }
    if (this->pressure != other.pressure) {
      return false;
    }
    return true;
  }
  bool operator!=(const PressureCommand_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PressureCommand_

// alias to use template instance with default allocator
using PressureCommand =
  soft_gripper_interfaces::msg::PressureCommand_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace soft_gripper_interfaces

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__STRUCT_HPP_
