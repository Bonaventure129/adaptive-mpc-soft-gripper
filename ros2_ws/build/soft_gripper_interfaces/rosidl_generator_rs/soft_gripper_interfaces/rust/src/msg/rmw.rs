#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "soft_gripper_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__soft_gripper_interfaces__msg__GripperState() -> *const std::ffi::c_void;
}

#[link(name = "soft_gripper_interfaces__rosidl_generator_c")]
extern "C" {
    fn soft_gripper_interfaces__msg__GripperState__init(msg: *mut GripperState) -> bool;
    fn soft_gripper_interfaces__msg__GripperState__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GripperState>, size: usize) -> bool;
    fn soft_gripper_interfaces__msg__GripperState__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GripperState>);
    fn soft_gripper_interfaces__msg__GripperState__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GripperState>, out_seq: *mut rosidl_runtime_rs::Sequence<GripperState>) -> bool;
}

// Corresponds to soft_gripper_interfaces__msg__GripperState
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// Everything measured after one simulation step, in one message

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GripperState {
    /// simulation time
    pub header: std_msgs::msg::rmw::Header,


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
    pub position: geometry_msgs::msg::rmw::Point,

    /// object velocity, m/s
    pub velocity: geometry_msgs::msg::rmw::Vector3,


    // This member is not documented.
    #[allow(missing_docs)]
    pub held: bool,

}



impl Default for GripperState {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !soft_gripper_interfaces__msg__GripperState__init(&mut msg as *mut _) {
        panic!("Call to soft_gripper_interfaces__msg__GripperState__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GripperState {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { soft_gripper_interfaces__msg__GripperState__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { soft_gripper_interfaces__msg__GripperState__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { soft_gripper_interfaces__msg__GripperState__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GripperState {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GripperState where Self: Sized {
  const TYPE_NAME: &'static str = "soft_gripper_interfaces/msg/GripperState";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__soft_gripper_interfaces__msg__GripperState() }
  }
}


#[link(name = "soft_gripper_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__soft_gripper_interfaces__msg__PressureCommand() -> *const std::ffi::c_void;
}

#[link(name = "soft_gripper_interfaces__rosidl_generator_c")]
extern "C" {
    fn soft_gripper_interfaces__msg__PressureCommand__init(msg: *mut PressureCommand) -> bool;
    fn soft_gripper_interfaces__msg__PressureCommand__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PressureCommand>, size: usize) -> bool;
    fn soft_gripper_interfaces__msg__PressureCommand__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PressureCommand>);
    fn soft_gripper_interfaces__msg__PressureCommand__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PressureCommand>, out_seq: *mut rosidl_runtime_rs::Sequence<PressureCommand>) -> bool;
}

// Corresponds to soft_gripper_interfaces__msg__PressureCommand
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PressureCommand {
    /// step of the state this command answers
    pub step: u32,

    /// Pa
    pub pressure: [f64; 3],

}



impl Default for PressureCommand {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !soft_gripper_interfaces__msg__PressureCommand__init(&mut msg as *mut _) {
        panic!("Call to soft_gripper_interfaces__msg__PressureCommand__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PressureCommand {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { soft_gripper_interfaces__msg__PressureCommand__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { soft_gripper_interfaces__msg__PressureCommand__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { soft_gripper_interfaces__msg__PressureCommand__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PressureCommand {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PressureCommand where Self: Sized {
  const TYPE_NAME: &'static str = "soft_gripper_interfaces/msg/PressureCommand";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__soft_gripper_interfaces__msg__PressureCommand() }
  }
}


