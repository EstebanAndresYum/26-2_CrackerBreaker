"""Short-lived cracker crumbs."""
import math, random
import pymunk as pm

class ParticleSystem:
    def __init__(self):
        self.items = []

    def emit(self, point, strength):
        for _ in range(min(40,8+int(strength/3))):
            a=random.uniform(0,math.tau); speed=random.uniform(35,180+strength)
            self.items.append([pm.Vec2d(*point),pm.Vec2d(math.cos(a)*speed,math.sin(a)*speed),random.uniform(.18,.6),random.randint(1,3)])

    def step(self, dt):
        for d in self.items:
            d[0]+=d[1]*dt; d[1]+=pm.Vec2d(0,500)*dt; d[2]-=dt
        self.items=[d for d in self.items if d[2]>0]
