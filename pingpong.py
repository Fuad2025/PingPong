import random
import sys

import pygame

pygame.init()

#setup
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong")
clock = pygame.time.Clock()
FIELD = screen.get_rect()

PADDLE_W, PADDLE_H = 12, 90
BALL_SIZE = 14
PADDLE_SPEED = 7
BALL_SPEED = 5

left = pygame.Rect(20, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
right = pygame.Rect(WIDTH - 20 - PADDLE_W, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_SIZE, BALL_SIZE)


def serve():
    """Put the ball in the center and send it in a random diagonal direction."""
    ball.center = (WIDTH // 2, HEIGHT // 2)
    return [BALL_SPEED * random.choice([-1, 1]), BALL_SPEED * random.choice([-1, 1])]


vel = serve()

# game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Paddle controls: W/S for left, Up/Down for right
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left.y -= PADDLE_SPEED
    if keys[pygame.K_s]:
        left.y += PADDLE_SPEED
    if keys[pygame.K_UP]:
        right.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN]:
        right.y += PADDLE_SPEED
    left.clamp_ip(FIELD)
    right.clamp_ip(FIELD)

    # Ball movement
    ball.x += vel[0]
    ball.y += vel[1]

    # Bounce off top and bottom walls
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        vel[1] = -vel[1]
        ball.clamp_ip(FIELD)

    # Bounce off the paddles (reverse)
    if ball.colliderect(left):
        vel[0] = abs(vel[0])
        ball.left = left.right
    if ball.colliderect(right):
        vel[0] = -abs(vel[0])
        ball.right = right.left

    # Ball left the screen: reset to center
    if ball.left <= 0 or ball.right >= WIDTH:
        vel = serve()

    # Drawing
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 255, 255), left)
    pygame.draw.rect(screen, (255, 255, 255), right)
    pygame.draw.rect(screen, (255, 255, 255), ball)
    pygame.display.flip()
    clock.tick(60)
