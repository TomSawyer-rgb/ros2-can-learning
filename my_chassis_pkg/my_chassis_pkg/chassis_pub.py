import rclpy                     # 导入 ROS2 的 Python 核心库（相当于STM32 的HAL库）
from rclpy.node import Node      # 从库里导入“节点基类 Node”，我们自己写的节点都要继承它
from std_msgs.msg import String  # 导入标准字符串消息类型（定义频道里传的数据长什么样）

class ChassisPubNode(Node):    # 创建发布者类
    def __init__(self):  
        # 节点名：调用父类Node 的初始化方法，向 ROS2 注册本节点名字（ros2 node list 看到的就是它）
        super().__init__('chassis_pub')
        # 创建一个发布者（Publisher）
        # 参数：（消息类型，话题名，队列深度）
        self.pub = self.create_publisher(String, '/chassis_status', 10)
        # 创建一个定时器（相当于STM32的定时器中断）
        # 每0.5s触发一次回调timer_callback()
        # 注意：这里只上传函数名，不要加()!
        self.timer = self.create_timer(0.5, self.timer_callback)
        # 定义一个序号计数器，方便观察有没有丢帧
        self.count = 0

    def timer_callback(self):   # 定时器回调函数
        msg = String()          # # 实例化一个空的 String 消息对象（类似 C 里定义一个结构体变量）
        # 给消息里的 .data 字段赋值
        msg.data = f'speed=1.2m/s, battery=88%, seq={self.count}'
        # 把打包好的消息真正发到 '/chassis_status' 话题里
        self.pub.publish(msg)   
        # 用 ROS 2 官方日志器打印（比普通 print 强：自动带时间戳、节点名、日志等级）
        self.get_logger().info(f'PUB -> {msg.data}')
        # 序号 +1
        self.count += 1

def main(args=None):             # 整个节点的程序入口函数（对应 setuo.py 里面的：main）
    rclpy.init(args=args)        # 第一步：初始化 ROS2 底层通信（相当于HAL_Init())
    node = ChassisPubNode()      # 第二步：实例化上面写的发布者节点（此时会自动跑 __init__）
    try:                         # try...except 用来优雅捕获你按 Ctrl+C 时的退出信号
        rclpy.spin(node)         # 第3步：rclpy.spin(Node):进入死循环，持续监听定时器/话题回调（相当于 while(1)）
    except KeyboardInterrupt:
        pass
    finally:                     # 无论怎么退出，最后一定会执行的收尾清理代码
        node.destroy_node()      # 销毁节点，释放内存与话题资源
        rclpy.shutdown()         # 第四步：关闭 ROS 2 通信系统
