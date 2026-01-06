import pygame
from config import *
from .gameobject import GameObject

class Wall(GameObject):
    """墙体类"""
    def __init__(self, x, y, wall_type):
        super().__init__(x, y)
        self.rect = pygame.Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.wall_type = wall_type  # 0: 砖墙, 1: 铁墙
        self.active = True
        self.hp = 1 if wall_type == WALL_TYPES['BRICK'] else float('inf')
    
    def update(self, dt):
        """更新墙体状态"""
        pass
    
    def draw(self, surface):
        """绘制墙体"""
        if not self.active:
            return
        
        color = COLORS['YELLOW'] if self.wall_type == WALL_TYPES['BRICK'] else COLORS['GRAY']
        pygame.draw.rect(surface, color, self.rect)
        
        # 绘制墙体边框
        pygame.draw.rect(surface, COLORS['BLACK'], self.rect, 1)
    
    def take_damage(self):
        """受到伤害"""
        if self.wall_type == WALL_TYPES['BRICK']:
            self.hp -= 1
            if self.hp <= 0:
                self.active = False
    
    def create_maze(wall_grid):
        """从网格创建迷宫墙体"""
        walls = []
        for y in range(len(wall_grid)):
            for x in range(len(wall_grid[y])):
                wall_type = wall_grid[y][x]
                if wall_type != -1:  # -1表示空白
                    wall = Wall(x * WALL_WIDTH, y * WALL_HEIGHT, wall_type)
                    walls.append(wall)
        return walls
