@echo off
REM 双人坦克大战游戏启动脚本
REM 虚拟环境路径: E:\AI\cursor\starone\venv\Scripts

echo ========================================
echo 双人坦克大战游戏
echo ========================================
echo.

REM ========================================
REM 虚拟环境配置
REM 虚拟环境路径: E:\AI\cursor\starone\venv
REM ========================================
set VENV_PATH=E:\AI\cursor\starone\venv\Scripts

REM 检查虚拟环境是否存在
if not exist "%VENV_PATH%\activate.bat" (
    echo 错误: 虚拟环境不存在于 %VENV_PATH%
    echo 请检查虚拟环境路径是否正确
    pause
    exit /b 1
)

echo 激活虚拟环境: %VENV_PATH%
call "%VENV_PATH%\activate.bat"

echo.
echo 检查 pygame 安装...
python -c "import pygame; print('pygame 已安装，版本:', pygame.version.ver)" 2>nul
if errorlevel 1 (
    echo pygame 未安装，正在安装...
    python -m pip install pygame-ce
    if errorlevel 1 (
        echo 安装失败，尝试安装标准版 pygame...
        python -m pip install pygame
    )
)

echo.
echo 启动游戏...
echo.
python main.py

pause

