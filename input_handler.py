"""Left-click fracture and reset controls."""
import pygame as pg
from physics_engine import Simulation


def handle_input(sim):
    running, reset = True, False
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
            break
        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            shape = sim.pick(event.pos)
            if shape is not None:
                sim.fracture(shape, event.pos)
        elif event.type == pg.KEYDOWN and event.key == pg.K_r:
            sim = Simulation()
            reset = True
    return sim, running, reset
