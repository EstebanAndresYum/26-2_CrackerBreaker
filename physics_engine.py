"""Rigid-body world, click-based fracture orchestration."""
import pymunk as pm
from shapely.geometry import Polygon
from settings import MIN_AREA, MAX_BODIES, GRAVITY, WALLS
from fragment import create_fragment
from fracture import split_polygon
from particle import ParticleSystem

class Simulation:
    def __init__(self):
        self.space=pm.Space(); self.space.gravity=(0,GRAVITY)
        self.space.iterations=20
        self.fragments={}; self.particles=ParticleSystem()
        for a,b in WALLS:
            s=pm.Segment(self.space.static_body,a,b,5); s.friction=.85; s.elasticity=.08; s.collision_type=2; self.space.add(s)
        self.spawn()

    def spawn(self):
        if len(self.fragments)>=MAX_BODIES: return
        x,y=500,230
        pts=[(-145,-88),(135,-88),(145,-78),(145,78),(135,88),(-135,88),(-145,78),(-145,-78)]
        self.add(Polygon([(x+a,y+b) for a,b in pts]))

    def add(self, poly, velocity=(0,0), omega=0):
        shape, fragment = create_fragment(poly, velocity, omega)
        self.space.add(shape.body, shape)
        self.fragments[shape] = fragment
        return shape

    def pick(self,pos):
        hits=self.space.point_query(pos,0,pm.ShapeFilter())
        return next((h.shape for h in hits if h.shape in self.fragments),None)

    def fracture(self,s,point):
        strength = 65
        if s not in self.fragments: return
        area=self.fragments[s].area
        if area<MIN_AREA*3 or len(self.fragments)>=MAX_BODIES-1: return
        b=s.body; poly=Polygon([tuple(b.local_to_world(v)) for v in s.get_vertices()])
        if not poly.is_valid: return
        n=min(12,max(2,int(2+strength/13)),int(area/MIN_AREA),MAX_BODIES-len(self.fragments)+1)
        parts=split_polygon(poly,point,n)
        if len(parts)<2: return
        velocities=[]; kicks=[]
        for p in parts:
            c=pm.Vec2d(p.centroid.x,p.centroid.y); velocities.append(b.velocity_at_world_point(c))
            d=c-pm.Vec2d(*point); kicks.append(d.normalized()*strength*2.2 if d.length>0.001 else pm.Vec2d(0,0))
        mean=sum((k*p.area for k,p in zip(kicks,parts)),pm.Vec2d(0,0))/area
        omega=b.angular_velocity
        self.space.remove(s,b); del self.fragments[s]
        for p,v,k in zip(parts,velocities,kicks): self.add(p,v+k-mean,omega)
        self.particles.emit(point,strength)

    def step(self, dt):
        self.space.step(dt)
        self.particles.step(dt)
