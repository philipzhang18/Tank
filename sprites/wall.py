"""
墙体类
实现可破坏和不可破坏的墙体
"""

import pygame
import config


class Wall:
    """墙体类"""
    
    def __init__(self, x, y, is_iron=False):
        """
        初始化墙体
        :param x: x坐标
        :param y: y坐标
        :param is_iron: 是否为铁墙（不可破坏）
        """
        self.rect = pygame.Rect(x, y, config.WALL_SIZE, config.WALL_SIZE)
        self.is_iron = is_iron
        self.alive = True
        self.color = config.IRON_WALL_COLOR if is_iron else config.WALL_COLOR
    
    def take_hit(self):
        """
        墙体被击中
        :return: 是否被摧毁
        """
        if self.is_iron:
            # 铁墙不可摧毁
            return False
        
        # 普通墙被摧毁
        self.alive = False
        return True
    
    def draw(self, screen):
        """绘制墙体"""
        if not self.alive:
            return
        
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, config.COLOR_BLACK, self.rect, 2)
        
        # 铁墙添加特殊标记
        if self.is_iron:
            # 绘制对角线表示铁墙
            pygame.draw.line(
                screen,
                config.COLOR_BLACK,
                self.rect.topleft,
                self.rect.bottomright,
                2
            )
            pygame.draw.line(
                screen,
                config.COLOR_BLACK,
                self.rect.topright,
                self.rect.bottomleft,
                2
            )

