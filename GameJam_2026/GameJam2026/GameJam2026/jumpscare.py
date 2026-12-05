"""Ending sequence: brother's door vanishes and a replaceable PNG fills the screen."""
import os
import pygame
import types
from settings import SCREEN_WIDTH, SCREEN_HEIGHT


def apply_jumpscare(side):
    asset_root = os.path.join(os.path.dirname(__file__), "assets")
    image_path = os.path.join(asset_root, "images", "characters", "jumpscare.png")
    sound_path = os.path.join(asset_root, "sounds", "jumpscare.mp3")
    try:
        image = pygame.image.load(image_path).convert_alpha()
        side.jumpscare_image = pygame.transform.smoothscale(image, (SCREEN_WIDTH, SCREEN_HEIGHT))
    except (pygame.error, FileNotFoundError):
        side.jumpscare_image = None

    try:
        side.jumpscare_sound = pygame.mixer.Sound(sound_path)
    except (pygame.error, OSError):
        side.jumpscare_sound = None
    side.jumpscare_sound_played = False

    original_draw = side.draw

    def draw_with_ending(self, screen):
        original_draw(screen)
        if not self.quest_state.get("ending_jumpscare_active", False):
            return
        if not self.jumpscare_sound_played:
            self.jumpscare_sound_played = True
            if self.jumpscare_sound is not None:
                self.jumpscare_sound.play()
        if self.jumpscare_image is not None:
            screen.blit(self.jumpscare_image, (0, 0))
        else:
            # Visible placeholder until jumpscare.png is supplied.
            screen.fill((5, 0, 8))
            pygame.draw.circle(screen, (225, 220, 210), (SCREEN_WIDTH//2, SCREEN_HEIGHT//2-35), 155)
            pygame.draw.ellipse(screen, (12, 8, 12), (SCREEN_WIDTH//2-115, SCREEN_HEIGHT//2-95, 75, 115))
            pygame.draw.ellipse(screen, (12, 8, 12), (SCREEN_WIDTH//2+40, SCREEN_HEIGHT//2-95, 75, 115))
            pygame.draw.arc(screen, (90, 0, 0), (SCREEN_WIDTH//2-90, SCREEN_HEIGHT//2-5, 180, 125), 3.3, 6.1, 16)
        font = pygame.font.Font(None, 42)
        label = font.render("Thanks for playing.", True, (235, 235, 235))
        screen.blit(label, label.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT-48)))

    side.draw = types.MethodType(draw_with_ending, side)
