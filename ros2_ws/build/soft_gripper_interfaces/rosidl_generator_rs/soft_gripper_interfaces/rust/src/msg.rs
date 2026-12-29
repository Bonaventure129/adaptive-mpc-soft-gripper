#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to soft_gripper_interfaces__msg__GripperState
/// Everything measured after one simulation step, in one message

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GripperState {
    /// simulation time
    pub header: std_msgs::msg::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub step: u32,

    /// s
    pub time_step: f64,

    /// Pa, applied during this step
    pub pressure: [f64; 3],

    /// N, normal force per finger
    pub contact_force: [f64; 3],

    /// m, fingertip displacement
    pub deformation: [f64; 3],

    /// object position, m
    pub position: geometry_msgs::msg::Point,

    /// object velocity, m/s
    pub velocity: geometry_msgs::msg::Vector3,


    // This member is not documented.
    #[allow(missing_docs)]
    pub held: bool,

}



impl Default for GripperState {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::GripperState::default())
  }
}

impl rosidl_runtime_rs::Message for GripperState {
  type RmwMsg = super::msg::rmw::GripperState;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        step: msg.step,
        time_step: msg.time_step,
        pressure: msg.pressure,
        contact_force: msg.contact_force,
        deformation: msg.deformation,
        position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.position)).into_owned(),
        velocity: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Owned(msg.velocity)).into_owned(),
        held: msg.held,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      step: msg.step,
      time_step: msg.time_step,
        pressure: msg.pressure,
        contact_force: msg.contact_force,
        deformation: msg.deformation,
        position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.position)).into_owned(),
        velocity: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Borrowed(&msg.velocity)).into_owned(),
      held: msg.held,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      step: msg.step,
      time_step: msg.time_step,
      pressure: msg.pressure,
      contact_force: msg.contact_force,
      deformation: msg.deformation,
      position: geometry_msgs::msg::Point::from_rmw_message(msg.position),
      velocity: geometry_msgs::msg::Vector3::from_rmw_message(msg.velocity),
      held: msg.held,
    }
  }
}


// Corresponds to soft_gripper_interfaces__msg__PressureCommand

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PressureCommand {
    /// step of the state this command answers
    pub step: u32,

    /// Pa
    pub pressure: [f64; 3],

}



impl Default for PressureCommand {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::PressureCommand::default())
  }
}

impl rosidl_runtime_rs::Message for PressureCommand {
  type RmwMsg = super::msg::rmw::PressureCommand;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        step: msg.step,
        pressure: msg.pressure,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      step: msg.step,
        pressure: msg.pressure,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      step: msg.step,
      pressure: msg.pressure,
    }
  }
}


