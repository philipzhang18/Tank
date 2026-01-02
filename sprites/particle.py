"""
粒子特效类
实现爆炸和粒子效果
"""

import pygame
import random
import config


class Particle:
    """单个粒子"""
    
    def __init__(self, x, y, color=None):
        """
        初始化粒子
        :param x: 起始x坐标
        :param y: 起始y坐标
        :param color: 粒子颜色
        """
        self.x = x
        self.y = y
        self.color = color or config.COLOR_ORANGE
        
        # 随机速度
        import math
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(50, 150)
        self.vx = speed * math.cos(angle)
        self.vy = speed * math.sin(angle)
        
        self.lifetime = random.uniform(0.3, 0.6)
        self.age = 0
        self.size = random.randint(2, 5)
    
    def update(self, dt):
        """
        更新粒子
        :param dt: 时间差（秒）
        :return: 是否还存活
        """
        self.age += dt
        if self.age >= self.lifetime:
            return False
        
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        # 重力效果
        self.vy += 100 * dt
        
        return True
    
    def draw(self, screen):
        """绘制粒子"""
        alpha = int(255 * (1 - self.age / self.lifetime))
        if alpha <= 0:
            return
        
        # 创建带透明度的表面
        surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        color_with_alpha = (*self.color, alpha)
        pygame.draw.circle(surf, color_with_alpha, (self.size, self.size), self.size)
        screen.blit(surf, (self.x - self.size, self.y - self.size))


class Explosion:
    """爆炸效果"""
    
    def __init__(self, x, y):
        """
        初始化爆炸
        :param x: 爆炸中心x坐标
        :param y: 爆炸中心y坐标
        """
        self.x = x
        self.y = y
        self.particles = []
        self.lifetime = 0.5
        self.age = 0
        
        # 创建多个粒子
        for _ in range(15):
            color = random.choice([
                config.COLOR_ORANGE,
                config.COLOR_RED,
                config.COLOR_YELLOW
            ])
            self.particles.append(Particle(x, y, color))
    
    def update(self, dt):
        """
        更新爆炸
        :param dt: 时间差（秒）
        :return: 是否还存活
        """
        self.age += dt
        if self.age >= self.lifetime:
            return False
        
        # 更新所有粒子
        self.particles = [p for p in self.particles if p.update(dt)]
        
        return True
    
    def draw(self, screen):
        """绘制爆炸"""
        for particle in self.particles:
            particle.draw(screen)

