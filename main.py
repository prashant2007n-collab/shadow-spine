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

spine_length = 23
spine_points = [(circle_x - i * 8, circle_y) for i in range(spine_length)]
bones = []
bone_spawn_delay = 3000
last_bone_spawn = pygame.time.get_ticks()


state = "follow"
last_mouse_pos = pygame.mouse.get_pos()
last_mouse_activity = pygame.time.get_ticks()
wander_x = circle_x
wander_y = circle_y
wander_target_set = False
rest_start_time = 0
rest_duration = 4000
last_wander_time = pygame.time.get_ticks()
nom_text = ""
nom_timer = 0
marrow_text = ""
marrow_timer = 0
ouch_text = ""
ouch_timer = 0
marrow_flash_until = 0
font = pygame.font.Font(None, 32)
title_font = pygame.font.Font(None, 110)
subtitle_font = pygame.font.Font(None, 42)
button_font = pygame.font.Font(None, 38)
score = 0
health = 690
max_health = 690
winning_score = 6900
damage_flash_until = 0
shrink_until = 0
normal_spine_length = spine_length

game_over = False
game_won = False

screen_state = "title"

poison_berries = []
bone_marrows = []

next_berry_spawn = pygame.time.get_ticks() + 5000
next_marrow_spawn = pygame.time.get_ticks() + 10000


is_running = True

