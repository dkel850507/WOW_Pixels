import PyUnifyCN

# 创建插件对象
e = PyUnifyCN.Unify()

# 加载DLL
if e.bs加载DLL("Unify.dll"):
    print("✓ 加载DLL成功")
else:
    print("✗ 加载DLL失败")
    exit()

# 登录（账号密码空着）
points = e.bs登录("1350279422", "K6A16VB82C5F3NLZ")
if points > 0:
    print(f"✓ 登录成功，剩余点数: {points}")
elif points == 0:
    print("✓ 登录成功（点数为0或免费模式）")
else:
    print("✗ 登录失败")
    exit()

# 获取版本号
version = e.bs获取版本号()
print(f"插件版本: {version}")

# 连接虚拟机（需要指定端口）
port = 5900  # 修改为你的虚拟机端口
if e.bs连接虚拟机(port):
    print(f"✓ 成功连接到虚拟机 端口:{port}")
    
    # 获取窗口大小
    width, height = e.bs获取窗口大小()
    print(f"窗口大小: {width} x {height}")
else:
    print(f"✗ 连接虚拟机失败 端口:{port}")
    exit()

# 如果需要连接远程虚拟机，使用下面这行（需要取消注释）
# if e.bs连接远程虚拟机("127.0.0.1", 5555):
#     print("✓ 成功连接到远程虚拟机")

print("\n所有初始化完成，可以开始操作虚拟机了！")

# ========== 创建可视化窗口并显示虚拟机图像 ==========

# 创建可视化窗口
if e.vw创建窗口("虚拟机监控窗口"):
    print("✓ 创建可视化窗口成功")
    
    # 设置窗口大小（根据虚拟机窗口大小）
    e.vw设置窗口大小(width, height)
    print(f"✓ 设置窗口大小: {width} x {height}")
    
    # 移动窗口到屏幕左上角
    e.vw移动窗口(0, 0)
    print("✓ 窗口已移动到左上角")
else:
    print("✗ 创建可视化窗口失败")
    exit()

# 设置图片保存路径
import os
screenshot_path = os.path.join("图片", "screen.png")

# 确保图片文件夹存在
if not os.path.exists("图片"):
    os.makedirs("图片")
    print("✓ 创建图片文件夹")

# 持续截图并显示（每秒更新一次）
print("\n开始显示虚拟机画面...")
print("提示: 可视化窗口会实时显示虚拟机截图")
print("按 Ctrl+C 停止显示\n")

try:
    import time
    while True:
        # 截取整个虚拟机窗口的图像
        e.ts截图(0, 0, width, height, screenshot_path, True)
        
        # 提示：截图已保存，可视化窗口会自动显示
        print(f"✓ 截图已保存到: {screenshot_path}")
        
        # 等待1秒后继续下一次截图
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\n\n用户中断，正在关闭...")
    # 销毁可视化窗口
    e.vw销毁窗口()
    print("✓ 已关闭可视化窗口")
    # 断开虚拟机连接
    e.bs断开虚拟机()
    print("✓ 已断开虚拟机连接")