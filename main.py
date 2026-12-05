import pygame
import math
import random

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

spine_points = [(circle_x - i * 8, circle_y) for i in range(70)]


state = "follow"
last_mouse_pos = pygame.mouse.get_pos()
last_mouse_activity = pygame.time.get_ticks()
wander_x = circle_x
wander_y = circle_y
wander_target_set = False
rest_start_time = 0
rest_duration = 4000
last_wander_time = pygame.time.get_ticks()

leg_positions = [0.2, 0.4, 0.65, 0.85]

gait_phase = 0


is_running = True

while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False

    screen.fill((0, 0, 0))
    target_x, target_y = pygame.mouse.get_pos()

    #activity detection
    current_mouse_pos = (target_x, target_y)

    if current_mouse_pos != last_mouse_pos:
        last_mouse_activity = pygame.time.get_ticks()
        state = "follow"

    elif (
        pygame.time.get_ticks() - last_mouse_activity > 3000 and state == "follow"
    ):
        state = "wander"

    last_mouse_pos = current_mouse_pos

    if state == "wander":
        current_time = pygame.time.get_ticks()
        if not wander_target_set:
            wander_x = random.randint(0, 1280)
            wander_y = random.randint(0, 720)
            wander_target_set = True
            

        if state == "rest":
            current_time = pygame.time.get_ticks()

            if current_time - rest_start_time >= rest_duration:
                state = "wander"
                wander_target_set = False
    print(
    f"State: {state} | "
    f"Mouse: {current_mouse_pos} | "
    f"Last activity: {last_mouse_activity}"
)

    if state == "follow":
        target_x, target_y = pygame.mouse.get_pos()
    elif state == "wander":
        target_x = wander_x
        target_y = wander_y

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

        gait_phase += move_distance * 0.12

    elif state == "wander":
        state = "rest"
        wander_target_set = False
        rest_start_time = pygame.time.get_ticks()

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
        t = i / (len(spine_points) - 1)
        rib_length = 8 + 30 * math.sin(t * math.pi)

        for side in [-1, 1]:
            end_x = x2 + math.cos(rib_angle) * rib_length * side
            end_y = y2 + math.sin(rib_angle) * rib_length * side

            curve_angle = rib_angle + side * math.log(1 + t) * 0.5
            curve_length = rib_length * 0.5

            mid_x = x2 + math.cos(curve_angle) * curve_length * side
            mid_y = y2 + math.sin(curve_angle) * curve_length * side

            outer_angle = rib_angle + side * 0.35

            end_x = x2 + math.cos(outer_angle) * curve_length * side
            end_y = y2 + math.sin(outer_angle) * curve_length * side

            pygame.draw.line(
                screen, (230, 230, 230),
                (x2, y2), (mid_x, mid_y), 2
            )

            pygame.draw.line(
                screen, (230, 230, 230),
                (mid_x, mid_y), (end_x, end_y), 2
            )


    # Draw backbone
    pygame.draw.lines(screen, (230, 230, 230), False, spine_points, 3)

    for leg_id, position in enumerate(leg_positions):

        index = int(position * (len(spine_points) - 1))

        x, y = spine_points[index]

        prev_x, prev_y = spine_points[index - 1]
        next_x, next_y = spine_points[index + 1]
        body_angle = math.atan2(
            next_y - prev_y,
            next_x - prev_x
        )

        for side in [-1, 1]:
            phase = gait_phase + leg_id * math.pi + (side * math.pi)
            leg_swing = math.sin(phase) * 0.45

            leg_angle = body_angle + side * math.pi / 2 + leg_swing
            
            if leg_id in [0, 3]:
                upper_length = 30
                lower_length = 40
            else:
                upper_length = 50
                lower_length = 55


            knee_x = x + math.cos(leg_angle) * upper_length
            knee_y = y + math.sin(leg_angle) * upper_length

            foot_angle = leg_angle + side * 0.7

            foot_x = knee_x + math.cos(foot_angle) * lower_length
            foot_y = knee_y + math.sin(foot_angle) * lower_length


            pygame.draw.line(
                screen, (230, 230, 230),
                (x, y), (knee_x, knee_y), 2
            )

            pygame.draw.line(
                screen, (230, 230, 230),
                (knee_x, knee_y), (foot_x, foot_y), 2
            )


    
    clock.tick(60)
    pygame.display.flip()

pygame.quit()