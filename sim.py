import pygame
import numpy as np
import math

from node import Node
from connection import Connection
from node_factory import Node_Factory

class Simulation:

    def __init__(self):
        self.nodes = [Node_Factory.create_node(600, 300, True)]
        self.selected = []
        self.connections = []

    def connection_force(self, distance: float, desired_distance=60, standard_force=50) -> float:
        return -standard_force * math.e**(-((distance - desired_distance)/(0.5*standard_force))**4) + standard_force

    #hi
    def repelling_force(self, distance: float, desired_distance=50, standard_force=50) -> float:
        if distance >= desired_distance:
            return 0.0
        else:
            # Opposite of the connection force (attracting) is the repelling force
            return -self.connection_force(distance, desired_distance, standard_force)

    def run(self):
        # pygame setup
        pygame.init()
        screen = pygame.display.set_mode((1200, 600))
        running = True
        clock = pygame.time.Clock()

        rng = np.random.default_rng()

        physics_counter = 0
        max_physics_iterations = 1_000

        while running:
            dt = clock.tick(60) / 1000.0 # Limit to 60 FPS, get delta time in seconds

            screen.fill((0,0,0))

            # Drawing and physics
            
            if physics_counter < max_physics_iterations:
                for n in self.nodes:
                    n.update_physics(dt)
                    for con in n.connections:
                        dif = n.pos - con.pos
                        pygame.draw.line(screen, (50, 200, 39), n.pos, con.pos, 1)
                        con.add_to_velocity(dt * self.connection_force(np.hypot(dif[0], dif[1])) * dif)
                    for n2 in self.nodes:
                        if n2 != n:
                            dif = n.pos - n2.pos
                            n2.add_to_velocity(dt * self.repelling_force(np.hypot(dif[0], dif[1])) * dif)
                    n.draw(screen)
            else:
                for n in self.nodes:
                    n.draw(screen)
                    for con in n.connections:
                        pygame.draw.line(screen, (50, 200, 39), n.pos, con.pos, 1)

            #for c in self.connections:
            #    c.draw(screen)
            #    c.update_physics(dt)

            # poll for events
            # pygame.QUIT event means the user clicked X to close your window
            for event in pygame.event.get():
                match event.type:
                    case pygame.QUIT:
                        running = False
                    
                    case pygame.MOUSEBUTTONUP:
                        if physics_counter < max_physics_iterations:
                            for n in self.nodes:
                                if n.bounding_box.collidepoint(pygame.mouse.get_pos()):

                                    if len(self.selected) == 1:
                                        #connection = Node_Factory.make_connection(self.selected[0], n)
                                        #self.connections.append(connection)
                                        self.selected[0].add_connection(n)
                                        n.add_connection(self.selected[0])

                                        self.selected[0].set_highlight(False)
                                        self.selected.clear()
                                        break
                                    else:
                                        n.set_highlight(True)
                                        self.selected.append(n)
                                        break

                    case pygame.KEYUP:
                        match event.key:
                            case pygame.K_SPACE:
                                if physics_counter < max_physics_iterations:
                                    node = Node_Factory.create_node(*pygame.mouse.get_pos())
                                    self.nodes.append(node)
                            case pygame.K_c:
                                for n in self.selected:
                                    n.set_highlight(False)
                                self.selected.clear()

            # flip() the display to put your work on screen
            pygame.display.flip()
            physics_counter += 1

        pygame.quit()

