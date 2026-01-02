"""
双人坦克大战游戏主程序
实现完整的游戏循环、碰撞检测、计分系统和胜负判定
"""

import pygame
import random
import sys
from sprites import Tank, Bullet, Wall, Explosion
import config


class Game:
    """游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption("Tank Battle - Click window to gain focus")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.winner = None
        
        # 确保窗口获得焦点
        pygame.event.set_allowed([pygame.QUIT, pygame.KEYDOWN, pygame.KEYUP])
        
        # 游戏对象
        self.tanks = []
        self.bullets = []
        self.walls = []
        self.explosions = []
        
        # 键盘状态跟踪（用于事件驱动的移动）
        self.keys_pressed = set()
        
        # 计分系统
        self.scores = {1: 0, 2: 0}
        
        # 初始化字体（支持中文）
        self.init_fonts()
        
        # 初始化游戏
        self.init_game()
    
    def init_fonts(self):
        """初始化字体，支持中文显示"""
        # 尝试使用系统字体
        try:
            # Windows系统字体
            import platform
            if platform.system() == 'Windows':
                # 尝试使用微软雅黑
                self.font_large = pygame.font.Font("C:/Windows/Fonts/msyh.ttc", 36)
                self.font_small = pygame.font.Font("C:/Windows/Fonts/msyh.ttc", 24)
            else:
                # Linux/Mac使用默认字体
                self.font_large = pygame.font.Font(None, 36)
                self.font_small = pygame.font.Font(None, 24)
        except:
            # 如果系统字体不可用，使用默认字体
            self.font_large = pygame.font.Font(None, 36)
            self.font_small = pygame.font.Font(None, 24)
    
    def find_valid_position(self, walls, tank_size):
        """找到一个不与墙体碰撞的随机位置"""
        max_attempts = 50
        for _ in range(max_attempts):
            x = random.randint(50, config.WINDOW_WIDTH - 50 - tank_size)
            y = random.randint(50, config.WINDOW_HEIGHT - 50 - tank_size)
            test_rect = pygame.Rect(x, y, tank_size, tank_size)
            
            # 检查是否与任何墙体碰撞
            collision = False
            for wall in walls:
                if test_rect.colliderect(wall.rect):
                    collision = True
                    break
            
            if not collision:
                return x, y
        
        # 如果找不到，返回默认位置
        return 50, 50
    
    def init_game(self):
        """初始化游戏对象"""
        # 先创建地图障碍物（5x8迷宫布局）
        self.create_map()
        
        # 创建两个坦克，确保不与墙体碰撞
        # 玩家1：WASD控制，空格开火
        x1, y1 = self.find_valid_position(self.walls, config.TANK_WIDTH)
        tank1 = Tank(
            x=x1,
            y=y1,
            color=config.PLAYER1_COLOR,
            controls={
                'up': pygame.K_w,
                'down': pygame.K_s,
                'left': pygame.K_a,
                'right': pygame.K_d,
                'fire': pygame.K_SPACE
            },
            player_id=1
        )
        
        # 玩家2：方向键控制，回车开火
        x2, y2 = self.find_valid_position(self.walls, config.TANK_WIDTH)
        # 确保两个坦克不重叠
        attempts = 0
        while abs(x2 - x1) < 100 and abs(y2 - y1) < 100 and attempts < 20:
            x2, y2 = self.find_valid_position(self.walls, config.TANK_WIDTH)
            attempts += 1
        
        tank2 = Tank(
            x=x2,
            y=y2,
            color=config.PLAYER2_COLOR,
            controls={
                'up': pygame.K_UP,
                'down': pygame.K_DOWN,
                'left': pygame.K_LEFT,
                'right': pygame.K_RIGHT,
                'fire': pygame.K_RETURN
            },
            player_id=2
        )
        
        self.tanks = [tank1, tank2]
        
        # 重置分数
        self.scores = {1: 0, 2: 0}
        self.game_over = False
        self.winner = None
    
    def create_map(self):
        """创建地图障碍物"""
        self.walls = []
        wall_size = config.WALL_SIZE
        
        # 定义地图布局（1表示普通墙，2表示铁墙，0表示空地）
        # 5x8的网格布局
        map_layout = [
            [1, 0, 1, 0, 1, 0, 1, 0],
            [0, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 2, 0, 0, 0, 2, 0],
            [0, 1, 0, 0, 1, 0, 0, 1],
            [1, 0, 0, 1, 0, 1, 0, 0],
        ]
        
        # 计算网格大小
        grid_width = config.WINDOW_WIDTH // 8
        grid_height = config.WINDOW_HEIGHT // 5
        
        # 根据布局创建墙体
        for row in range(5):
            for col in range(8):
                cell_type = map_layout[row][col]
                if cell_type > 0:
                    x = col * grid_width + (grid_width - wall_size) // 2
                    y = row * grid_height + (grid_height - wall_size) // 2
                    is_iron = (cell_type == 2)
                    wall = Wall(x, y, is_iron)
                    self.walls.append(wall)
    
    def handle_events(self):
        """处理游戏事件"""
        current_time = pygame.time.get_ticks() / 1000.0
        
        # 处理所有待处理的事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                # 记录按键按下
                self.keys_pressed.add(event.key)
                
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    # 重新开始游戏
                    self.init_game()
                elif not self.game_over:
                    # 处理开火
                    for tank in self.tanks:
                        if event.key == tank.controls['fire']:
                            bullet = tank.fire(current_time)
                            if bullet:
                                self.bullets.append(bullet)
            
            elif event.type == pygame.KEYUP:
                # 移除按键释放
                self.keys_pressed.discard(event.key)
            
            # 确保窗口获得焦点时能接收键盘输入
            elif event.type == pygame.ACTIVEEVENT:
                if event.gain == 1:  # 窗口获得焦点
                    pass  # 窗口已激活，可以接收输入
    
    def update(self, dt):
        """更新游戏状态"""
        if self.game_over:
            return
        
        current_time = pygame.time.get_ticks() / 1000.0
        
        # 更新坦克（传递按键状态）
        for tank in self.tanks:
            tank.update(dt, self.walls, self.keys_pressed)
        
        # 更新子弹
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if not bullet.alive:
                self.bullets.remove(bullet)
        
        # 更新爆炸效果
        for explosion in self.explosions[:]:
            if not explosion.update(dt):
                self.explosions.remove(explosion)
        
        # 碰撞检测：子弹 vs 坦克
        for bullet in self.bullets[:]:
            for tank in self.tanks:
                if bullet.check_collision_tank(tank):
                    # 击中坦克
                    tank.take_hit()
                    bullet.destroy()
                    
                    # 创建爆炸效果
                    explosion = Explosion(tank.rect.centerx, tank.rect.centery)
                    self.explosions.append(explosion)
                    
                    # 更新分数
                    owner = bullet.owner_id
                    self.scores[owner] += config.SCORE_HIT
                    self.scores[tank.player_id] += config.SCORE_HIT_BY
                    
                    # 检查获胜条件
                    if self.scores[owner] >= config.WIN_SCORE:
                        self.game_over = True
                        self.winner = owner
                    
                    break
        
        # 碰撞检测：子弹 vs 墙体
        for bullet in self.bullets[:]:
            for wall in self.walls[:]:
                if bullet.check_collision_wall(wall):
                    # 击中墙体
                    destroyed = wall.take_hit()
                    bullet.destroy()
                    
                    if destroyed:
                        # 创建小爆炸效果
                        explosion = Explosion(wall.rect.centerx, wall.rect.centery)
                        self.explosions.append(explosion)
                        # 移除被摧毁的墙体
                        self.walls.remove(wall)
                    
                    break
        
        # 移除已销毁的子弹
        self.bullets = [b for b in self.bullets if b.alive]
    
    def draw_background(self):
        """绘制背景网格"""
        self.screen.fill(config.BG_COLOR)
        
        # 绘制网格线
        grid_size = 40
        for x in range(0, config.WINDOW_WIDTH, grid_size):
            pygame.draw.line(
                self.screen,
                config.GRID_COLOR,
                (x, 0),
                (x, config.WINDOW_HEIGHT),
                1
            )
        for y in range(0, config.WINDOW_HEIGHT, grid_size):
            pygame.draw.line(
                self.screen,
                config.GRID_COLOR,
                (0, y),
                (config.WINDOW_WIDTH, y),
                1
            )
    
    def draw_ui(self):
        """绘制UI（分数、提示等）"""
        # 绘制分数
        score_text1 = self.font_large.render(
            f"Player 1: {self.scores[1]}",
            True,
            config.PLAYER1_COLOR
        )
        score_text2 = self.font_large.render(
            f"Player 2: {self.scores[2]}",
            True,
            config.PLAYER2_COLOR
        )
        
        self.screen.blit(score_text1, (10, 10))
        self.screen.blit(score_text2, (10, 50))
        
        # 绘制控制提示
        if not self.game_over:
            hint_text = self.font_small.render(
                "Player 1: WASD move, SPACE fire | Player 2: Arrow keys move, ENTER fire",
                True,
                config.COLOR_WHITE
            )
            self.screen.blit(hint_text, (10, config.WINDOW_HEIGHT - 30))
            
            # 添加焦点提示
            focus_text = self.font_small.render(
                "Tip: Click window to gain focus",
                True,
                config.COLOR_YELLOW
            )
            self.screen.blit(focus_text, (10, config.WINDOW_HEIGHT - 60))
        
        # 绘制游戏结束画面
        if self.game_over:
            # 半透明遮罩
            overlay = pygame.Surface((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
            overlay.set_alpha(180)
            overlay.fill(config.COLOR_BLACK)
            self.screen.blit(overlay, (0, 0))
            
            # 获胜信息
            winner_text = self.font_large.render(
                f"Player {self.winner} Wins!",
                True,
                config.PLAYER1_COLOR if self.winner == 1 else config.PLAYER2_COLOR
            )
            restart_text = self.font_small.render(
                "Press R to restart | ESC to exit",
                True,
                config.COLOR_WHITE
            )
            
            winner_rect = winner_text.get_rect(center=(config.WINDOW_WIDTH // 2, config.WINDOW_HEIGHT // 2 - 20))
            restart_rect = restart_text.get_rect(center=(config.WINDOW_WIDTH // 2, config.WINDOW_HEIGHT // 2 + 20))
            
            self.screen.blit(winner_text, winner_rect)
            self.screen.blit(restart_text, restart_rect)
    
    def draw(self):
        """绘制所有游戏对象"""
        # 绘制背景
        self.draw_background()
        
        # 绘制墙体
        for wall in self.walls:
            wall.draw(self.screen)
        
        # 绘制坦克
        for tank in self.tanks:
            tank.draw(self.screen)
        
        # 绘制子弹
        for bullet in self.bullets:
            bullet.draw(self.screen)
        
        # 绘制爆炸效果
        for explosion in self.explosions:
            explosion.draw(self.screen)
        
        # 绘制UI
        self.draw_ui()
        
        pygame.display.flip()
    
    def run(self):
        """运行游戏主循环"""
        # 确保窗口获得焦点
        pygame.event.post(pygame.event.Event(pygame.ACTIVEEVENT, gain=1, state=1))
        
        while self.running:
            dt = self.clock.tick(config.FPS) / 1000.0  # 转换为秒
            
            # 处理所有事件，确保键盘输入被捕获
            self.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()
        sys.exit()


def main():
    """主函数"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

