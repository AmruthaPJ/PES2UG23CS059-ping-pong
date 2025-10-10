import pygame
from .ball import Ball
from .paddle import Paddle

class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen_width = 1280
        self.screen_height = 800
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption('Ping Pong')

        # Game Objects
        self.ball = Ball(self.screen_width, self.screen_height)
        self.player = Paddle(self.screen_width - 20, self.screen_height / 2, self.screen_height)
        self.opponent = Paddle(10, self.screen_height / 2, self.screen_height)

        # Colors and Font
        self.bg_color = pygame.Color('grey12')
        self.light_grey = (200, 200, 200)
        self.game_font = pygame.font.Font("freesansbold.ttf", 32)
        
        # Score
        self.player_score = 0
        self.opponent_score = 0
        
        self.clock = pygame.time.Clock()

    def handle_events(self):
        """Processes all user input and system events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False # Signal to exit the game
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.player.speed -= 7
                if event.key == pygame.K_DOWN:
                    self.player.speed += 7
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    self.player.speed += 7
                if event.key == pygame.K_DOWN:
                    self.player.speed -= 7
        return True # Signal to continue the game

    def update_game_state(self):
        """Updates the position of all game elements and checks for collisions."""
        self.ball.move()
        self.player.move()
        self.opponent.move_ai(self.ball.rect)
        self.check_collisions()

    def check_collisions(self):
        """Handles paddle collisions and scoring."""
        # Paddle Collisions (with tunneling fix)
        if self.ball.rect.colliderect(self.player.rect):
            self.ball.speed_x *= -1
            self.ball.rect.right = self.player.rect.left
        
        if self.ball.rect.colliderect(self.opponent.rect):
            self.ball.speed_x *= -1
            self.ball.rect.left = self.opponent.rect.right

        # Scoring
        if self.ball.rect.left <= 0:
            self.player_score += 1
            self.ball.reset()

        if self.ball.rect.right >= self.screen_width:
            self.opponent_score += 1
            self.ball.reset()

    def draw_elements(self):
        """Draws all game elements to the screen."""
        self.screen.fill(self.bg_color)
        self.ball.draw(self.screen)
        self.player.draw(self.screen)
        self.opponent.draw(self.screen)

        # Draw midline
        pygame.draw.aaline(self.screen, self.light_grey, (self.screen_width / 2, 0), (self.screen_width / 2, self.screen_height))

        # Draw scores
        player_text = self.game_font.render(f"{self.player_score}", False, self.light_grey)
        self.screen.blit(player_text, (660, 470))

        opponent_text = self.game_font.render(f"{self.opponent_score}", False, self.light_grey)
        self.screen.blit(opponent_text, (600, 470))

        pygame.display.flip()

    def run(self):
        """The main loop of the game."""
        running = True
        while running:
            running = self.handle_events()
            self.update_game_state()
            self.draw_elements()
            self.clock.tick(60)
        
        pygame.quit()