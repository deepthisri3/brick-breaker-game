import pygame, sys, random
pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")
clock = pygame.time.Clock()

# Colors & font
WHITE = (255, 255, 255)
BRICK_COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),
                (255,0,255),(0,255,255),(255,165,0),(128,0,128)]
font = pygame.font.SysFont("comicsans", 30)

# Paddle & Ball
PADDLE_W, PADDLE_H, paddle_speed = 100, 15, 8
BALL_RADIUS = 10

# Game state
score, lives = 0, 3
game_over, win, game_start = False, False, False
confettis = []

# Confetti effect for win
class Confetti:
    def __init__(self):
        self.x, self.y = random.randint(0, WIDTH), random.randint(-20, HEIGHT)
        self.size = random.randint(5, 15)
        self.color = random.choice(BRICK_COLORS)
        self.speed = random.randint(3, 7)
    def move(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y, self.x = -20, random.randint(0, WIDTH)
    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

confettis = [Confetti() for _ in range(100)]

# Reset
def reset_game():
    global paddle, ball, bricks, score, lives, game_over, win
    paddle = pygame.Rect(WIDTH//2-PADDLE_W//2, HEIGHT-40, PADDLE_W, PADDLE_H)
    ball = pygame.Rect(WIDTH//2, HEIGHT//2, BALL_RADIUS*2, BALL_RADIUS*2)
    ball_sx, ball_sy = 3*random.choice([-1, 1]), -3
    bricks = []
    for r in range(4):   # fixed rows
        for c in range(8):  # fixed columns
            brick = pygame.Rect(c*(WIDTH//8), r*30, (WIDTH//8)-2, 28)
            bricks.append((brick, random.choice(BRICK_COLORS)))
    score, lives, game_over, win = 0, 3, False, False
    return ball_sx, ball_sy, bricks

ball_sx, ball_sy, bricks = reset_game()

# Game Loop
while True:
    clock.tick(60)
    screen.fill((0,0,0))  # BLACK BACKGROUND

    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN:
            if not game_start and e.key == pygame.K_RETURN: 
                game_start = True
            elif game_start and e.key == pygame.K_SPACE and (game_over or win):
                ball_sx, ball_sy, bricks = reset_game()
                game_start = False

    if not game_start:
        screen.blit(font.render("BRICK BREAKER GAME", True, WHITE), (WIDTH//2-150, HEIGHT//2-50))
        screen.blit(font.render("Press ENTER to Start", True, WHITE), (WIDTH//2-150, HEIGHT//2+10))
    else:
        if not game_over and not win:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and paddle.left > 0: paddle.x -= paddle_speed
            if keys[pygame.K_RIGHT] and paddle.right < WIDTH: paddle.x += paddle_speed

            ball.x += ball_sx; ball.y += ball_sy
            if ball.left <= 0 or ball.right >= WIDTH: ball_sx *= -1
            if ball.top <= 0: ball_sy *= -1
            if ball.bottom >= HEIGHT:
                lives -= 1
                if lives <= 0: game_over = True
                else:
                    ball.x, ball.y = paddle.centerx-BALL_RADIUS, HEIGHT//2
                    ball_sx, ball_sy = 3*random.choice([-1,1]), -3

            if ball.colliderect(paddle):
                ball_sy *= -1
                ball_sx = 5 * ((ball.centerx - paddle.centerx)/(PADDLE_W//2))

            for b,c in bricks[:]:
                if ball.colliderect(b):
                    ball_sy *= -1
                    bricks.remove((b,c))
                    score += 10
                    ball_sx *= 1.05; ball_sy *= 1.05

            # Draw
            pygame.draw.rect(screen, WHITE, paddle)
            pygame.draw.ellipse(screen, (255,100,100), ball)
            for b,c in bricks: pygame.draw.rect(screen, c, b)

            # HUD
            screen.blit(font.render(f"Score: {score}  Lives: {lives}", True, WHITE), (10, HEIGHT-30))
            if not bricks: win = True

        else:
            if game_over:
                screen.blit(font.render(f"Game Over! Score: {score}", True, WHITE), (WIDTH//2-120, HEIGHT//2-20))
                screen.blit(font.render("Press SPACE to Restart", True, WHITE), (WIDTH//2-150, HEIGHT//2+20))
            else:
                for c in confettis: c.move(); c.draw()
                screen.blit(font.render(f"You Win! Score: {score}", True, WHITE), (WIDTH//2-120, HEIGHT//2-20))
                screen.blit(font.render("Press SPACE to Restart", True, WHITE), (WIDTH//2-150, HEIGHT//2+20))

    pygame.display.flip()
