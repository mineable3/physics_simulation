import pygame
import numpy as np

from node import Node
from connection import Connection

class Node_Factory:

    def __init__(self):
        pass

    @staticmethod
    def create_node(x: int, y: int, unmovable=False) -> Node:
        """
        Creates a node at the given location

        Args:
            x (int): This node's x-coordinate
            y (int): This node's y-coordinate
            unmovable (bool): Is this node unmovable? If True, this node's position will not
                be affected by physics updates (ie. other nodes or connections)

        Returns:
            A new Node created with the given parameters
        """
        node = Node(unmovable=unmovable)

        node.set_pos(np.array([x, y]))

        return node

    @staticmethod
    def make_connection(node1, node2) -> Connection:
        connection = Connection(node1, node2)

        return connection

