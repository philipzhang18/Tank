import pygame
import random
from pygame.math import Vector2
from config import *
from .gameobject import GameObject
from .bullet import Bullet

class Tank(GameObject):
    """坦克类"""
    def __init__(self, x, y, color, controls, player_id):
        super().__init__(x, y)
        self.rect = pygame.Rect(x, y, TANK_WIDTH, TANK_HEIGHT)
        self.color = color
        self.controls = controls  # {'up': key, 'down': key, 'left': key, 'right': key, 'fire': key}
        self.direction = Vector2(0, -1)  # 初始朝上
        self.speed = TANK_SPEED
        self.last_fire_time = 0
        self.alive = True
        self.respawn_timer = 0
        self.player_id = player_id
    
    def update(self, dt, walls, bullets):
        """更新坦克状态"""
        if not self.alive:
            self.respawn_timer -= dt
            if self.respawn_timer <= 0:
                self.respawn(walls)
            return
        
        keys = pygame.key.get_pressed()
        old_rect = self.rect.copy()
        
        # 处理移动
        if keys[self.controls['up']]:
            self.direction = Vector2(0, -1)
            self.rect.y -= self.speed * dt
        if keys[self.controls['down']]:
            self.direction = Vector2(0, 1)
            self.rect.y += self.speed * dt
        if keys[self.controls['left']]:
            self.direction = Vector2(-1, 0)
            self.rect.x -= self.speed * dt
        if keys[self.controls['right']]:
            self.direction = Vector2(1, 0)
            self.rect.x += self.speed * dt
        
        # 边界检测
        self.rect.clamp_ip(pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # 墙体碰撞检测
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                self.rect = old_rect
                break
    
    def draw(self, surface):
        """绘制坦克"""
        if not self.alive:
            # 绘制重生倒计时
            font = pygame.font.Font(None, 36)
            text = font.render(f"{int(self.respawn_timer + 1)}", True, COLORS['WHITE'])
            text_rect = text.get_rect(center=(self.x, self.y))
            surface.blit(text, text_rect)
            return
        
        # 绘制坦克车身
        pygame.draw.rect(surface, self.color, self.rect)
        
        # 绘制坦克炮管
        center = self.rect.center
        end_pos = Vector2(center) + self.direction * (TANK_WIDTH // 2 + 10)
        pygame.draw.line(surface, self.color, center, end_pos, 4)
        
        # 绘制坦克中心
        pygame.draw.circle(surface, COLORS['BLACK'], center, 5)
    
    def fire(self, current_time):
        """发射子弹"""
        if not self.alive:
            return None
            
        if current_time - self.last_fire_time > BULLET_COOLDOWN:
            self.last_fire_time = current_time
            # 计算子弹起始位置（炮管末端）
            center = Vector2(self.rect.center)
            start_pos = center + self.direction * (TANK_WIDTH // 2 + 10)
            return Bullet(start_pos.x, start_pos.y, self.direction, self.player_id)
        return None
    
    def respawn(self, walls):
        """重生，确保位置不会与墙体重叠"""
        # 尝试找到一个安全的位置
        for _ in range(100):  # 最多尝试100次
            # 随机选择位置
            x = random.randint(0, SCREEN_WIDTH - TANK_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT - TANK_HEIGHT)
            
            # 创建临时矩形进行碰撞检测
            temp_rect = pygame.Rect(x, y, TANK_WIDTH, TANK_HEIGHT)
            
            # 检查是否与任何墙体重叠
            safe = True
            for wall in walls:
                if wall.active and temp_rect.colliderect(wall.rect):
                    safe = False
                    break
            
            # 如果找到安全位置，就重生
            if safe:
                self.x = x
                self.y = y
                self.rect = temp_rect
                self.direction = Vector2(0, -1)
                self.alive = True
                self.respawn_timer = 0
                return
        
        # 如果没有找到安全位置，就使用默认位置
        self.x = 50
        self.y = 50
        self.rect = pygame.Rect(self.x, self.y, TANK_WIDTH, TANK_HEIGHT)
        self.direction = Vector2(0, -1)
        self.alive = True
        self.respawn_timer = 0
    
    def take_damage(self):
        """受到伤害"""
        self.alive = False
        self.respawn_timer = RESpawn_TIME
