// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from soft_gripper_interfaces:msg/GripperState.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "soft_gripper_interfaces/msg/gripper_state.hpp"


#ifndef SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__TRAITS_HPP_
#define SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "soft_gripper_interfaces/msg/detail/gripper_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'position'
#include "geometry_msgs/msg/detail/point__traits.hpp"
// Member 'velocity'
#include "geometry_msgs/msg/detail/vector3__traits.hpp"

namespace soft_gripper_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const GripperState & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: step
  {
    out << "step: ";
    rosidl_generator_traits::value_to_yaml(msg.step, out);
    out << ", ";
  }

  // member: time_step
  {
    out << "time_step: ";
    rosidl_generator_traits::value_to_yaml(msg.time_step, out);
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
    out << ", ";
  }

  // member: contact_force
  {
    if (msg.contact_force.size() == 0) {
      out << "contact_force: []";
    } else {
      out << "contact_force: [";
      size_t pending_items = msg.contact_force.size();
      for (auto item : msg.contact_force) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: deformation
  {
    if (msg.deformation.size() == 0) {
      out << "deformation: []";
    } else {
      out << "deformation: [";
      size_t pending_items = msg.deformation.size();
      for (auto item : msg.deformation) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: position
  {
    out << "position: ";
    to_flow_style_yaml(msg.position, out);
    out << ", ";
  }

  // member: velocity
  {
    out << "velocity: ";
    to_flow_style_yaml(msg.velocity, out);
    out << ", ";
  }

  // member: held
  {
    out << "held: ";
    rosidl_generator_traits::value_to_yaml(msg.held, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GripperState & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: header
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "header:\n";
    to_block_style_yaml(msg.header, out, indentation + 2);
  }

  // member: step
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "step: ";
    rosidl_generator_traits::value_to_yaml(msg.step, out);
    out << "\n";
  }

  // member: time_step
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "time_step: ";
    rosidl_generator_traits::value_to_yaml(msg.time_step, out);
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

  // member: contact_force
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.contact_force.size() == 0) {
      out << "contact_force: []\n";
    } else {
      out << "contact_force:\n";
      for (auto item : msg.contact_force) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: deformation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.deformation.size() == 0) {
      out << "deformation: []\n";
    } else {
      out << "deformation:\n";
      for (auto item : msg.deformation) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: position
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position:\n";
    to_block_style_yaml(msg.position, out, indentation + 2);
  }

  // member: velocity
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "velocity:\n";
    to_block_style_yaml(msg.velocity, out, indentation + 2);
  }

  // member: held
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "held: ";
    rosidl_generator_traits::value_to_yaml(msg.held, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GripperState & msg, bool use_flow_style = false)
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
  const soft_gripper_interfaces::msg::GripperState & msg,
  std::ostream & out, size_t indentation = 0)
{
  soft_gripper_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use soft_gripper_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const soft_gripper_interfaces::msg::GripperState & msg)
{
  return soft_gripper_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<soft_gripper_interfaces::msg::GripperState>()
{
  return "soft_gripper_interfaces::msg::GripperState";
}

template<>
inline const char * name<soft_gripper_interfaces::msg::GripperState>()
{
  return "soft_gripper_interfaces/msg/GripperState";
}

template<>
struct has_fixed_size<soft_gripper_interfaces::msg::GripperState>
  : std::integral_constant<bool, has_fixed_size<geometry_msgs::msg::Point>::value && has_fixed_size<geometry_msgs::msg::Vector3>::value && has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<soft_gripper_interfaces::msg::GripperState>
  : std::integral_constant<bool, has_bounded_size<geometry_msgs::msg::Point>::value && has_bounded_size<geometry_msgs::msg::Vector3>::value && has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<soft_gripper_interfaces::msg::GripperState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // SOFT_GRIPPER_INTERFACES__MSG__DETAIL__GRIPPER_STATE__TRAITS_HPP_
