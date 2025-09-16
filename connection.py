import pygame
import numpy as np
from node import Node

class Connection:
    
    def __init__(self, node1: Node, node2: Node) -> None:
        self.start = node1
        self.end = node2

    def update_physics(self, dt: float) -> None:
        """
        Updates how this connection affects the physics of the simulation

        Args:
            dt (float): how long it has been since the last physics tic
        """
        self.start.add_to_velocity(dt * (self.start.pos - self.end.pos) * -2.0)
        self.end.add_to_velocity(dt * (self.end.pos - self.start.pos) * -2.0)

    def draw(self, screen: pygame.display, color=(50, 200, 39), thickness=1) -> None:
        """
        Draws the line onto the screen with thickness 1 and RGB (50, 200, 39)

        Args:
            screen (pygame.display): The display of the program window
            color (tuple): The RBG color of this node
            thickness (int): The thickness of the line
        """
        pygame.draw.line(screen, color, self.start.pos, self.end.pos, thickness)

