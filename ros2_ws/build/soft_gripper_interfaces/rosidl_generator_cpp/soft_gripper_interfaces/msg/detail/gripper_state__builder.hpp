// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from soft_gripper_interfaces:msg/GripperState.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/gripper_state.hpp"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__BUILDER_HPP_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "soft_gripper_interfaces/msg/detail/gripper_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace soft_gripper_interfaces
{

namespace msg
{

namespace builder
{

class Init_GripperState_held
{
public:
  explicit Init_GripperState_held(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  ::soft_gripper_interfaces::msg::GripperState held(::soft_gripper_interfaces::msg::GripperState::_held_type arg)
  {
    msg_.held = std::move(arg);
    return std::move(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_velocity
{
public:
  explicit Init_GripperState_velocity(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_held velocity(::soft_gripper_interfaces::msg::GripperState::_velocity_type arg)
  {
    msg_.velocity = std::move(arg);
    return Init_GripperState_held(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_position
{
public:
  explicit Init_GripperState_position(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_velocity position(::soft_gripper_interfaces::msg::GripperState::_position_type arg)
  {
    msg_.position = std::move(arg);
    return Init_GripperState_velocity(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_deformation
{
public:
  explicit Init_GripperState_deformation(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_position deformation(::soft_gripper_interfaces::msg::GripperState::_deformation_type arg)
  {
    msg_.deformation = std::move(arg);
    return Init_GripperState_position(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_contact_force
{
public:
  explicit Init_GripperState_contact_force(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_deformation contact_force(::soft_gripper_interfaces::msg::GripperState::_contact_force_type arg)
  {
    msg_.contact_force = std::move(arg);
    return Init_GripperState_deformation(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_pressure
{
public:
  explicit Init_GripperState_pressure(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_contact_force pressure(::soft_gripper_interfaces::msg::GripperState::_pressure_type arg)
  {
    msg_.pressure = std::move(arg);
    return Init_GripperState_contact_force(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_time_step
{
public:
  explicit Init_GripperState_time_step(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_pressure time_step(::soft_gripper_interfaces::msg::GripperState::_time_step_type arg)
  {
    msg_.time_step = std::move(arg);
    return Init_GripperState_pressure(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_step
{
public:
  explicit Init_GripperState_step(::soft_gripper_interfaces::msg::GripperState & msg)
  : msg_(msg)
  {}
  Init_GripperState_time_step step(::soft_gripper_interfaces::msg::GripperState::_step_type arg)
  {
    msg_.step = std::move(arg);
    return Init_GripperState_time_step(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

class Init_GripperState_header
{
public:
  Init_GripperState_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GripperState_step header(::soft_gripper_interfaces::msg::GripperState::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_GripperState_step(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::GripperState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::soft_gripper_interfaces::msg::GripperState>()
{
  return soft_gripper_interfaces::msg::builder::Init_GripperState_header();
}

}  // namespace soft_gripper_interfaces

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__BUILDER_HPP_
