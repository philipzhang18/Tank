"""
子弹类
实现子弹的移动、碰撞检测和销毁
"""

import pygame
from pygame.math import Vector2
import config


class Bullet:
    """子弹类"""
    
    def __init__(self, x, y, direction, owner_id):
        """
        初始化子弹
        :param x: 起始x坐标
        :param y: 起始y坐标
        :param direction: 方向向量（归一化）
        :param owner_id: 发射者ID（1或2）
        """
        self.pos = Vector2(x, y)
        self.direction = direction.normalize()
        self.speed = config.BULLET_SPEED
        self.owner_id = owner_id
        self.radius = config.BULLET_RADIUS
        self.alive = True
        
        # 创建碰撞矩形（用于快速检测）
        self.rect = pygame.Rect(
            int(self.pos.x - self.radius),
            int(self.pos.y - self.radius),
            self.radius * 2,
            self.radius * 2
        )
    
    def update(self, dt):
        """
        更新子弹位置
        :param dt: 时间差（秒）
        """
        if not self.alive:
            return
        
        # 移动子弹
        self.pos += self.direction * self.speed * dt
        
        # 更新碰撞矩形
        self.rect.x = int(self.pos.x - self.radius)
        self.rect.y = int(self.pos.y - self.radius)
        
        # 边界检测，飞出屏幕则销毁
        if (self.pos.x < 0 or self.pos.x > config.WINDOW_WIDTH or
            self.pos.y < 0 or self.pos.y > config.WINDOW_HEIGHT):
            self.alive = False
    
    def check_collision_tank(self, tank):
        """
        检查与坦克的碰撞
        :param tank: Tank对象
        :return: 是否碰撞
        """
        if not self.alive or not tank.alive or tank.player_id == self.owner_id:
            return False
        
        # 使用圆形与矩形碰撞检测
        # 计算矩形中心到圆心的距离
        closest_x = max(tank.rect.left, min(self.pos.x, tank.rect.right))
        closest_y = max(tank.rect.top, min(self.pos.y, tank.rect.bottom))
        
        distance = Vector2(self.pos.x - closest_x, self.pos.y - closest_y).length()
        
        return distance < self.radius
    
    def check_collision_wall(self, wall):
        """
        检查与墙体的碰撞
        :param wall: Wall对象
        :return: 是否碰撞
        """
        if not self.alive:
            return False
        
        return self.rect.colliderect(wall.rect)
    
    def destroy(self):
        """销毁子弹"""
        self.alive = False
    
    def draw(self, screen):
        """绘制子弹"""
        if not self.alive:
            return
        
        # 根据所有者设置颜色
        color = config.PLAYER1_COLOR if self.owner_id == 1 else config.PLAYER2_COLOR
        pygame.draw.circle(screen, color, (int(self.pos.x), int(self.pos.y)), self.radius)
        pygame.draw.circle(screen, config.COLOR_BLACK, (int(self.pos.x), int(self.pos.y)), self.radius, 1)

