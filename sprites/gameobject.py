class GameObject:
    """游戏对象基类"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def draw(self, surface):
        """绘制方法，子类必须实现"""
        pass
    
    def update(self, dt):
        """更新方法，子类可以重写"""
        pass
