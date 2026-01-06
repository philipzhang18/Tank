import pygame
import sys
import random
from pygame.math import Vector2
from config import *
from sprites import Tank, Bullet, Wall, Particle, Explosion

class TankBattleGame:
    """坦克对战游戏主类"""
    def __init__(self):
        # 初始化pygame
        pygame.init()
        
        # 创建游戏窗口
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("坦克对战游戏")
        
        # 设置时钟
        self.clock = pygame.time.Clock()
        self.dt = 0
        
        # 游戏状态
        self.running = True
        self.game_over = False
        self.winner = None
        
        # 初始化游戏对象
        self.tanks = []
        self.bullets = []
        self.walls = []
        self.particles = []
        self.explosions = []
        
        # 初始化玩家分数
        self.scores = [0, 0]
        
        # 初始化游戏
        self.init_game()
    
    def get_safe_spawn_position(self):
        """获取安全的出生位置，确保不会与墙体重叠"""
        for _ in range(100):  # 最多尝试100次
            # 随机选择位置
            x = random.randint(0, SCREEN_WIDTH - TANK_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT - TANK_HEIGHT)
            
            # 创建临时矩形进行碰撞检测
            temp_rect = pygame.Rect(x, y, TANK_WIDTH, TANK_HEIGHT)
            
            # 检查是否与任何墙体重叠
            safe = True
            for wall in self.walls:
                if wall.active and temp_rect.colliderect(wall.rect):
                    safe = False
                    break
            
            # 如果找到安全位置，就返回
            if safe:
                return x, y
        
        # 如果没有找到安全位置，就使用默认位置
        return 50, 50
    
    def init_game(self):
        """初始化游戏对象"""
        # 清空所有对象
        self.tanks.clear()
        self.bullets.clear()
        self.walls.clear()
        self.particles.clear()
        self.explosions.clear()
        self.scores = [0, 0]
        self.game_over = False
        self.winner = None
        
        # 先创建迷宫墙体
        self.create_maze()
        
        # 获取安全的初始位置
        tank1_x, tank1_y = self.get_safe_spawn_position()
        tank2_x, tank2_y = self.get_safe_spawn_position()
        
        # 创建玩家1坦克（WASD控制，空格键开火）
        tank1 = Tank(
            tank1_x, tank1_y, COLORS['RED'],
            {'up': pygame.K_w, 'down': pygame.K_s, 'left': pygame.K_a, 'right': pygame.K_d, 'fire': pygame.K_SPACE},
            0
        )
        self.tanks.append(tank1)
        
        # 创建玩家2坦克（方向键控制，回车键开火）
        tank2 = Tank(
            tank2_x, tank2_y, COLORS['BLUE'],
            {'up': pygame.K_UP, 'down': pygame.K_DOWN, 'left': pygame.K_LEFT, 'right': pygame.K_RIGHT, 'fire': pygame.K_RETURN},
            1
        )
        self.tanks.append(tank2)
    
    def is_spawn_area(self, x, y):
        """判断是否为坦克出生区域"""
        # 定义四个角落的出生区域（每个区域3x3网格）
        spawn_areas = [
            # 左上角
            (0, 0, 2, 2),
            # 右上角
            ((SCREEN_WIDTH // WALL_WIDTH) - 3, 0, 2, 2),
            # 左下角
            (0, (SCREEN_HEIGHT // WALL_HEIGHT) - 3, 2, 2),
            # 右下角
            ((SCREEN_WIDTH // WALL_WIDTH) - 3, (SCREEN_HEIGHT // WALL_HEIGHT) - 3, 2, 2)
        ]
        
        for area_x, area_y, width, height in spawn_areas:
            if area_x <= x <= area_x + width and area_y <= y <= area_y + height:
                return True
        return False
    
    def create_maze(self):
        """创建迷宫"""
        # 重新设计的迷宫布局，更加平衡和有趣
        # 15行20列的完整地图
        # -1: 空白, 0: 砖墙, 1: 铁墙
        wall_grid = [
            # 顶部边界（确保左上角和右上角是空白的）
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
            # 第二行
            [-1, -1, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, -1, -1],
            # 第三行
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, 1, 1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
            # 第四行
            [-1, -1, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, -1, -1],
            # 第五行
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
            # 第六行
            [-1, 0, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, 0, -1],
            # 第七行（中间行，设置对称的铁墙）
            [-1, 1, -1, 1, -1, 1, -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, -1, 1, -1],
            # 第八行
            [-1, 0, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, 0, -1],
            # 第九行
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
            # 第十行
            [-1, 0, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, 0, -1],
            # 第十一行
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, 1, 1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
            # 第十二行
            [-1, -1, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, -1, -1],
            # 第十三行
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
            # 第十四行（确保左下角和右下角是空白的）
            [-1, -1, -1, 0, -1, 0, -1, 0, -1, 0, 0, -1, 0, -1, 0, -1, 0, -1, -1, -1],
            # 底部边界
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]
        ]
        
        self.walls = Wall.create_maze(wall_grid)
        
        # 在随机位置添加一些额外的墙体，增加游戏变化性，但避免坦克出生区域
        for _ in range(5):
            # 尝试找到一个不在出生区域的位置
            for attempt in range(100):
                x = random.randint(1, (SCREEN_WIDTH // WALL_WIDTH) - 2)  # 避免边界
                y = random.randint(1, (SCREEN_HEIGHT // WALL_HEIGHT) - 2)
                
                # 检查是否在出生区域
                if not self.is_spawn_area(x, y):
                    # 检查是否与现有墙体重叠
                    wall_rect = pygame.Rect(x * WALL_WIDTH, y * WALL_HEIGHT, WALL_WIDTH, WALL_HEIGHT)
                    overlap = False
                    for wall in self.walls:
                        if wall.rect.colliderect(wall_rect):
                            overlap = True
                            break
                    
                    if not overlap:
                        wall_type = random.choice([WALL_TYPES['BRICK'], WALL_TYPES['IRON']])
                        wall = Wall(x * WALL_WIDTH, y * WALL_HEIGHT, wall_type)
                        self.walls.append(wall)
                        break
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self.init_game()
    
    def update(self):
        """更新游戏状态"""
        if self.game_over:
            return
        
        # 获取当前时间
        current_time = pygame.time.get_ticks() / 1000
        
        # 更新坦克
        for tank in self.tanks:
            tank.update(self.dt, self.walls, self.bullets)
            
            # 检查开火
            keys = pygame.key.get_pressed()
            if keys[tank.controls['fire']]:
                bullet = tank.fire(current_time)
                if bullet:
                    self.bullets.append(bullet)
        
        # 更新子弹
        for bullet in self.bullets[:]:  # 使用切片避免遍历中修改列表
            hit_tank = bullet.update(self.dt, self.walls, self.tanks)
            if not bullet.active:
                self.bullets.remove(bullet)
                # 添加爆炸效果
                explosion = Explosion(bullet.x, bullet.y)
                self.explosions.append(explosion)
                
                # 只有击中坦克时才更新分数
                if hit_tank:
                    # 击中者得分
                    self.scores[bullet.owner_id] += SCORE_HIT
        
        # 更新墙体
        for wall in self.walls[:]:
            wall.update(self.dt)
            if not wall.active:
                self.walls.remove(wall)
        
        # 更新粒子
        for particle in self.particles[:]:
            particle.update(self.dt)
            if not particle.active:
                self.particles.remove(particle)
        
        # 更新爆炸效果
        for explosion in self.explosions[:]:
            explosion.update(self.dt)
            if not explosion.active:
                self.explosions.remove(explosion)
        
        # 检查游戏结束条件
        for i, score in enumerate(self.scores):
            if score >= WIN_SCORE:
                self.game_over = True
                self.winner = i
                break
    
    def draw(self):
        """绘制游戏画面"""
        # 绘制背景
        self.screen.fill(COLORS['DARK_GREEN'])
        
        # 绘制网格
        for x in range(0, SCREEN_WIDTH, 40):
            pygame.draw.line(self.screen, (0, 50, 0), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(self.screen, (0, 50, 0), (0, y), (SCREEN_WIDTH, y))
        
        # 绘制墙体
        for wall in self.walls:
            wall.draw(self.screen)
        
        # 绘制子弹
        for bullet in self.bullets:
            bullet.draw(self.screen)
        
        # 绘制坦克
        for tank in self.tanks:
            tank.draw(self.screen)
        
        # 绘制粒子
        for particle in self.particles:
            particle.draw(self.screen)
        
        # 绘制爆炸效果
        for explosion in self.explosions:
            explosion.draw(self.screen)
        
        # 使用系统默认支持中文的字体
        font = pygame.font.SysFont('SimHei', 36)  # 使用黑体字体
        score1_text = font.render(f"玩家1分数: {self.scores[0]}", True, COLORS['WHITE'])
        score2_text = font.render(f"玩家2分数: {self.scores[1]}", True, COLORS['WHITE'])
        self.screen.blit(score1_text, (10, 10))
        self.screen.blit(score2_text, (SCREEN_WIDTH - 200, 10))
        
        # 绘制游戏结束画面
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 128))
            self.screen.blit(overlay, (0, 0))
            
            winner_text = font.render(f"玩家{self.winner + 1}获胜!", True, COLORS['WHITE'])
            restart_text = font.render("按R键重新开始，按ESC键退出", True, COLORS['WHITE'])
            
            winner_rect = winner_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            
            self.screen.blit(winner_text, winner_rect)
            self.screen.blit(restart_text, restart_rect)
        
        # 更新显示
        pygame.display.flip()
    
    def run(self):
        """游戏主循环"""
        while self.running:
            # 处理事件
            self.handle_events()
            
            # 更新游戏状态
            self.update()
            
            # 绘制游戏画面
            self.draw()
            
            # 控制帧率
            self.dt = self.clock.tick(FPS) / 1000
        
        # 退出游戏
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = TankBattleGame()
    game.run()
