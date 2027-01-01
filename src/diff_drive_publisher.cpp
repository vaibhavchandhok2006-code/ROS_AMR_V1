#include <chrono>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist_stamped.hpp"
using namespace std::chrono_literals;
class DiffDrivePublisher : public rclcpp::Node
{
    public:
        DiffDrivePublisher() : Node("diff_drive_publisher")
        {
            publisher_ = create_publisher<geometry_msgs::msg::TwistStamped>(
                "/diff_drive_base_controller/cmd_vel",10);
            timer_= create_wall_timer(100ms, std::bind(&DiffDrivePublisher::publish_command,this));
        }
    private:
        void publish_command()
        {
            geometry_msgs::msg::TwistStamped cmd;
            cmd.header.stamp = now();
            cmd.twist.linear.x = 0.0;
            cmd.twist.angular.z = 3.0;
            publisher_->publish(cmd);
        }
        rclcpp::Publisher<geometry_msgs::msg::TwistStamped>::SharedPtr publisher_;
        rclcpp::TimerBase::SharedPtr timer_;

};
int main(int argc, char ** argv)
{
    rclcpp::init(argc,argv);
    rclcpp::spin(std::make_shared<DiffDrivePublisher>());
    rclcpp::shutdown();
    return 0;
}