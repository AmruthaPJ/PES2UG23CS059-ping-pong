import pygame
import sys # Import sys to use sys.exit()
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
        
        # --- NEW: Font for Game Over message ---
        self.game_over_font = pygame.font.Font("freesansbold.ttf", 74)
        
        # --- NEW: Game State Variables ---
        self.game_over = False
        self.winner_text = ""
        
        # Score
        self.player_score = 0
        self.opponent_score = 0
        
        self.clock = pygame.time.Clock()

    def handle_events(self):
        """Processes all user input and system events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False # Signal to exit the game
            
            # Only handle player input if the game is not over
            if not self.game_over:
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
        # Paddle Collisions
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
            
        # --- NEW: Check for Game Over condition ---
        if self.player_score >= 5:
            self.game_over = True
            self.winner_text = "Player Wins!"
        
        if self.opponent_score >= 5:
            self.game_over = True
            self.winner_text = "AI Wins!"

    def draw_elements(self):
        """Draws all game elements to the screen."""
        self.screen.fill(self.bg_color)
        self.ball.draw(self.screen)
        self.player.draw(self.screen)
        self.opponent.draw(self.screen)
        pygame.draw.aaline(self.screen, self.light_grey, (self.screen_width / 2, 0), (self.screen_width / 2, self.screen_height))
        
        # Draw scores
        player_text = self.game_font.render(f"{self.player_score}", False, self.light_grey)
        self.screen.blit(player_text, (660, 470))
        opponent_text = self.game_font.render(f"{self.opponent_score}", False, self.light_grey)
        self.screen.blit(opponent_text, (600, 470))
        
        # --- NEW: Draw Game Over message if game is over ---
        if self.game_over:
            # Create the text surface
            end_text_surface = self.game_over_font.render(self.winner_text, True, self.light_grey)
            # Get the rectangle of the text surface
            end_text_rect = end_text_surface.get_rect(center=(self.screen_width / 2, self.screen_height / 2))
            # Draw it on the screen
            self.screen.blit(end_text_surface, end_text_rect)

        pygame.display.flip()

    def run(self):
        """The main loop of the game."""
        running = True
        while running:
            running = self.handle_events()
            
            # --- UPDATED: Only update the game state if the game is not over ---
            if not self.game_over:
                self.update_game_state()
            
            self.draw_elements()
            self.clock.tick(60)
        
        # --- NEW: Add a delay before quitting ---
        pygame.time.delay(1000) # Wait 1 second (1000 milliseconds)
        
        pygame.quit()
        sys.exit() # Cleanly exit the program