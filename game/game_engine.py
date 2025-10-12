# game/game_engine.py

import pygame
import sys
from .ball import Ball
from .paddle import Paddle

class GameEngine:
    def __init__(self):
        pygame.init()
        # --- NEW: Initialize the mixer ---
        pygame.mixer.init()

        self.screen_width = 1280
        self.screen_height = 800
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption('Ping Pong')

        # Game Objects
        self.ball = Ball(self.screen_width, self.screen_height)
        self.player = Paddle(self.screen_width - 20, self.screen_height / 2, self.screen_height)
        self.opponent = Paddle(10, self.screen_height / 2, self.screen_height)

        # --- NEW: Load Sound Effects ---
        # Note: These files must exist in a 'sounds' folder in your project root.
        try:
            self.hit_sound = pygame.mixer.Sound("sounds/hit.wav")
            self.bounce_sound = pygame.mixer.Sound("sounds/bounce.wav")
            self.score_sound = pygame.mixer.Sound("sounds/score.wav")
        except pygame.error as e:
            print(f"Error loading sound files: {e}")
            print("Please ensure you have a 'sounds' folder with hit.wav, bounce.wav, and score.wav")
            sys.exit()

        # Colors and Fonts
        self.bg_color = pygame.Color('grey12')
        self.light_grey = (200, 200, 200)
        self.game_font = pygame.font.Font("freesansbold.ttf", 32)
        self.game_over_font = pygame.font.Font("freesansbold.ttf", 74)
        self.options_font = pygame.font.Font("freesansbold.ttf", 28)

        # Game State Management
        self.game_state = 'playing'
        self.winning_score = 5
        self.winner_text = ""
        
        # Score
        self.player_score = 0
        self.opponent_score = 0
        
        self.clock = pygame.time.Clock()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if self.game_state == 'playing':
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP: self.player.speed -= 7
                    if event.key == pygame.K_DOWN: self.player.speed += 7
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_UP: self.player.speed += 7
                    if event.key == pygame.K_DOWN: self.player.speed -= 7
            
            elif self.game_state == 'game_over':
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3: self.reset_game(3)
                    if event.key == pygame.K_5: self.reset_game(5)
                    if event.key == pygame.K_7: self.reset_game(7)
                    if event.key == pygame.K_ESCAPE: return False

        return True

    def update_game_state(self):
        """Updates positions and plays wall bounce sound."""
        # --- UPDATED: Check for wall bounce event ---
        bounce_event = self.ball.move()
        if bounce_event == 'wall_bounce':
            self.bounce_sound.play()
            
        self.player.move()
        self.opponent.move_ai(self.ball.rect)
        self.check_collisions()

    def check_collisions(self):
        """Handles paddle collisions, scoring, and plays relevant sounds."""
        if self.ball.rect.colliderect(self.player.rect):
            self.ball.speed_x *= -1
            self.ball.rect.right = self.player.rect.left
            self.hit_sound.play() # --- NEW: Play paddle hit sound ---
        
        if self.ball.rect.colliderect(self.opponent.rect):
            self.ball.speed_x *= -1
            self.ball.rect.left = self.opponent.rect.right
            self.hit_sound.play() # --- NEW: Play paddle hit sound ---

        if self.ball.rect.left <= 0:
            self.player_score += 1
            self.score_sound.play() # --- NEW: Play score sound ---
            self.ball.reset()
        if self.ball.rect.right >= self.screen_width:
            self.opponent_score += 1
            self.score_sound.play() # --- NEW: Play score sound ---
            self.ball.reset()
            
        if self.player_score >= self.winning_score:
            self.winner_text = "Player Wins!"
            self.game_state = 'game_over'
        
        if self.opponent_score >= self.winning_score:
            self.winner_text = "AI Wins!"
            self.game_state = 'game_over'

    def reset_game(self, winning_score):
        self.winning_score = winning_score
        self.player_score = 0
        self.opponent_score = 0
        self.ball.reset()
        self.game_state = 'playing'

    def draw_elements(self):
        self.screen.fill(self.bg_color)
        
        self.ball.draw(self.screen)
        self.player.draw(self.screen)
        self.opponent.draw(self.screen)
        pygame.draw.aaline(self.screen, self.light_grey, (self.screen_width / 2, 0), (self.screen_width / 2, self.screen_height))
        
        player_text = self.game_font.render(f"{self.player_score}", False, self.light_grey)
        self.screen.blit(player_text, (660, 470))
        opponent_text = self.game_font.render(f"{self.opponent_score}", False, self.light_grey)
        self.screen.blit(opponent_text, (600, 470))
        
        if self.game_state == 'game_over':
            end_text_surface = self.game_over_font.render(self.winner_text, True, self.light_grey)
            end_text_rect = end_text_surface.get_rect(center=(self.screen_width / 2, self.screen_height / 2 - 80))
            self.screen.blit(end_text_surface, end_text_rect)

            options = ["Best of 3 (Press 3)", "Best of 5 (Press 5)", "Best of 7 (Press 7)", "Exit (Press ESC)"]
            y_offset = 0
            for option in options:
                option_surface = self.options_font.render(option, True, self.light_grey)
                option_rect = option_surface.get_rect(center=(self.screen_width / 2, self.screen_height / 2 + 50 + y_offset))
                self.screen.blit(option_surface, option_rect)
                y_offset += 40

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            
            if self.game_state == 'playing':
                self.update_game_state()
            
            self.draw_elements()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()