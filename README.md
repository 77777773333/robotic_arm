# MuJoCo 七自由度机械臂视觉与圆轨迹平台

一个可用于机器人视觉数据采集的七自由度 MuJoCo 项目。机械臂末端沿水平圆轨迹运动，同时提供顶视相机和腕部相机。网页用于交互展示，MuJoCo Python 脚本用于真实 RGB、深度、关节状态和 TCP 数据采集。

## 项目结构

- assets/seven_camera.xml：7-DOF MJCF 模型，含 top_camera 和 wrist_camera
- data/trajectory.json：已生成的同步关节轨迹
- scripts/validate_model.py：模型和相机验证
- scripts/camera_capture.py：RGB、深度和状态采集
- web/index.html：可直接打开的离线网页
- docs/OPERATIONS.md：详细操作文档

## 快速开始

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python scripts/validate_model.py
    python scripts/camera_capture.py --output data/camera_dataset.npz

网页可以直接双击 web/index.html 打开，也可以启动本地静态服务器：

    python -m http.server 8000 -d web

浏览器打开 http://localhost:8000。

## 功能

- 七自由度串联机械臂建模
- 顶视相机和腕部相机
- RGB 与深度图采集
- 关节状态、TCP 位置和时间戳同步
- 轨迹播放、暂停、调速和时间轴拖动
- 浏览器内双相机预览
- 可继续映射到 LeRobot 的图像、状态和动作字段

## 环境说明

网页无需 MuJoCo 即可打开。MuJoCo Renderer 采集脚本需要可用的 OpenGL 上下文。在无 GUI 的 macOS 会话中，Renderer 可能因为 CoreGraphics 不可用而失败。建议在 Linux + NVIDIA GPU、机器人工作站或配置好 EGL 的无头服务器上执行采集。
