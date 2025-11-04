import pygame
import random
from collections import deque   #  Data structure: double-ended queue (efficient for snake body)

# Initialize pygame library
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Snake Game ")

# Define colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

# Font setup for text
font = pygame.font.SysFont("arial", 28, bold=True)

# Clock to control game speed (frames per second)
clock = pygame.time.Clock()


# -------------------------------------------------------------
# 🐍 Snake class — uses DEQUE as the core data structure
# -------------------------------------------------------------
class Snake:
    def __init__(self):
        # ✅ deque is used to store coordinates of each segment of snake body
        # Front of deque = Head of snake | End of deque = Tail of snake
        self.body = deque([[100, 60], [80, 60], [60, 60]])
        self.direction = "RIGHT"  # Current direction of snake

    def move(self):
        """Moves the snake in the current direction."""
        head = self.body[0].copy()  # Copy head coordinates (list)
        
        # ✅ list used here for mutability (can change x, y easily)
        if self.direction == "UP":
            head[1] -= CELL_SIZE
        elif self.direction == "DOWN":
            head[1] += CELL_SIZE
        elif self.direction == "LEFT":
            head[0] -= CELL_SIZE
        elif self.direction == "RIGHT":
            head[0] += CELL_SIZE
        
        # Add new head to the left of deque and remove tail → efficient O(1)
        self.body.appendleft(head)
        self.body.pop()

    def grow(self):
        """Extends snake length when it eats food."""
        tail = self.body[-1].copy()
        self.body.append(tail)  # Simply duplicate tail position

    def change_direction(self, new_dir):
        """Change direction avoiding opposite turns."""
        opposites = {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}
        if new_dir != opposites[self.direction]:
            self.direction = new_dir

    def collided(self):
        """Checks for collisions with wall or self."""
        head = self.body[0]
        # ✅ Tuple (x, y) could also be used, but list allows mutation
        # Wall collision
        if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
            return True
        # Self collision
        if list(head) in list(self.body)[1:]:
            return True
        return False


# -------------------------------------------------------------
# 🍎 Food generation using tuple/list coordinates
# -------------------------------------------------------------
def random_food():
    """Generates random food position aligned with grid."""
    return [random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE)]
    # ✅ list used for easy comparison with snake body positions


# -------------------------------------------------------------
# 🟩 Start Screen function
# -------------------------------------------------------------
def start_screen():
    screen.fill(BLACK)
    title = font.render("🐍 SNAKE GAME", True, GREEN)
    msg = font.render("Press SPACE to Start", True, WHITE)
    screen.blit(title, (WIDTH // 2 - 100, HEIGHT // 2 - 50))
    screen.blit(msg, (WIDTH // 2 - 130, HEIGHT // 2))
    pygame.display.flip()


# -------------------------------------------------------------
# 🔴 Game Over Screen function
# -------------------------------------------------------------
def game_over_screen(score):
    screen.fill(BLACK)
    msg1 = font.render(f"Game Over! Score: {score}", True, RED)
    msg2 = font.render("Press R to Restart or Q to Quit", True, WHITE)
    screen.blit(msg1, (WIDTH // 2 - 130, HEIGHT // 2 - 40))
    screen.blit(msg2, (WIDTH // 2 - 180, HEIGHT // 2))
    pygame.display.flip()


# -------------------------------------------------------------
# 🎮 Main Game Loop
# -------------------------------------------------------------
def game_loop():
    snake = Snake()
    food = random_food()
    score = 0

    #  dictionary can be used to store player score if extended
    

    running = True
    while running:
        clock.tick(10 + score // 5)  # Increase speed as score increases
        
        # Event handling (keyboard input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.change_direction("UP")
                elif event.key == pygame.K_DOWN:
                    snake.change_direction("DOWN")
                elif event.key == pygame.K_LEFT:
                    snake.change_direction("LEFT")
                elif event.key == pygame.K_RIGHT:
                    snake.change_direction("RIGHT")

        snake.move()

        # ✅ Check if snake eats the food (list comparison)
        if snake.body[0] == food:
            score += 1
            snake.grow()
            food = random_food()  # Generate new food

        # Check collision (game over)
        if snake.collided():
            return score

        # Drawing section
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, (*food, CELL_SIZE, CELL_SIZE))  # Draw food
        
        # Draw snake body using data from deque
        for part in snake.body:
            pygame.draw.rect(screen, GREEN, (*part, CELL_SIZE, CELL_SIZE))
        
        # Draw score
        score_text = font.render(f"Score: {score}", True, BLUE)
        screen.blit(score_text, (10, 10))
        pygame.display.flip()


# -------------------------------------------------------------
# 🔁 Main control for start → play → end → restart
# -------------------------------------------------------------
def main():
    in_start_menu = True
    while True:
        if in_start_menu:
            start_screen()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    in_start_menu = False
        else:
            score = game_loop()
            game_over_screen(score)
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:
                            waiting = False
                            in_start_menu = True
                        elif event.key == pygame.K_q:
                            pygame.quit()
                            return


# Run the game
if __name__ == "__main__":
    main()
