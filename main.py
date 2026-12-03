import pygame
import math

# Open a window
pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Mr.Spinny")

# Sprite
circle_x = 640
circle_y = 360

radius = 50
stop_distance = radius

speed = 5
min_speed = 1

direction_x = 1.0
direction_y = 0

turn_speed = 0.08
deceleration_distance = 150

spine_points = [(circle_x - i * 8, circle_y) for i in range(30)]

is_running = True

while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False

    screen.fill((0, 0, 0))
    target_x, target_y = pygame.mouse.get_pos()

    # Calculate distance and direction to target
    dx = target_x - circle_x
    dy = target_y - circle_y
    distance = math.hypot(dx, dy)

    if distance > 0:
        desired_x = dx / distance
        desired_y = dy / distance

        direction_x += (desired_x - direction_x) * turn_speed
        direction_y += (desired_y - direction_y) * turn_speed

        direction_length = math.hypot(direction_x, direction_y)
        direction_x /= direction_length
        direction_y /= direction_length

    # Movement
    if distance > stop_distance:
        if distance - stop_distance > deceleration_distance:
            current_speed = speed
        else:
            current_speed = max(
                min_speed,
                speed * (distance - stop_distance) / deceleration_distance
            )

        move_distance = min(current_speed, distance - stop_distance)

        circle_x += direction_x * move_distance
        circle_y += direction_y * move_distance

    # Update spine history only after moving 8 pixels
    if math.hypot(
        circle_x - spine_points[0][0],
        circle_y - spine_points[0][1]
    ) >= 8:
        spine_points.insert(0, (circle_x, circle_y))
        spine_points.pop()

    # Draw ribs
    for i in range(1, len(spine_points) - 1):
        x1, y1 = spine_points[i - 1]
        x2, y2 = spine_points[i + 1]

        dx = x2 - x1
        dy = y2 - y1

        angle = math.atan2(dy, dx)
        rib_angle = angle + math.pi / 2
        rib_length = 25

        for side in [-1, 1]:
            end_x = x2 + math.cos(rib_angle) * rib_length * side
            end_y = y2 + math.sin(rib_angle) * rib_length * side

            pygame.draw.line(
                screen,
                (255, 255, 255),
                (x2, y2),
                (end_x, end_y),
                2
            )

    # Draw backbone
    pygame.draw.lines(screen, (255, 255, 255), False, spine_points, 3)

    # Draw head placeholder
    pygame.draw.circle(
        screen, (255, 0, 0),
        (int(circle_x), int(circle_y)), radius
    )

    clock.tick(60)
    pygame.display.flip()

pygame.quit()