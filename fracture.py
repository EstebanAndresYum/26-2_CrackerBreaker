"""Pure geometry: impact-biased Voronoi fracture of convex polygons."""
import random
from shapely.geometry import Point, MultiPoint
from shapely.ops import voronoi_diagram

def split_polygon(poly, point, n):
    area = poly.area
    lo,bot,hi,top=poly.bounds; span=max(hi-lo,top-bot)
    sites=[]
    # Mix impact-centered and uniform seeds for smaller pieces near the hit.
    for i in range(n):
        for _ in range(120):
            if i<n*0.65:
                x=random.gauss(point[0],span*.22); y=random.gauss(point[1],span*.22)
            else: x=random.uniform(lo,hi); y=random.uniform(bot,top)
            p=Point(x,y)
            if poly.contains(p) and all(p.distance(q)>2 for q in sites): sites.append(p); break
    if len(sites)<2: return []
    try: cells=voronoi_diagram(MultiPoint(sites),envelope=poly.envelope)
    except Exception: return []
    parts=[]
    for cell in cells.geoms:
        p=cell.intersection(poly)
        if p.geom_type=='Polygon' and p.area>0: parts.append(p)
    if len(parts)<2 or any(p.area<8 or p.convex_hull.area-p.area>1e-5 for p in parts): return []
    if abs(sum(p.area for p in parts)-area)>max(.01,area*1e-6): return []
    return parts
