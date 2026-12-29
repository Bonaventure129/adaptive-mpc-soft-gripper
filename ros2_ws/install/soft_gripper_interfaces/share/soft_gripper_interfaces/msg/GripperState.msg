# Everything measured after one simulation step, in one message
std_msgs/Header header          # simulation time
uint32 step
float64 time_step               # s
float64[3] pressure             # Pa, applied during this step
float64[3] contact_force        # N, normal force per finger
float64[3] deformation          # m, fingertip displacement
geometry_msgs/Point position    # object position, m
geometry_msgs/Vector3 velocity  # object velocity, m/s
bool held
