import pygame
import random

pygame.init()

WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

snake_block = 10
snake_speed = 15

font = pygame.font.SysFont(None, 35)

clock = pygame.time.Clock()

def show_score(score):
    value = font.render("Score: " + str(score), True, WHITE)
    screen.blit(value, [10, 10])

def game():

    game_over = False
    game_close = False

    x = WIDTH / 2
    y = HEIGHT / 2

    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    food_x = round(random.randrange(0, WIDTH - snake_block) / 10.0) * 10.0
    food_y = round(random.randrange(0, HEIGHT - snake_block) / 10.0) * 10.0

    while not game_over:

        while game_close:
            screen.fill(BLACK)

            msg = font.render(
                "Game Over! Press Q-Quit or C-Play Again",
                True,
                RED
            )

            screen.blit(msg, [40, HEIGHT/2])
            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False

                    if event.key == pygame.K_c:
                        game()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        x += x_change
        y += y_change

        screen.fill(BLACK)

        pygame.draw.rect(
            screen,
            RED,
            [food_x, food_y, snake_block, snake_block]
        )

        snake_head = []
        snake_head.append(x)
        snake_head.append(y)

        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        for segment in snake_list:
            pygame.draw.rect(
                screen,
                GREEN,
                [segment[0], segment[1], snake_block, snake_block]
            )

        show_score(snake_length - 1)

        pygame.display.update()

        if x == food_x and y == food_y:

            food_x = round(
                random.randrange(0, WIDTH - snake_block) / 10.0
            ) * 10.0

            food_y = round(
                random.randrange(0, HEIGHT - snake_block) / 10.0
            ) * 10.0

            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()

game()