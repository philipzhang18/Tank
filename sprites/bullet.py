import pygame
from pygame.math import Vector2
from config import *
from .gameobject import GameObject

class Bullet(GameObject):
    """子弹类"""
    def __init__(self, x, y, direction, owner_id):
        super().__init__(x, y)
        self.direction = direction
        self.speed = BULLET_SPEED
        self.radius = BULLET_RADIUS
        self.owner_id = owner_id  # 谁发射的子弹
        self.active = True
        
        # 计算碰撞矩形
        self.rect = pygame.Rect(
            x - self.radius,
            y - self.radius,
            self.radius * 2,
            self.radius * 2
        )
    
    def update(self, dt, walls, tanks):
        """更新子弹状态"""
        if not self.active:
            return
        
        # 移动子弹
        self.x += self.direction.x * self.speed * dt
        self.y += self.direction.y * self.speed * dt
        
        # 更新碰撞矩形
        self.rect.center = (self.x, self.y)
        
        # 边界检测
        if (self.x < 0 or self.x > SCREEN_WIDTH or 
            self.y < 0 or self.y > SCREEN_HEIGHT):
            self.active = False
            return False  # 没有击中坦克
        
        # 墙体碰撞检测
        for wall in walls:
            if wall.rect.colliderect(self.rect) and wall.active:
                self.active = False
                wall.take_damage()
                return False  # 没有击中坦克
        
        # 坦克碰撞检测
        for tank in tanks:
            if tank.alive and tank.player_id != self.owner_id:
                if tank.rect.colliderect(self.rect):
                    self.active = False
                    tank.take_damage()
                    return True  # 击中了坦克
        
        return False  # 没有击中坦克
    
    def draw(self, surface):
        """绘制子弹"""
        if self.active:
            pygame.draw.circle(surface, COLORS['WHITE'], (int(self.x), int(self.y)), self.radius)
