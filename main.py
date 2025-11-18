import pygame
import random


class Button:
    def __init__(self, text, x, y, width, height, color, text_color, action=None):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text_color = text_color
        self.action = action
        self.font = pygame.font.Font(None, 36)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if self.action:
                    self.action()

def main_menu_scene(screen):
    # Button dimensions and colors
    button_width = 200
    button_height = 50
    button_color = (100, 100, 100)  # Grey
    text_color = (255, 255, 255)    # White
    button_spacing = 20

    # Define button actions (placeholder functions for now)
    def play_game_action():
        nonlocal next_state
        next_state = "new_game_menu"

    def load_game_action():
        print("Load Game button clicked!")

    def settings_action():
        nonlocal next_state
        next_state = "settings"

    def quit_game_action():
        nonlocal next_state
        next_state = "quit"

    # Function to reposition buttons based on screen size
    def reposition_buttons(current_screen_width, current_screen_height, btns):
        total_button_height = (button_height * 4) + (button_spacing * 3)
        start_y = (current_screen_height - total_button_height) // 2

        btns[0].rect.center = (current_screen_width // 2, start_y + button_height // 2)
        btns[1].rect.center = (current_screen_width // 2, start_y + button_height // 2 + button_height + button_spacing)
        btns[2].rect.center = (current_screen_width // 2, start_y + button_height // 2 + (button_height + button_spacing) * 2)
        btns[3].rect.center = (current_screen_width // 2, start_y + button_height // 2 + (button_height + button_spacing) * 3)

    # Create buttons (initial positioning)
    play_game_button = Button(
        "Play Game", 0, 0, button_width, button_height, button_color, text_color, play_game_action
    )
    load_button = Button(
        "Load", 0, 0, button_width, button_height, button_color, text_color, load_game_action
    )
    settings_button = Button(
        "Settings", 0, 0, button_width, button_height, button_color, text_color, settings_action
    )
    quit_button = Button(
        "Quit", 0, 0, button_width, button_height, button_color, text_color, quit_game_action
    )

    buttons = [play_game_button, load_button, settings_button, quit_button]

    # Initial positioning of buttons
    reposition_buttons(screen.get_width(), screen.get_height(), buttons)

    next_state = "main_menu"
    while next_state == "main_menu":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                next_state = "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and (event.mod & pygame.KMOD_ALT):
                    pygame.display.toggle_fullscreen()
            if event.type == pygame.VIDEORESIZE:
                screen_width, screen_height = event.size
                screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
                reposition_buttons(screen_width, screen_height, buttons)

            for button in buttons:
                button.handle_event(event)

        screen.fill((255, 255, 255)) # White background

        for button in buttons:
            button.draw(screen)

        pygame.display.flip()

    return next_state


def settings_scene(screen):
    button_width = 200
    button_height = 50
    button_color = (100, 100, 100)  # Grey
    text_color = (255, 255, 255)    # White
    button_spacing = 20

    def back_to_main_menu():
        nonlocal next_state
        next_state = "main_menu"

    back_button = Button(
        "Back",
        (screen.get_width() - button_width) // 2,
        screen.get_height() - button_height - 20, # Position at bottom
        button_width,
        button_height,
        button_color,
        text_color,
        back_to_main_menu
    )

    buttons = [back_button]

    def reposition_settings_buttons(current_screen_width, current_screen_height, btns):
        btns[0].rect.center = (current_screen_width // 2, current_screen_height - button_height // 2 - 20)

    reposition_settings_buttons(screen.get_width(), screen.get_height(), buttons)

    next_state = "settings"
    while next_state == "settings":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                next_state = "quit"
                break # Exit loop immediately
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    next_state = "main_menu"
                    break # Exit loop immediately
            if event.type == pygame.VIDEORESIZE:
                screen_width, screen_height = event.size
                screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
                reposition_settings_buttons(screen_width, screen_height, buttons)
            for button in buttons:
                button.handle_event(event)
                if next_state != "settings": # If button changed state, exit loop
                    break
        if next_state != "settings":
            break # Exit main loop if state changed

        screen.fill((100, 100, 200))  # Blue background for settings

        for button in buttons:
            button.draw(screen)

        pygame.display.flip()

    return next_state


def new_game_menu_scene(screen):
    button_width = 200
    button_height = 50
    button_color = (100, 100, 100)  # Grey
    text_color = (255, 255, 255)    # White
    button_spacing = 20

    def single_player_action():
        nonlocal next_state
        next_state = "single_player_game"

    def multiplayer_action():
        print("Multiplayer clicked!")

    def back_to_main_menu():
        nonlocal next_state
        next_state = "main_menu"

    # Function to reposition buttons for new game menu
    def reposition_new_game_buttons(current_screen_width, current_screen_height, btns):
        total_button_height = (button_height * 3) + (button_spacing * 2)
        start_y = (current_screen_height - total_button_height) // 2

        btns[0].rect.center = (current_screen_width // 2, start_y + button_height // 2)
        btns[1].rect.center = (current_screen_width // 2, start_y + button_height // 2 + button_height + button_spacing)
        btns[2].rect.center = (current_screen_width // 2, start_y + button_height // 2 + (button_height + button_spacing) * 2)

    single_player_button = Button(
        "Single Player", 0, 0, button_width, button_height, button_color, text_color, single_player_action
    )
    multiplayer_button = Button(
        "Multiplayer", 0, 0, button_width, button_height, button_color, text_color, multiplayer_action
    )
    back_button = Button(
        "Back", 0, 0, button_width, button_height, button_color, text_color, back_to_main_menu
    )

    buttons = [single_player_button, multiplayer_button, back_button]

    reposition_new_game_buttons(screen.get_width(), screen.get_height(), buttons)

    next_state = "new_game_menu"
    while next_state == "new_game_menu":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                next_state = "quit"
                break # Exit loop immediately
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    next_state = "main_menu"
                    break # Exit loop immediately
            if event.type == pygame.VIDEORESIZE:
                screen_width, screen_height = event.size
                screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
                reposition_new_game_buttons(screen_width, screen_height, buttons)
            for button in buttons:
                button.handle_event(event)
                if next_state != "new_game_menu": # If button changed state, exit loop
                    break
        if next_state != "new_game_menu":
            break # Exit main loop if state changed

        screen.fill((0, 0, 100))  # Dark Blue background for new game menu

        for button in buttons:
            button.draw(screen)

        pygame.display.flip()

    return next_state


def single_player_game_scene(screen):
    # Starry background variables
    num_stars = 100
    stars = []
    for _ in range(num_stars):
        stars.append(Star(screen.get_width(), screen.get_height()))

    # Game variables
    player_size = 50
    player_x = (screen.get_width() - player_size) // 2
    player_y = (screen.get_height() - player_size) // 2
    player_speed = 3 # Reduced player speed

    # Game elements
    triangles = []
    bullets = []
    score = 0
    player_health = 3 # Initialize player health
    max_triangles = 3
    triangle_spawn_timer = 0
    triangle_spawn_delay = 90 # frames

    next_state = "single_player_game"
    game_over = False

    while next_state == "single_player_game":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                next_state = "quit"
            if event.type == pygame.VIDEORESIZE:
                screen_width, screen_height = event.size
                screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
                # Re-center player on resize
                player_x = (screen_width - player_size) // 2
                player_y = (screen_height - player_size) // 2
                # Re-initialize stars for new screen size
                stars = []
                for _ in range(num_stars):
                    stars.append(Star(screen_width, screen_height))
                # Clear existing triangles and bullets on resize
                triangles = []
                bullets = []
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    next_state = "main_menu"
                if event.key == pygame.K_SPACE:
                    bullets.append(Bullet(player_x + player_size // 2, player_y))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player_y -= player_speed
        if keys[pygame.K_s]:
            player_y += player_speed
        if keys[pygame.K_a]:
            player_x -= player_speed
        if keys[pygame.K_d]:
            player_x += player_speed

        # Keep player on screen
        player_x = max(0, min(player_x, screen.get_width() - player_size))
        player_y = max(0, min(player_y, screen.get_height() - player_size))

        if not game_over:
            # Triangle spawning logic
            triangle_spawn_timer += 1
            if len(triangles) < max_triangles and triangle_spawn_timer >= triangle_spawn_delay:
                triangles.append(Triangle(screen.get_width(), screen.get_height()))
                triangle_spawn_timer = 0

            # Update triangles
            for triangle in triangles:
                triangle.update(screen.get_height())

            # Remove off-screen triangles
            triangles = [triangle for triangle in triangles if triangle.y < screen.get_height() + triangle.size]

            # Collision detection (player and triangles)
            for triangle in list(triangles):
                player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
                if player_rect.colliderect(triangle.rect):
                    player_health -= 1
                    triangles.remove(triangle) # Remove triangle after hit
                    if player_health <= 0:
                        game_over = True

            # Update bullets
            for bullet in bullets:
                bullet.update()
            # Remove off-screen bullets
            bullets = [bullet for bullet in bullets if bullet.y > 0]

            # Collision detection (bullets and triangles)
            for bullet in list(bullets): # Iterate over a copy to allow modification
                for triangle in list(triangles): # Iterate over a copy
                    if bullet.rect.colliderect(triangle.rect):
                        bullets.remove(bullet)
                        triangles.remove(triangle)
                        score += 1 # Award 1 point for hit
                        break # Break inner loop, as bullet is destroyed

        screen.fill((50, 50, 150))  # Game background

        # Update and draw stars
        for star in stars:
            star.update(screen.get_height())
            star.draw(screen)

        # Draw triangles
        for triangle in triangles:
            triangle.draw(screen)

        # Draw bullets
        for bullet in bullets:
            bullet.draw(screen)

        # Draw player
        pygame.draw.rect(screen, (255, 0, 0), (player_x, player_y, player_size, player_size))

        # Display score
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (screen.get_width() - score_text.get_width() - 10, 10))

        # Display health
        for i in range(player_health):
            pygame.draw.circle(screen, (255, 0, 0), (30 + i * 40, 30), 15)

        if game_over:
            # Game Over text
            game_over_font = pygame.font.Font(None, 72)
            game_over_text = game_over_font.render("Game Over!", True, (255, 255, 255))
            game_over_rect = game_over_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 50))
            screen.blit(game_over_text, game_over_rect)

            # Restart button
            def restart_action():
                nonlocal game_over, score, player_health, triangles, bullets
                game_over = False
                score = 0
                player_health = 3
                triangles = []
                bullets = []

            restart_button = Button("Restart", 0, 0, 200, 50, (100, 100, 100), (255, 255, 255), restart_action)
            restart_button.rect.center = (screen.get_width() // 2, screen.get_height() // 2 + 20)
            restart_button.draw(screen)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_button.rect.collidepoint(event.pos):
                    restart_action()

            # Main Menu button
            def main_menu_action():
                nonlocal next_state
                next_state = "main_menu"

            main_menu_button = Button("Main Menu", 0, 0, 200, 50, (100, 100, 100), (255, 255, 255), main_menu_action)
            main_menu_button.rect.center = (screen.get_width() // 2, screen.get_height() // 2 + 90)
            main_menu_button.draw(screen)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if main_menu_button.rect.collidepoint(event.pos):
                    main_menu_action()

        pygame.display.flip()

    return next_state


class Star:
    def __init__(self, screen_width, screen_height):
        self.x = random.randint(0, screen_width)
        self.y = random.randint(0, screen_height)
        self.size = random.randint(1, 3)
        self.speed = random.randint(1, 3)
        self.color = (255, 255, 255)  # White

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

    def update(self, screen_height):
        self.y += self.speed
        if self.y > screen_height:
            self.y = 0  # Reset to top
            self.x = random.randint(0, pygame.display.get_surface().get_width()) # New random x position
            self.speed = random.randint(1, 3) # New random speed


class Triangle:
    def __init__(self, screen_width, screen_height):
        self.size = random.randint(20, 40)
        self.x = random.randint(self.size // 2, screen_width - self.size // 2)
        self.y = -self.size  # Start above the screen
        self.speed = random.randint(1, 2) # Reduced speed
        self.color = (0, 255, 0) # Green
        self.points = [
            (self.x, self.y - self.size // 2),  # Top point
            (self.x - self.size // 2, self.y + self.size // 2), # Bottom-left
            (self.x + self.size // 2, self.y + self.size // 2)  # Bottom-right
        ]
        self.rect = pygame.Rect(self.x - self.size // 2, self.y - self.size // 2, self.size, self.size)

    def draw(self, screen):
        pygame.draw.polygon(screen, self.color, self.points)

    def update(self, screen_height):
        self.y += self.speed
        self.points = [
            (self.x, self.y - self.size // 2),
            (self.x - self.size // 2, self.y + self.size // 2),
            (self.x + self.size // 2, self.y + self.size // 2)
        ]
        self.rect = pygame.Rect(self.x - self.size // 2, self.y - self.size // 2, self.size, self.size)


class Bullet:
    def __init__(self, x, y):
        self.size = 10
        self.x = x
        self.y = y
        self.speed = 10
        self.color = (255, 255, 0) # Yellow
        self.rect = pygame.Rect(self.x - self.size // 2, self.y - self.size // 2, self.size, self.size)

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.size // 2)

    def update(self):
        self.y -= self.speed
        self.rect.center = (self.x, self.y)


def run_game():
    pygame.init()
    # Initial screen setup (windowed by default)
    screen_width = 800
    screen_height = 600
    screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
    pygame.display.set_caption("Cursor Space Shooter")

    global game_state
    game_state = "main_menu"

    while game_state != "quit":
        if game_state == "main_menu":
            game_state = main_menu_scene(screen)
        elif game_state == "settings":
            game_state = settings_scene(screen) # settings_scene needs to return next_state too
        elif game_state == "new_game_menu":
            game_state = new_game_menu_scene(screen)
        elif game_state == "single_player_game":
            game_state = single_player_game_scene(screen)

    pygame.quit()

if __name__ == "__main__":
    run_game()
