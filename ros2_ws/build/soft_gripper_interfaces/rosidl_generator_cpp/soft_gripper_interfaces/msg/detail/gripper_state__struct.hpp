// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from soft_gripper_interfaces:msg/GripperState.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/gripper_state.hpp"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__STRUCT_HPP_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"
// Member 'position'
#include "geometry_msgs/msg/detail/point__struct.hpp"
// Member 'velocity'
#include "geometry_msgs/msg/detail/vector3__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__soft_gripper_interfaces__msg__GripperState __attribute__((deprecated))
#else
# define DEPRECATED__soft_gripper_interfaces__msg__GripperState __declspec(deprecated)
#endif

namespace soft_gripper_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct GripperState_
{
  using Type = GripperState_<ContainerAllocator>;

  explicit GripperState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    position(_init),
    velocity(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->step = 0ul;
      this->time_step = 0.0;
      std::fill<typename std::array<double, 3>::iterator, double>(this->pressure.begin(), this->pressure.end(), 0.0);
      std::fill<typename std::array<double, 3>::iterator, double>(this->contact_force.begin(), this->contact_force.end(), 0.0);
      std::fill<typename std::array<double, 3>::iterator, double>(this->deformation.begin(), this->deformation.end(), 0.0);
      this->held = false;
    }
  }

  explicit GripperState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    pressure(_alloc),
    contact_force(_alloc),
    deformation(_alloc),
    position(_alloc, _init),
    velocity(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->step = 0ul;
      this->time_step = 0.0;
      std::fill<typename std::array<double, 3>::iterator, double>(this->pressure.begin(), this->pressure.end(), 0.0);
      std::fill<typename std::array<double, 3>::iterator, double>(this->contact_force.begin(), this->contact_force.end(), 0.0);
      std::fill<typename std::array<double, 3>::iterator, double>(this->deformation.begin(), this->deformation.end(), 0.0);
      this->held = false;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _step_type =
    uint32_t;
  _step_type step;
  using _time_step_type =
    double;
  _time_step_type time_step;
  using _pressure_type =
    std::array<double, 3>;
  _pressure_type pressure;
  using _contact_force_type =
    std::array<double, 3>;
  _contact_force_type contact_force;
  using _deformation_type =
    std::array<double, 3>;
  _deformation_type deformation;
  using _position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _position_type position;
  using _velocity_type =
    geometry_msgs::msg::Vector3_<ContainerAllocator>;
  _velocity_type velocity;
  using _held_type =
    bool;
  _held_type held;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__step(
    const uint32_t & _arg)
  {
    this->step = _arg;
    return *this;
  }
  Type & set__time_step(
    const double & _arg)
  {
    this->time_step = _arg;
    return *this;
  }
  Type & set__pressure(
    const std::array<double, 3> & _arg)
  {
    this->pressure = _arg;
    return *this;
  }
  Type & set__contact_force(
    const std::array<double, 3> & _arg)
  {
    this->contact_force = _arg;
    return *this;
  }
  Type & set__deformation(
    const std::array<double, 3> & _arg)
  {
    this->deformation = _arg;
    return *this;
  }
  Type & set__position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->position = _arg;
    return *this;
  }
  Type & set__velocity(
    const geometry_msgs::msg::Vector3_<ContainerAllocator> & _arg)
  {
    this->velocity = _arg;
    return *this;
  }
  Type & set__held(
    const bool & _arg)
  {
    this->held = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    soft_gripper_interfaces::msg::GripperState_<ContainerAllocator> *;
  using ConstRawPtr =
    const soft_gripper_interfaces::msg::GripperState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      soft_gripper_interfaces::msg::GripperState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      soft_gripper_interfaces::msg::GripperState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__soft_gripper_interfaces__msg__GripperState
    std::shared_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__soft_gripper_interfaces__msg__GripperState
    std::shared_ptr<soft_gripper_interfaces::msg::GripperState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GripperState_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->step != other.step) {
      return false;
    }
    if (this->time_step != other.time_step) {
      return false;
    }
    if (this->pressure != other.pressure) {
      return false;
    }
    if (this->contact_force != other.contact_force) {
      return false;
    }
    if (this->deformation != other.deformation) {
      return false;
    }
    if (this->position != other.position) {
      return false;
    }
    if (this->velocity != other.velocity) {
      return false;
    }
    if (this->held != other.held) {
      return false;
    }
    return true;
  }
  bool operator!=(const GripperState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GripperState_

// alias to use template instance with default allocator
using GripperState =
  soft_gripper_interfaces::msg::GripperState_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace soft_gripper_interfaces

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__STRUCT_HPP_
