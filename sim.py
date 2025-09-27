import csv
import pygame
import numpy as np
import math

from node import Node
from node_factory import Node_Factory

class Simulation:

    def __init__(self):
        self.nodes = [Node_Factory.create_node(600, 300, True)]
        self.selected = []
        self.connections = []

    def connection_force(self, distance: float, desired_distance=60, standard_force=50) -> float:
        return -standard_force * math.e**(-((distance - desired_distance)/(0.5*standard_force))**4) + standard_force

    def repelling_force(self, distance: float, desired_distance=50, standard_force=50) -> float:
        if distance >= desired_distance:
            return 0.0
        else:
            # Opposite of the connection force (attracting) is the repelling force
            return -self.connection_force(distance, desired_distance, standard_force)

    def create_nodes(self, file_name: str) -> None:
        with open(file_name, newline='') as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',', quotechar='"')
            header = ""
            for i, row in enumerate(spamreader):
                if i == 0:
                    header = row
                node = Node_Factory.create_node(600+20*i, 300+(i%2), i==0)
                for j in range(4):
                    node.add_attribute(header[j], row[j])

                self.nodes.append(node)

    def create_links(self, file_name: str) -> None:
        with open(file_name, newline='') as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',', quotechar='"')
            header = ""
            for i, row in enumerate(spamreader):
                if i == 0:
                    header = row
                for j in range(4):
                    node.add_attribute(header[j], row[j])

                self.nodes.append(node)

    def run(self):
        # pygame setup
        pygame.init()
        screen = pygame.display.set_mode((1200, 600))
        running = True
        clock = pygame.time.Clock()

        rng = np.random.default_rng()

        physics_counter = 0
        max_physics_iterations = 100_000

        self.create_nodes("data.csv")

        while running:
            dt = clock.tick(60) / 1000.0 # Limit to 60 FPS, get delta time in seconds

            screen.fill((0,0,0))

            # Drawing and physics
            
            if physics_counter < max_physics_iterations:

                # Physics loop
                for n in self.nodes:
                    n.update_physics(dt)

                    # Apply attractive force for all of n's connections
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
            physics_counter += 1

        pygame.quit()

