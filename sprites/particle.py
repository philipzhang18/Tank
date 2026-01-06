import pygame
from pygame.math import Vector2
import random
from config import *
from .gameobject import GameObject

class Particle(GameObject):
    """粒子类"""
    def __init__(self, x, y, color, lifetime, speed=100):
        super().__init__(x, y)
        self.color = color
        self.lifetime = lifetime
        self.remaining_lifetime = lifetime
        self.speed = speed
        
        # 随机方向
        angle = random.uniform(0, 2 * 3.14159)
        self.velocity = Vector2(
            random.cos(angle) * speed,
            random.sin(angle) * speed
        )
        
        # 粒子大小
        self.size = random.randint(1, 3)
        self.active = True
    
    def update(self, dt):
        """更新粒子状态"""
        if not self.active:
            return
        
        self.remaining_lifetime -= dt
        if self.remaining_lifetime <= 0:
            self.active = False
            return
        
        # 移动粒子
        self.x += self.velocity.x * dt
        self.y += self.velocity.y * dt
        
        # 重力效果
        self.velocity.y += 100 * dt
    
    def draw(self, surface):
        """绘制粒子"""
        if self.active:
            # 透明度随生命周期变化
            alpha = int(255 * (self.remaining_lifetime / self.lifetime))
            color = (*self.color, alpha)
            
            # 创建带透明度的表面
            particle_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, color, (self.size, self.size), self.size)
            
            surface.blit(particle_surface, (int(self.x - self.size), int(self.y - self.size)))

class Explosion(GameObject):
    """爆炸效果类"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.lifetime = EXPLOSION_DURATION
        self.remaining_lifetime = EXPLOSION_DURATION
        self.max_radius = EXPLOSION_MAX_RADIUS
        self.active = True
    
    def update(self, dt):
        """更新爆炸状态"""
        if not self.active:
            return
        
        self.remaining_lifetime -= dt
        if self.remaining_lifetime <= 0:
            self.active = False
    
    def draw(self, surface):
        """绘制爆炸"""
        if not self.active:
            return
        
        # 爆炸半径随时间变化
        progress = 1 - (self.remaining_lifetime / self.lifetime)
        current_radius = int(self.max_radius * progress)
        
        # 透明度随时间变化
        alpha = int(255 * (1 - progress))
        
        # 创建带透明度的爆炸效果
        explosion_surface = pygame.Surface((current_radius * 2, current_radius * 2), pygame.SRCALPHA)
        
        # 绘制爆炸圆圈
        for i in range(3):  # 3帧效果
            ring_radius = current_radius // 3 * (i + 1)
            ring_alpha = alpha // (i + 1)
            pygame.draw.circle(explosion_surface, (255, 255, 0, ring_alpha), 
                             (current_radius, current_radius), ring_radius, 2)
        
        surface.blit(explosion_surface, (int(self.x - current_radius), int(self.y - current_radius)))
