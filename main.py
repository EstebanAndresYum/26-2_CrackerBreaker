"""Application entry point and fixed-timestep game loop."""
import pygame as pg
from settings import W, H, PHYSICS_DT
from physics_engine import Simulation
from input_handler import handle_input
from renderer import draw_world, draw_hud

def main():
    pg.init()
    screen = pg.display.set_mode((W,H))
    pg.display.set_caption('Cracker Lab | Recursive Brittle Fracture')
    clock = pg.time.Clock()
    font, small = pg.font.Font(None,25), pg.font.Font(None,20)
    sim, running, acc = Simulation(), True, 0
    while running:
        acc += min(clock.tick(60)/1000, .05)
        sim, running, reset = handle_input(sim)
        if not running: break
        if reset: acc = 0
        while acc >= PHYSICS_DT:
            sim.step(PHYSICS_DT)
            acc -= PHYSICS_DT
        draw_world(screen, sim)
        draw_hud(screen, sim, font, small)
        pg.display.flip()
    pg.quit()

if __name__ == '__main__':
    main()
