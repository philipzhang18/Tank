# 游戏配置常量

# 屏幕设置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# 颜色定义
COLORS = {
    'BLACK': (0, 0, 0),
    'WHITE': (255, 255, 255),
    'RED': (255, 0, 0),
    'GREEN': (0, 255, 0),
    'BLUE': (0, 0, 255),
    'YELLOW': (255, 255, 0),
    'GRAY': (128, 128, 128),
    'DARK_GREEN': (0, 100, 0)
}

# 坦克设置
TANK_WIDTH = 40
TANK_HEIGHT = 40
TANK_SPEED = 60  # 像素/秒
TANK_COLORS = [COLORS['RED'], COLORS['BLUE']]

# 子弹设置
BULLET_SPEED = 300  # 像素/秒
BULLET_RADIUS = 3
BULLET_COOLDOWN = 0.5  # 秒

# 墙体设置
WALL_WIDTH = 40
WALL_HEIGHT = 40
WALL_TYPES = {
    'BRICK': 0,
    'IRON': 1
}

# 爆炸效果
EXPLOSION_DURATION = 0.5  # 秒
EXPLOSION_MAX_RADIUS = 30

# 重生时间
RESpawn_TIME = 3  # 秒

# 计分设置
SCORE_HIT = 10
SCORE_HIT_BY = -5
WIN_SCORE = 50
