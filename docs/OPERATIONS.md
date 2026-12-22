# 操作文档

## 1. 打开网页

直接打开 web/index.html。页面右上角 VISION STREAM 区域展示两个同步视角。TOP RGB 是顶视相机，WRIST RGB 是腕部相机的浏览器重建视角。

左侧控制区可以暂停、播放、重置、显示或隐藏轨迹、调整播放速度、拖动仿真时间轴，以及旋转和缩放主视图。

网页中的相机画面用于交互预览，真实 RGB 和深度帧由 MuJoCo Python Renderer 采集。

## 2. 验证模型

    python scripts/validate_model.py

预期输出包含 nq 为 7、nu 为 7，并列出 wrist_camera 和 top_camera。

## 3. 采集 RGB、深度和状态

    python scripts/camera_capture.py --output data/camera_dataset.npz

默认输出 320×240 图像。改变分辨率：

    python scripts/camera_capture.py --width 640 --height 480 --output data/camera_640x480.npz

输出数据字段如下：

| 字段 | 形状 | 含义 |
|---|---|---|
| rgb_top | T,H,W,3 | 顶视 RGB |
| rgb_wrist | T,H,W,3 | 腕部 RGB |
| depth_wrist | T,H,W | 腕部深度 |
| time | T | 秒级时间戳 |
| state | T,7 | 七个关节位置 |
| tcp | T,3 | 末端位置 |

所有字段使用同一个时间索引，后续可以转换为 LeRobot 数据集的 observation.images、observation.state 和 action。

## 4. 相机参数

相机定义在 assets/seven_camera.xml。top_camera 位于机械臂上方，观察完整工作区域。wrist_camera 固定在末端连杆，观察工具附近区域。修改相机位置或朝向后，先运行模型验证，再重新采集数据。

## 5. 常见问题

### MuJoCo Renderer 报 OpenGL 或 CoreGraphics 错误

这表示当前 Python 进程没有可用图形上下文。请在带桌面会话的机器运行，或配置 EGL 离屏渲染环境。网页仍可独立打开，因为网页使用 WebGL 进行演示。

### 深度图看起来全黑

确认脚本在 enable_depth_rendering 后重新调用 update_scene，并检查深度值范围。MuJoCo 深度图是浮点数组，不应直接按普通 RGB 显示。

### 数据无法直接用于训练

先确认相机、状态、动作的时间戳一致，再按训练框架要求补充任务文本、episode_id、相机内参及动作定义。该项目提供的是同步采集底座，不会自动推断任务标签。

## 6. GitHub 发布前检查

    python scripts/validate_model.py
    python -m py_compile scripts/*.py
    git status

不要提交 data/*.npz、缓存文件或本地虚拟环境。网页、XML 模型和文档可以直接提交。
