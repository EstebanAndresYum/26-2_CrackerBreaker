"""Pygame world and HUD rendering."""
import pygame as pg
from settings import WALLS

def draw_world(screen, sim):
    screen.fill((29,27,25))
    pg.draw.rect(screen,(49,43,37),(25,80,950,570),border_radius=8)
    for a,b in WALLS: pg.draw.line(screen,(114,100,85),a,b,8)
    for s,fragment in sim.fragments.items():
        dots,tint=fragment.dots,fragment.tint
        b=s.body; pts=[tuple(b.local_to_world(v)) for v in s.get_vertices()]
        pg.draw.polygon(screen,(205+tint,155+tint,88+tint),pts)
        pg.draw.polygon(screen,(125,77,35),pts,2)
        for p,r in dots: pg.draw.circle(screen,(151,102,52),b.local_to_world(p),r)
    for p,v,life,r in sim.particles.items: pg.draw.circle(screen,(227,187,116),p,r)


def draw_hud(screen, sim, font, small):
    screen.blit(font.render(f'CRACKER LAB    Pieces: {len(sim.fragments)}', True, (245,225,192)), (25,15))
    screen.blit(small.render('Left click: break | R: reset', True, (199,190,178)), (25,46))
