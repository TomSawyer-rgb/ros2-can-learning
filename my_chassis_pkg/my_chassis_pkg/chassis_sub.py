import rclpy                      # 导入 ROS2 Python 核心库
from rclpy.node import Node       # 导入节点基类 Node
from std_msgs.msg import String   # 导入与发布者完全一致的消息类型String（类型必须严格对齐！！！）

class ChassisSubNode(Node):   # 定义订阅者节点类， 继承 Node 
    def __init__(self):       # 构造函数：节点启动时自动执行一次初始化
        super().__init__('chassis_sub')   # 节点名：向ROS2 注册节点名 

        # 创建一个订阅者（相当于 STM32 的 UART 接收中断， 只要频道来新消息就自动触发回调函数）
        # 4 个参数依次是：（消息类型， 话题名（必须和发布者一字不差）， 回调函数名， 队列深度）
        self.sub = self.create_subscription(
            String,
            '/chassis_status',
            self.sub_callback,
            10
        )

    # 订阅回调函数：每收到一条消息，ROS2 自动会把消息装进参数msg 传进来。
    def sub_callback(self, msg):
        # 用官方日志器把收到的数据打印出来
        self.get_logger().info(f'SUB <- {msg.data}')

def main(args=None):               # 程序入口
    rclpy.init(args=args)          # 1.初始化 ROS 2
    node = ChassisSubNode()        # 2.创建订阅者节点对象
    try:                           
        rclpy.spin(node)           # 3.进入死循环等待话题消息到来并触发 sub_callback
    except KeyboardInterrupt:      # try ... except ... : 用来捕获Ctrl + 退出
        pass
    finally:                       # 
        node.destroy_node()        # 清理节点
        rclpy.shutdown()           # 4.关闭 ROS 2 