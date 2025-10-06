import math
import numpy as np
import pygame

from typing import Any, Self
from constants import GRAVITATIONAL_CONSTANT, MASS_OF_EARTH, MAX_GRAVITATIONAL_FORCE

class Node:

    def __init__(self, x: int, y: int, mass=MASS_OF_EARTH, unmovable=False, radius=5) -> None:
        """
        Args:
            mass (float): The mass of this node in Kilograms
            radius (int): The size of the node
            unmovable (bool): Is this node unmovable? If True, this node's position will not
                be affected by physics updates (ie. other nodes or connections)
        """
        self.mass = mass
        self.radius = radius
        self.unmovable = unmovable
        self.pos = np.array([x, y])
        self.velocity = np.zeros(2)
        self.attributes = dict()
        self.bounding_box = pygame.Rect(0, 0, 2*radius, 2*radius)
        self.connections = []
        # Sets the color of the node
        self.set_highlight(False)

    def set_pos(self, pos: np.ndarray) -> None:
        """
        Sets the position of this node to pos

        Args:
            pos (ndarray): An array with two elements representing x and y
        """
        self.pos = pos
        self.bounding_box.x = pos[0] - self.radius
        self.bounding_box.y = pos[1] - self.radius

    def set_highlight(self, highlighted: bool) -> None:
        """
        Highlights the node and will set it back to its normal color when done

        Args:
            highlighted (bool): Is this node highlighted ?
        """
        if highlighted:
            self.color = (255, 255, 200)
        elif self.unmovable:
            self.color = (255, 120, 79)
        else:
            self.color = (220, 40, 39)

    def add_attribute(self, field: str, record: Any) -> None:
        """
        Args:
            field (str): A string describing the type of data held in record
            record (Any): The data to be recorded
        """
        self.attributes[field] = record

    def add_connection(self, node: Self):
        """
        Args:
            node (Node): Another node which this node is connected to
        """
        self.connections.append(node)
            
    def add_to_velocity(self, vec: np.ndarray) -> None:
        """
        Adds vec to this node's velocity

        Args:
            vec (np.ndarray): An array of length 2 representing velocity in x and y
        """
        # Ignores if this node is unmovable
        if self.unmovable:
            return
        self.velocity = self.velocity + vec

    def apply_gravity_force_from(self, other) -> None:
        # Stopping the object applying the force on its self
        if self is other:
            return None

        theta = math.atan2(other.pos[1] - self.pos[1], other.pos[0] - self.pos[0])

        distance = math.sqrt((other.pos[0] - self.pos[0])**2 + (other.pos[1] - self.pos[1])**2)
        
        if distance < self.radius * 2:
            return None

        # F = (G * m1 * m2) / r^2
        force = min(GRAVITATIONAL_CONSTANT * (self.mass * other.mass) / (distance**2), MAX_GRAVITATIONAL_FORCE)

        # F=ma rearranged to a=F/m
        accel = 0
        if self.mass:
            accel = force / self.mass

        self.add_to_velocity(np.array([int(math.cos(theta) * accel), int(math.sin(theta) * accel)]))

    def update_physics(self, dt: float) -> None:
        # Ignores if this node is unmovable
        if self.unmovable:
            return

        # slowly decaying velocity (drag/friction)
        #self.velocity *= (0.9835 * dt)

        self.pos = self.pos + (self.velocity * 0.9835 * dt)
        self.pos.round(decimals=0)

        # Moving the bounding box to cover the node
        self.bounding_box.x = self.pos[0] - self.radius
        self.bounding_box.y = self.pos[1] - self.radius

    def draw(self, screen: pygame.display) -> None:
        """
        Draws this node to the screen

        Args:
            screen (pygame.display): The display for this program
        """
        # The bounding box of the node
        # pygame.draw.rect(screen, (200, 200, 200), self.bounding_box)

        pygame.draw.circle(screen, self.color, self.pos, self.radius)

    def __str__(self) -> str:
        return f"Node at ({self.pos[0]}, {self.pos[1]})"

