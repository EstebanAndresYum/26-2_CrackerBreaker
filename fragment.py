"""Create rigid bodies and store per-fragment visual data."""
import random
from dataclasses import dataclass
import pymunk as pm
from shapely.geometry import Polygon, Point
from settings import DENSITY

@dataclass
class Fragment:
    area: float
    dots: list
    tint: int

def create_fragment(poly, velocity=(0,0), omega=0):
    c=poly.centroid; verts=[(x-c.x,y-c.y) for x,y in list(poly.exterior.coords)[:-1]]
    m=poly.area*DENSITY
    b=pm.Body(m,pm.moment_for_poly(m,verts)); b.position=(c.x,c.y); b.velocity=velocity; b.angular_velocity=omega
    s=pm.Poly(b,verts); s.friction=.8; s.elasticity=.08; s.collision_type=1
    # Stable surface speckles in local coordinates.
    local=Polygon(verts); lo,bot,hi,top=local.bounds; dots=[]
    for _ in range(min(140,int(poly.area/170))):
        p=(random.uniform(lo,hi),random.uniform(bot,top))
        if local.contains(Point(p)) and local.boundary.distance(Point(p))>2: dots.append((p,random.choice([1,2,2,3])))
    return s, Fragment(poly.area, dots, random.randint(-9,9))
