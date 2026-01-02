# 双人坦克大战游戏启动脚本 (PowerShell)
# 虚拟环境路径: E:\AI\cursor\starone\venv\Scripts

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "双人坦克大战游戏" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# ========================================
# 虚拟环境配置
# 虚拟环境路径: E:\AI\cursor\starone\venv
# ========================================
$VENV_PATH = "E:\AI\cursor\starone\venv\Scripts"

# 检查虚拟环境是否存在
if (-not (Test-Path "$VENV_PATH\activate.ps1")) {
    Write-Host "错误: 虚拟环境不存在于 $VENV_PATH" -ForegroundColor Red
    Write-Host "请检查虚拟环境路径是否正确" -ForegroundColor Red
    Read-Host "按 Enter 键退出"
    exit 1
}

Write-Host "激活虚拟环境: $VENV_PATH" -ForegroundColor Green
& "$VENV_PATH\activate.ps1"

Write-Host ""
Write-Host "检查 pygame 安装..." -ForegroundColor Yellow
try {
    $pygameVersion = python -c "import pygame; print(pygame.version.ver)" 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "pygame 已安装，版本: $pygameVersion" -ForegroundColor Green
    } else {
        throw "pygame not installed"
    }
} catch {
    Write-Host "pygame 未安装，正在安装..." -ForegroundColor Yellow
    python -m pip install pygame-ce
    if ($LASTEXITCODE -ne 0) {
        Write-Host "尝试安装标准版 pygame..." -ForegroundColor Yellow
        python -m pip install pygame
    }
}

Write-Host ""
Write-Host "启动游戏..." -ForegroundColor Green
Write-Host ""
python main.py

Read-Host "按 Enter 键退出"

