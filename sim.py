import csv
import pygame
import numpy as np
import math

from node import Node
from node_factory import Node_Factory
from constants import GRAVITATIONAL_CONSTANT, MASS_OF_EARTH

class Simulation:

    def __init__(self):
        self.nodes = []
        self.selected = []
        self.connections = []

    def create_nodes(self, file_name: str) -> None:
        with open(file_name, newline='') as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',', quotechar='"')
            for i, values in enumerate(spamreader):
                # for the title row
                if i == 0:
                    continue

                node = Node(x=int(values[0]), y=int(values[1]), mass=MASS_OF_EARTH*(float(values[4])))
                node.add_to_velocity(np.array([int(values[2]), int(values[3])]))

                self.nodes.append(node)

    def run(self):
        # pygame setup
        pygame.init()
        screen = pygame.display.set_mode((1200, 600))
        running = True
        clock = pygame.time.Clock()

        rng = np.random.default_rng()

        self.create_nodes(".\\data.csv")
        self.nodes.append(Node(600, 300, mass=MASS_OF_EARTH*10**9, unmovable=True, radius=10))

        while running:
            dt = clock.tick(60) / 1000.0 # Limit to 60 FPS, get delta time in seconds

            screen.fill((0,0,0))

            # Drawing and physics
            for n in self.nodes:
                for other in self.nodes:
                    n.apply_gravity_force_from(other)

            for n in self.nodes:
                n.update_physics(dt)

            for n in self.nodes:
                n.draw(screen)

            # poll for events
            # pygame.QUIT event means the user clicked X to close your window
            for event in pygame.event.get():
                match event.type:
                    case pygame.QUIT:
                        running = False
                    
                    case pygame.MOUSEBUTTONUP:
                        for n in self.nodes:
                            if n.bounding_box.collidepoint(pygame.mouse.get_pos()):
                                n.set_highlight(True)
                                self.selected.append(n)

                    case pygame.KEYUP:
                        match event.key:
                            case pygame.K_c:
                                for n in self.selected:
                                    n.set_highlight(False)
                                self.selected.clear()
                            case pygame.K_p:
                                for n in self.selected:
                                    print(n)
                                for n in self.selected:
                                    n.set_highlight(False)
                                self.selected.clear()

            # flip() the display to put your work on screen
            pygame.display.flip()

        pygame.quit()

