import pygame
import numpy as np
import csv

from node import Node
from sim import Simulation

if __name__ == "__main__":
    s = Simulation()

    with open("data.csv", newline='') as csvfile:
        spamreader = csv.reader(csvfile, delimiter=',', quotechar='"')
        for row in spamreader:
            #print(row)
            pass

    s.run()

