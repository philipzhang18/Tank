# 🎮 双人坦克大战游戏

一个使用 Python 和 Pygame 开发的双人本地对战坦克游戏。

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.5+-green.svg)](https://www.pygame.org/)

## 🎮 游戏特性

- ✅ 双人本地对战（玩家1和玩家2）
- ✅ 完整的碰撞检测系统
- ✅ 可破坏和不可破坏的障碍物
- ✅ 计分系统和胜负判定
- ✅ 爆炸粒子特效
- ✅ 60FPS流畅运行

## 🎯 游戏规则

- **玩家1**：使用 WASD 移动，空格键开火
- **玩家2**：使用方向键移动，回车键开火
- 击中对手：+10分
- 被对手击中：-5分
- 先达到50分者获胜
- 被击中后3秒在随机位置重生

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Pygame 2.5+ (或 pygame-ce)

### 安装依赖

**方式1: 使用pip安装（推荐）**

```bash
pip install -r requirements.txt
```

或者直接安装 pygame：

```bash
pip install pygame-ce
# 或
pip install pygame
```

**方式2: 使用虚拟环境（推荐用于开发）**

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate.bat
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 运行游戏

**方式1: 使用启动脚本（Windows）**
- 双击 `run_game.bat`
- 或右键 `run_game.ps1` -> 使用 PowerShell 运行

**方式2: 直接运行**

```bash
python main.py
```

## 🎮 控制说明

| 操作 | 玩家1 | 玩家2 |
|------|-------|-------|
| 上移 | W | ↑ |
| 下移 | S | ↓ |
| 左移 | A | ← |
| 右移 | D | → |
| 开火 | 空格 | 回车 |
| 重新开始 | R | R |
| 退出 | ESC | ESC |

## 📁 项目结构

```
Tank/
├── main.py              # 主游戏循环
├── config.py            # 游戏配置常量
├── sprites/             # 游戏对象模块
│   ├── __init__.py
│   ├── tank.py          # 坦克类
│   ├── bullet.py        # 子弹类
│   ├── wall.py          # 墙体类
│   └── particle.py      # 粒子特效类
├── requirements.txt     # 依赖列表
├── README.md           # 项目说明
├── Tank.MD             # 项目架构文档
├── run_game.bat        # Windows启动脚本
├── run_game.ps1        # PowerShell启动脚本
└── .gitignore          # Git忽略文件
```

## 🛠️ 技术栈

- **Python 3.8+**
- **Pygame 2.5+**

## 📝 开发说明

本项目按照模块化设计，所有游戏对象都继承自基础类，便于扩展和维护。

### 主要类说明

- **Tank**: 坦克类，处理移动、旋转和射击
- **Bullet**: 子弹类，处理飞行和碰撞
- **Wall**: 墙体类，支持可破坏和不可破坏两种类型
- **Particle/Explosion**: 粒子特效类，实现爆炸效果

## 🎨 自定义配置

可以在 `config.py` 中修改游戏参数：

- 窗口大小
- 坦克速度
- 子弹速度
- 计分规则
- 颜色主题
- 等等...

## 📦 打包为可执行文件

使用 PyInstaller 打包：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

## 🐛 问题反馈

如果遇到任何问题，请检查：

1. Python 版本是否 >= 3.8
2. Pygame 是否正确安装
3. 所有文件是否在正确的目录结构中

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目仅供学习和娱乐使用。

## 👨‍💻 作者

philipzhang18

---

享受游戏吧！🎮

