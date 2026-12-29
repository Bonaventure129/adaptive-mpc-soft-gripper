// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from soft_gripper_interfaces:msg/PressureCommand.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/pressure_command.hpp"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__TRAITS_HPP_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "soft_gripper_interfaces/msg/detail/pressure_command__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace soft_gripper_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const PressureCommand & msg,
  std::ostream & out)
{
  out << "{";
  // member: step
  {
    out << "step: ";
    rosidl_generator_traits::value_to_yaml(msg.step, out);
    out << ", ";
  }

  // member: pressure
  {
    if (msg.pressure.size() == 0) {
      out << "pressure: []";
    } else {
      out << "pressure: [";
      size_t pending_items = msg.pressure.size();
      for (auto item : msg.pressure) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const PressureCommand & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: step
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "step: ";
    rosidl_generator_traits::value_to_yaml(msg.step, out);
    out << "\n";
  }

  // member: pressure
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.pressure.size() == 0) {
      out << "pressure: []\n";
    } else {
      out << "pressure:\n";
      for (auto item : msg.pressure) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const PressureCommand & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace soft_gripper_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use soft_gripper_interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const soft_gripper_interfaces::msg::PressureCommand & msg,
  std::ostream & out, size_t indentation = 0)
{
  soft_gripper_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use soft_gripper_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const soft_gripper_interfaces::msg::PressureCommand & msg)
{
  return soft_gripper_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<soft_gripper_interfaces::msg::PressureCommand>()
{
  return "soft_gripper_interfaces::msg::PressureCommand";
}

template<>
inline const char * name<soft_gripper_interfaces::msg::PressureCommand>()
{
  return "soft_gripper_interfaces/msg/PressureCommand";
}

template<>
struct has_fixed_size<soft_gripper_interfaces::msg::PressureCommand>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<soft_gripper_interfaces::msg::PressureCommand>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<soft_gripper_interfaces::msg::PressureCommand>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__PRESSURE_COMMAND__TRAITS_HPP_
