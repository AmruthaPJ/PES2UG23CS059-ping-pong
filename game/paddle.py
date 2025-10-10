import pygame

class Paddle:
    def __init__(self, x_pos, y_pos, screen_height):
        self.screen_height = screen_height
        self.rect = pygame.Rect(x_pos, y_pos - 70, 10, 140)
        self.speed = 0
        self.ai_speed = 7
        self.color = (200, 200, 200)

    def move(self):
        """Moves the paddle based on its speed and keeps it within the screen."""
        self.rect.y += self.speed
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= self.screen_height:
            self.rect.bottom = self.screen_height

    def move_ai(self, ball_rect):
        """Controls the paddle with simple AI based on the ball's position."""
        if self.rect.top < ball_rect.y:
            self.rect.y += self.ai_speed
        if self.rect.bottom > ball_rect.y:
            self.rect.y -= self.ai_speed
        
        # Keep the AI paddle on screen
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= self.screen_height:
            self.rect.bottom = self.screen_height

    def draw(self, screen):
        """Draws the paddle on the screen."""
        pygame.draw.rect(screen, self.color, self.rect)