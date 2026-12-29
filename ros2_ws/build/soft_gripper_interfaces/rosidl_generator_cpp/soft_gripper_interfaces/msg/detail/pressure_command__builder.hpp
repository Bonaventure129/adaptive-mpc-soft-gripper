// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/pressure_command.hpp"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__BUILDER_HPP_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "soft_gripper_interfaces/msg/detail/pressure_command__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace soft_gripper_interfaces
{

namespace msg
{

namespace builder
{

class Init_PressureCommand_pressure
{
public:
  explicit Init_PressureCommand_pressure(::soft_gripper_interfaces::msg::PressureCommand & msg)
  : msg_(msg)
  {}
  ::soft_gripper_interfaces::msg::PressureCommand pressure(::soft_gripper_interfaces::msg::PressureCommand::_pressure_type arg)
  {
    msg_.pressure = std::move(arg);
    return std::move(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::PressureCommand msg_;
};

class Init_PressureCommand_step
{
public:
  Init_PressureCommand_step()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PressureCommand_pressure step(::soft_gripper_interfaces::msg::PressureCommand::_step_type arg)
  {
    msg_.step = std::move(arg);
    return Init_PressureCommand_pressure(msg_);
  }

private:
  ::soft_gripper_interfaces::msg::PressureCommand msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::soft_gripper_interfaces::msg::PressureCommand>()
{
  return soft_gripper_interfaces::msg::builder::Init_PressureCommand_step();
}

}  // namespace soft_gripper_interfaces

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__BUILDER_HPP_
