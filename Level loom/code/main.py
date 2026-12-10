import pygame
from settings import *

from editor import Editor

class Main:
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HIGHT))
        self.clock = pygame.time.clock()

        self.editor = Editor ()
    def run(self):
        while True:
            dt = self.clock.trick() / 1000

            self.editor.run(dt)
            pugame.display.update()

    if __name__ == '__main__':
        main = Main()
        main.run()