# game/game_engine.py

import pygame
import sys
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

        # Colors and Fonts
        self.bg_color = pygame.Color('grey12')
        self.light_grey = (200, 200, 200)
        self.game_font = pygame.font.Font("freesansbold.ttf", 32)
        self.game_over_font = pygame.font.Font("freesansbold.ttf", 74)
        # --- NEW: Font for replay options ---
        self.options_font = pygame.font.Font("freesansbold.ttf", 28)

        # --- UPDATED: Game State Management ---
        self.game_state = 'playing' # Can be 'playing' or 'game_over'
        self.winning_score = 5 # Target score to win
        self.winner_text = ""
        
        # Score
        self.player_score = 0
        self.opponent_score = 0
        
        self.clock = pygame.time.Clock()

    def handle_events(self):
        """Processes all user input based on the current game state."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False # Signal to exit the game

            if self.game_state == 'playing':
                # Handle player movement only when the game is active
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP: self.player.speed -= 7
                    if event.key == pygame.K_DOWN: self.player.speed += 7
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_UP: self.player.speed += 7
                    if event.key == pygame.K_DOWN: self.player.speed -= 7
            
            # --- NEW: Handle input on the game over screen ---
            elif self.game_state == 'game_over':
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3: self.reset_game(3)
                    if event.key == pygame.K_5: self.reset_game(5)
                    if event.key == pygame.K_7: self.reset_game(7)
                    if event.key == pygame.K_ESCAPE: return False # Exit

        return True # Signal to continue the game

    def update_game_state(self):
        """Updates the position of all game elements."""
        self.ball.move()
        self.player.move()
        self.opponent.move_ai(self.ball.rect)
        self.check_collisions()

    def check_collisions(self):
        """Handles paddle collisions, scoring, and win conditions."""
        if self.ball.rect.colliderect(self.player.rect):
            self.ball.speed_x *= -1
            self.ball.rect.right = self.player.rect.left
        
        if self.ball.rect.colliderect(self.opponent.rect):
            self.ball.speed_x *= -1
            self.ball.rect.left = self.opponent.rect.right

        # Scoring logic
        if self.ball.rect.left <= 0:
            self.player_score += 1
            self.ball.reset()
        if self.ball.rect.right >= self.screen_width:
            self.opponent_score += 1
            self.ball.reset()
            
        # --- UPDATED: Check for win condition using winning_score ---
        if self.player_score >= self.winning_score:
            self.winner_text = "Player Wins!"
            self.game_state = 'game_over'
        
        if self.opponent_score >= self.winning_score:
            self.winner_text = "AI Wins!"
            self.game_state = 'game_over'

    # --- NEW: Method to reset the game for a new match ---
    def reset_game(self, winning_score):
        """Resets scores, sets a new winning score, and restarts play."""
        self.winning_score = winning_score
        self.player_score = 0
        self.opponent_score = 0
        self.ball.reset()
        self.game_state = 'playing'

    def draw_elements(self):
        """Draws all game elements based on the current game state."""
        self.screen.fill(self.bg_color)
        
        # Always draw the basic game elements
        self.ball.draw(self.screen)
        self.player.draw(self.screen)
        self.opponent.draw(self.screen)
        pygame.draw.aaline(self.screen, self.light_grey, (self.screen_width / 2, 0), (self.screen_width / 2, self.screen_height))
        
        # Draw scores
        player_text = self.game_font.render(f"{self.player_score}", False, self.light_grey)
        self.screen.blit(player_text, (660, 470))
        opponent_text = self.game_font.render(f"{self.opponent_score}", False, self.light_grey)
        self.screen.blit(opponent_text, (600, 470))
        
        # --- UPDATED: Draw game over screen if the state is 'game_over' ---
        if self.game_state == 'game_over':
            # Display winner text
            end_text_surface = self.game_over_font.render(self.winner_text, True, self.light_grey)
            end_text_rect = end_text_surface.get_rect(center=(self.screen_width / 2, self.screen_height / 2 - 80))
            self.screen.blit(end_text_surface, end_text_rect)

            # Display replay options
            options = ["Best of 3 (Press 3)", "Best of 5 (Press 5)", "Best of 7 (Press 7)", "Exit (Press ESC)"]
            y_offset = 0
            for option in options:
                option_surface = self.options_font.render(option, True, self.light_grey)
                option_rect = option_surface.get_rect(center=(self.screen_width / 2, self.screen_height / 2 + 50 + y_offset))
                self.screen.blit(option_surface, option_rect)
                y_offset += 40

        pygame.display.flip()

    def run(self):
        """The main loop of the game."""
        running = True
        while running:
            running = self.handle_events()
            
            # --- UPDATED: Only update game logic if the state is 'playing' ---
            if self.game_state == 'playing':
                self.update_game_state()
            
            self.draw_elements()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()