while is_running:
    screen.fill((0, 0, 0))
    if screen_state == "title":

        title = title_font.render(
            "MR. SPINEY",
            True, (230, 230, 230)
        )
        screen.blit(title, title.get_rect(center=(640, 220)))

        subtitle = subtitle_font.render(
            "Your little nightmare awaits...",
            True, (180, 180, 180)
        )
        screen.blit(subtitle, subtitle.get_rect(center=(640, 360)))

        pygame.draw.circle(screen, (230, 220, 215), (640, 440), 45)
        pygame.draw.circle(screen, (15, 15, 15), (625, 430), 8)
        pygame.draw.circle(screen, (15, 15, 15), (655, 430), 8)

        start_text = button_font.render(
            "PRESS ENTER TO CONTINUE",
            True, (255, 255, 255)
        )

        screen.blit(start_text, start_text.get_rect(center=(640, 570)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    screen_state = "instructions"

        pygame.display.flip()
        clock.tick(60)
        continue

    if screen_state == "instructions":

        title = title_font.render(
             "HOW TO PLAY",
             True, (230, 220, 195)  
        )
        screen.blit(title, title.get_rect(center=(640, 130)))

        instructions = [
            "Move your mouse to guide Spiney.",
            "Collect bones to increase your score.",
            "Eat marrow to restore your health.",
            "AVOID THE POISON BERRIES!",
            "",
            "Reach the target score to survive.",
            "But remember... your pet might grow too powerful."        
        ]

        for i, line in enumerate(instructions):
            color = (255, 70, 70) if "AVOID" in line else (230, 230, 230)

            text = font.render(line, True, color)
            screen.blit(text, text.get_rect(center=(640, 260 + i* 48)))

        start_text = button_font.render(
            "PRESS ENTER TO START", 
            True, (255, 255, 255)
        )
        screen.blit(
            start_text,
            start_text.get_rect(center=(640, 650))
        )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
        
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    screen_state = "playing"
        
                    current_time = pygame.time.get_ticks()
                    last_mouse_pos = pygame.mouse.get_pos()
                    last_mouse_activity = current_time
        
        pygame.display.flip()
        clock.tick(60)
        continue


    if game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                score = 0 
                health = max_health

                circle_x = 640
                circle_y = 360

                spine_length = 23
                normal_spine_length = 23

                spine_points = [
                        (circle_x - i * 8, circle_y)
                        for i in range(spine_length)
                ]    

                bones.clear()
                poison_berries.clear()
                bone_marrows.clear()

                state = "follow"
                direction_x = 1.0
                direction_y = 0

                wander_target_set = False

                current_time = pygame.time.get_ticks()

                last_bone_spawn = current_time
                next_berry_spawn = current_time + 5000
                next_marrow_spawn = current_time + 10000

                damage_flash_until = 0
                shrink_until = 0
                marrow_flash_until = 0
                nom_timer = 0
                marrow_timer = 0

                game_over = False
                game_won = False

        if not is_running:
            break


    if game_over:

        if game_won:
                    
                title = pygame.font.Font(None, 75)
                message = title.render("HE GREW AND ATE YOU!!", True, (220, 50, 50))
                screen.blit(message, message.get_rect(center=(640, 250)))

                subtitle = font.render(
                    "Your pet became the predator.....", 
                    True, (255, 255, 255)
                )
                screen.blit(subtitle, subtitle.get_rect(center=(640, 340)))


        else:
                title = pygame.font.Font(None, 100)
                message = title.render("R.I.P. SPINEY", True, (220, 30, 30))
                screen.blit(message, message.get_rect(center=(640, 180)))

                #simple coffin
                pygame.draw.rect(screen, (110, 70, 40), (540, 300, 200, 280))
                pygame.draw.rect(screen, (180, 140, 90), (540, 300, 200, 280), 5)

                #skull
                pygame.draw.circle(screen, (230, 230, 210), (640, 365), 48)
                pygame.draw.rect(screen, (230, 230, 210), (615, 400, 50, 35))
                pygame.draw.circle(screen, (20, 20, 20), (622, 365), 9)
                pygame.draw.circle(screen, (20, 20, 20), (658, 365), 9)



            
        restart_text = font.render(
            "Press R to revive and get a new pet", 
            True, (255, 255, 255)
        )
        screen.blit(restart_text, restart_text.get_rect(center=(640, 650)))

        pygame.display.flip()
        clock.tick(60)
        continue

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False


    current_time = pygame.time.get_ticks()
    #spawn poison berries
    if current_time >= next_berry_spawn:
        berry_x = random.randint(40, 1240)
        berry_y = random.randint(40,680)

        poison_berries.append({
            "pos": (berry_x, berry_y),
            "spawn_time" : current_time
        })

        next_berry_spawn = current_time + random.randint(4000, 7000)

    #Spawn bone marrows every 8-12 seconds
    if current_time >= next_marrow_spawn:
        marrow_x = random.randint(40, 1240)
        marrow_y = random.randint(40, 680)

        bone_marrows.append({
            "pos": (marrow_x, marrow_y),
            "spawn_time": current_time
        })

        next_marrow_spawn = current_time + random.randint(8000, 12000)

    #disapperance of marrows and berries
    poison_berries = [
        berry for berry in poison_berries
        if current_time - berry["spawn_time"] < 20000
    ]

    bone_marrows = [
        marrow for marrow in bone_marrows
        if current_time - marrow["spawn_time"] < 10000
    ]

    ##bone spawn logic
    current_time = pygame.time.get_ticks()

    if current_time - last_bone_spawn >= bone_spawn_delay:
        bone_x = random.randint(30, 1250)
        bone_y = random.randint(30, 690)

        bones.append((bone_x, bone_y))
        last_bone_spawn = current_time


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

        move_angle = math.atan2(desired_y, desired_x)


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


    elif state == "wander":
        state = "rest"
        wander_target_set = False
        rest_start_time = pygame.time.get_ticks()

    #detect berry
    for berry in poison_berries[:]:
        berry_x, berry_y = berry["pos"]

        distance = math.hypot(
            circle_x - berry_x,
            circle_y - berry_y
        )

        if distance < radius + 12:
            health = max (0, health - 69)
            score = max(0, score - 20)
            poison_berries.remove(berry)

            damage_flash_until = pygame.time.get_ticks() + 1000
            shrink_until = pygame.time.get_ticks() + 1000
            
            spine_length = max(10, spine_length - 10)
            normal_spine_length = max(10, normal_spine_length - 10)
            spine_points = spine_points[:spine_length]

            ouch_text = "OUCH!!"
            ouch_timer = pygame.time.get_ticks() + 1000
            damage_flash_until = pygame.time.get_ticks() + 1000



    if pygame.time.get_ticks() >= shrink_until:
        if (pygame.time.get_ticks() // 150) % 2 == 0:
            spine_color = (255, 40, 40)
        else:
            spine_color = (230, 230, 230)

###spiney is eating

    #Bone marrow detection
    for marrow in bone_marrows[:]:
        marrow_x, marrow_y = marrow["pos"]

        distance = math.hypot(
            circle_x - marrow_x,
            circle_y - marrow_y
        )

        if distance < radius + 12:
            health = min(max_health, health + 30)
            bone_marrows.remove(marrow)

            marrow_text = "YUM! YUM!"
            marrow_timer = pygame.time.get_ticks() + 800
            marrow_flash_until = pygame.time.get_ticks() + 500
            spine_length += 3
            normal_spine_length += 3


    for bone in bones[:]:
        bone_x, bone_y = bone
        distance_to_bone = math.hypot(
            circle_x - bone_x,
            circle_y - bone_y,
        )



        if distance_to_bone < radius:
            bones.remove(bone)
            score  += 10
            nom_text="NOM! NOM!"
            nom_timer = pygame.time.get_ticks() + 800
            spine_length += 5
            normal_spine_length += 5


        if pygame.time.get_ticks() < ouch_timer:
            text_surface = font.render(
                ouch_text, True, (255, 50, 50)
            )
            text_rect = text_surface.get_rect(
                center = (int(circle_x), int(circle_y - radius - 55))
            )

            screen.blit(text_surface, text_rect)        



###game win or lose
    if health == 0:
        game_won = False
        game_over = True
    elif score >= winning_score:
        game_over = True
        game_won = True

    # Update spine history only after moving 8 pixels
    if math.hypot(
        circle_x - spine_points[0][0],
        circle_y - spine_points[0][1]
    ) >= 8:
        spine_points.insert(0, (circle_x, circle_y))

        if len(spine_points) > spine_length:
            spine_points.pop()


    for bone_x, bone_y in bones:
        pygame.draw.line(
            screen, (240, 240, 240),
            (bone_x - 10, bone_y),
            (bone_x + 10, bone_y),5
        )
        pygame.draw.circle(screen, (240, 240, 240), (bone_x - 10, bone_y), 5)
        pygame.draw.circle(screen, (240, 240, 240), (bone_x + 10, bone_y), 5)


    # Draw backbone

    if pygame.time.get_ticks() < damage_flash_until:
        spine_color = (255, 40, 40)
    elif pygame.time.get_ticks() < marrow_flash_until:
        spine_color = (255, 210, 80)
    else:
        spine_color = (230, 230, 230)

    pygame.draw.lines(screen, spine_color, False, spine_points, 3)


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
                screen, spine_color,
                (x2, y2), (mid_x, mid_y), 2
            )

            pygame.draw.line(
                screen, spine_color,
                (mid_x, mid_y), (end_x, end_y), 2
            )




    head_x = int(circle_x)
    head_y = int(circle_y)

    #skull
    pygame.draw.ellipse(
        screen, (255, 220, 195), 
        (head_x- 28, head_y - 27, 56, 52)
    )
    #lower jaws
    pygame.draw.arc(
        screen, (255, 220, 195), 
        (head_x - 20, head_y - 5, 40, 35), 
        math.pi, 2*math.pi, 5
    )

    #eye sockets
    pygame.draw.ellipse(
        screen, (15, 15, 15), 
        (head_x - 19, head_y - 10, 15, 20)
    )

    #red pupils
    pygame.draw.circle(
        screen, (255, 30, 30), 
        (head_x - 11, head_y - 1), 4
    )
    pygame.draw.circle(
        screen, (255, 30, 30), 
        (head_x + 11, head_y - 1), 4
    )

    #nose cavity
    pygame.draw.polygon(
        screen, (20, 20, 20), 
        [(head_x, head_y + 7),
         (head_x - 5, head_y + 15),
         (head_x + 5, head_y + 15)
        ]
    )
    

    for berry in poison_berries:
        x, y = berry["pos"]
        pygame.draw.circle(screen, (180, 30 , 70), (x, y), 12)

    for marrow in bone_marrows:
        x, y = marrow["pos"]
        pygame.draw.circle(screen, (240, 220, 170), (x, y), 12)


    if state == "wander":
        message = "don't leave boss"
    elif state == "rest":
        message = "zzz sleepy zzz"
    else:
        message = ""


    if message:
        text_surface = font.render(message,True, (180, 180, 180))
        text_rect = text_surface.get_rect(
            center = (int(circle_x), int(circle_y - radius - 30))  
        )
        screen.blit(text_surface, text_rect)


    if pygame.time.get_ticks() < nom_timer:
        text_surface = font.render(nom_text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(
            center = (int(circle_x), int(circle_y - radius - 25))
        )
        screen.blit(text_surface, text_rect)

    if pygame.time.get_ticks() < marrow_timer:
        text_surface = font.render(
            marrow_text, True, (255, 210, 80)
        )

        text_rect = text_surface.get_rect(
            center = (int(circle_x), int(circle_y - radius - 55))
        )

        screen.blit(text_surface, text_rect)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255)) 
    screen.blit(score_text, (20, 20))

    target_text = font.render(
        f"Target: {winning_score}",
        True, (180, 180, 180)
    )

    screen.blit(
        target_text, 
        target_text.get_rect(topright=(1260, 20))
    )

    bar_x = 20
    bar_y = 60
    bar_width = 250
    bar_height = 20

    pygame.draw.rect(
        screen, (70, 70, 70),
        (bar_x, bar_y, bar_width, bar_height)
    )

    health_width = (health/max_health) * bar_width

    hp_text = font.render(
        f"HP: {health}/{max_health}",
        True, (255, 255, 255)
    )
    screen.blit(hp_text, (bar_x + bar_width + 15, bar_y - 5))



    clock.tick(60)
    pygame.display.flip()

pygame.quit()

#commit test