"""
坦克类
实现双人坦克的移动、旋转和射击控制
"""

import pygame
from pygame.math import Vector2
import config


class Tank:
    """坦克类，支持双人控制"""
    
    def __init__(self, x, y, color, controls, player_id):
        """
        初始化坦克
        :param x: 初始x坐标
        :param y: 初始y坐标
        :param color: 坦克颜色
        :param controls: 控制键字典 {'up': key, 'down': key, 'left': key, 'right': key, 'fire': key}
        :param player_id: 玩家ID（1或2）
        """
        # 确保坐标为整数
        self.rect = pygame.Rect(int(x), int(y), config.TANK_WIDTH, config.TANK_HEIGHT)
        self.color = color
        self.controls = controls
        self.player_id = player_id
        
        # 方向向量，初始朝上
        self.direction = Vector2(0, -1)
        self.speed = config.TANK_SPEED
        
        # 射击相关
        self.last_shot_time = 0
        self.bullets = []  # 当前坦克发射的子弹列表
        
        # 状态
        self.alive = True
        self.respawn_timer = 0
        
    def update(self, dt, walls, keys_pressed=None):
        """
        更新坦克状态
        :param dt: 时间差（秒）
        :param walls: 墙体列表，用于碰撞检测
        :param keys_pressed: 按下的键集合（事件驱动方式）
        """
        if not self.alive:
            # 重生倒计时
            self.respawn_timer -= dt
            if self.respawn_timer <= 0:
                self.respawn()
            return
        
        # 直接使用get_pressed()，这是最可靠的方法
        # 同时检查事件驱动的keys_pressed作为备用
        keys_state = pygame.key.get_pressed()
        
        moved = False
        old_rect = self.rect.copy()
        
        # 处理移动 - 优先使用get_pressed()，同时检查事件驱动的集合
        # 这样可以确保即使事件丢失也能检测到按键
        up_pressed = keys_state[self.controls['up']] or (keys_pressed and self.controls['up'] in keys_pressed)
        down_pressed = keys_state[self.controls['down']] or (keys_pressed and self.controls['down'] in keys_pressed)
        left_pressed = keys_state[self.controls['left']] or (keys_pressed and self.controls['left'] in keys_pressed)
        right_pressed = keys_state[self.controls['right']] or (keys_pressed and self.controls['right'] in keys_pressed)
        
        if up_pressed:
            self.direction = Vector2(0, -1)
            self.rect.y -= self.speed * dt
            moved = True
        elif down_pressed:
            self.direction = Vector2(0, 1)
            self.rect.y += self.speed * dt
            moved = True
        elif left_pressed:
            self.direction = Vector2(-1, 0)
            self.rect.x -= self.speed * dt
            moved = True
        elif right_pressed:
            self.direction = Vector2(1, 0)
            self.rect.x += self.speed * dt
            moved = True
        
        # 确保坐标为整数（pygame.Rect需要整数）
        self.rect.x = int(self.rect.x)
        self.rect.y = int(self.rect.y)
        
        # 边界检测
        self.rect.x = max(0, min(self.rect.x, config.WINDOW_WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, config.WINDOW_HEIGHT - self.rect.height))
        
        # 墙体碰撞检测
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                self.rect = old_rect
                break
    
    def can_fire(self, current_time):
        """检查是否可以开火（冷却时间）"""
        return current_time - self.last_shot_time >= config.BULLET_COOLDOWN
    
    def fire(self, current_time):
        """
        发射子弹
        :param current_time: 当前时间（秒）
        :return: Bullet对象或None
        """
        if not self.alive or not self.can_fire(current_time):
            return None
        
        self.last_shot_time = current_time
        
        # 计算子弹起始位置（炮管位置）
        from .bullet import Bullet
        center = Vector2(self.rect.center)
        bullet_start = center + self.direction * (config.TANK_WIDTH // 2 + config.BULLET_RADIUS)
        
        bullet = Bullet(
            bullet_start.x,
            bullet_start.y,
            self.direction,
            self.player_id
        )
        
        return bullet
    
    def take_hit(self):
        """坦克被击中"""
        self.alive = False
        self.respawn_timer = config.RESPAWN_TIME
    
    def respawn(self):
        """重生坦克"""
        import random
        # 随机位置重生
        self.rect.x = random.randint(50, config.WINDOW_WIDTH - 50 - self.rect.width)
        self.rect.y = random.randint(50, config.WINDOW_HEIGHT - 50 - self.rect.height)
        self.alive = True
        self.respawn_timer = 0
        self.direction = Vector2(0, -1)  # 重置方向
    
    def draw(self, screen):
        """绘制坦克"""
        if not self.alive:
            return
        
        # 绘制坦克主体（矩形）
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, config.COLOR_BLACK, self.rect, 2)
        
        # 绘制炮管（指示方向）
        center = Vector2(self.rect.center)
        barrel_end = center + self.direction * (config.TANK_WIDTH // 2 + 10)
        pygame.draw.line(
            screen,
            config.COLOR_BLACK,
            center,
            barrel_end,
            4
        )
        
        # 绘制玩家标识
        try:
            font = pygame.font.Font(None, 20)
        except:
            font = pygame.font.SysFont('arial', 20)
        text = font.render(f"P{self.player_id}", True, config.COLOR_WHITE)
        text_rect = text.get_rect(center=(self.rect.centerx, self.rect.centery))
        screen.blit(text, text_rect)

