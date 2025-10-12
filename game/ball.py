# game/ball.py

import pygame
import random

class Ball:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.rect = pygame.Rect(self.screen_width / 2 - 15, self.screen_height / 2 - 15, 30, 30)
        self.speed_x = 7 * random.choice((1, -1))
        self.speed_y = 7 * random.choice((1, -1))
        self.color = (200, 200, 200)

    def move(self):
        """Moves the ball and returns the type of bounce if one occurs."""
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # --- UPDATED: Signal a wall bounce ---
        if self.rect.top <= 0 or self.rect.bottom >= self.screen_height:
            self.speed_y *= -1
            return 'wall_bounce' # Return an event signal
        
        return None # Return nothing if no bounce occurs

    def reset(self):
        """Resets the ball to the center with a random direction."""
        self.rect.center = (self.screen_width / 2, self.screen_height / 2)
        self.speed_y *= random.choice((1, -1))
        self.speed_x *= random.choice((1, -1))

    def draw(self, screen):
        """Draws the ball on the screen."""
        pygame.draw.ellipse(screen, self.color, self.rect)