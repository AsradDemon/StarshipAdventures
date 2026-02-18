# Librerias
import math
import random
import pygame
import pygame.transform

# Iniciar pygame
pygame.init()

# Pantalla
ScX = 1280
ScY = 680
screen = pygame.display.set_mode((ScX, ScY))
clock = pygame.time.Clock()

# Fuente para texto en pantalla
font = pygame.font.Font("PlayMeGames-Demo.otf", 20)
bloody = pygame.font.Font("Bloody Scene.otf", 48)
numbs = pygame.font.Font("Hokjesgeest.otf", 18)
title_font = pygame.font.Font('SFTransRobotics.ttf', 80)

# Ventana de juego
pygame.display.set_caption("StarShip Adventures")
icon = pygame.image.load("spaceship_icon.png")
pygame.display.set_icon(icon)

# Importar los sprites

# Skins del jugador
# Skin 1
player_1 = pygame.image.load("spaceship.png")
player_1 = pygame.transform.scale(player_1, (30, 30))

# Skin 2
player_2 = pygame.image.load("spaceship2.png")
player_2 = pygame.transform.scale(player_2, (30, 30))

# Skin 3
player_3 = pygame.image.load("spaceship3.png")
player_3 = pygame.transform.scale(player_3, (30, 30))

# Skin 4
player_4 = pygame.image.load("spaceship4.png")
player_4 = pygame.transform.scale(player_4, (30, 30))

# Asteroide
Aster = pygame.image.load("asteroide.png")

# Crear los corazones, 'vivos', y 'muertos'
cor_viv = pygame.image.load("heart.png")
cor_mor = pygame.image.load("none_heart.png")
cor_viv = pygame.transform.scale(cor_viv, (30, 30))
cor_mor = pygame.transform.scale(cor_mor, (30, 30))

# Bateria
bat = pygame.image.load("batery.png")
bat = pygame.transform.scale(bat, (40, 40))

# Calabera
Dead = pygame.image.load("mortem.png")
Dead = pygame.transform.scale(Dead, (100, 100))

# Bala
Proy1 = pygame.image.load("bullet.png")
Proy1 = pygame.transform.scale(Proy1, (10, 10))
# Llama
Proy2 = pygame.image.load("flame.png")
Proy2 = pygame.transform.scale(Proy2, (10, 10))
# Cohete
Proy3 = pygame.image.load("star.png")
Proy3 = pygame.transform.scale(Proy3, (20, 20))
# Tron
Proy4 = pygame.image.load("block.png")
Proy4 = pygame.transform.scale(Proy4, (10, 10))

# Explosión
expo = pygame.image.load("Explotion.png")
expo = pygame.transform.scale(expo, (60, 60))

# Explosión del cohete
Rocket_expo = pygame.image.load("Rocket_Boom.png")
Rocket_expo = pygame.transform.scale(Rocket_expo, (200, 200))

# Power 1
powerShi = pygame.image.load("power_ball.png")
powerShi = pygame.transform.scale(powerShi, (30, 30))

# Power 2
powerInf = pygame.image.load("Triangle.png")
powerInf = pygame.transform.scale(powerInf, (30, 30))

# Convertir imagenes de negro a blanco


def convert_to_white(image):
    white_image = pygame.Surface(image.get_size(), pygame.SRCALPHA)
    white_image.fill((255, 255, 255, 0))

    for x in range(image.get_width()):
        for y in range(image.get_height()):
            if image.get_at((x, y))[:3] != (255, 255, 255):
                white_image.set_at(
                    (x, y), (255, 255, 255, image.get_at((x, y)).a))

    return white_image


player_1 = convert_to_white(player_1)
player_2 = convert_to_white(player_2)
player_3 = convert_to_white(player_3)
player_4 = convert_to_white(player_4)
Aster = convert_to_white(Aster)
Proy1 = convert_to_white(Proy1)
Proy2 = convert_to_white(Proy2)
Proy3 = convert_to_white(Proy3)
Proy4 = convert_to_white(Proy4)
expo = convert_to_white(expo)
cor_viv = convert_to_white(cor_viv)
cor_mor = convert_to_white(cor_mor)
bat = convert_to_white(bat)
Dead = convert_to_white(Dead)
Rocket_expo = convert_to_white(Rocket_expo)
powerShi = convert_to_white(powerShi)
powerInf = convert_to_white(powerInf)

Game = True

while Game:
    start = True
    mode = 1
    player = player_1
    gun = 1

    # Pantalla de inicio
    while start:
        screen.fill("black")
        # Cerrar con la 'X'
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Mortem = False
                running = False
                reset = False
                start = False
                Game = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            Mortem = False
            running = False
            reset = False
            start = False
            Game = False
        if keys[pygame.K_x]:
            Mortem = False
            running = False
            reset = False
            start = False

        # Obtener la nave por medio de 1, 2, 3, 4
        keys = pygame.key.get_pressed()
        if keys[pygame.K_1]:
            mode = 1
            player = player_1
            gun = 1
        if keys[pygame.K_2]:
            mode = 2
            player = player_2
            gun = 2
        if keys[pygame.K_3]:
            mode = 3
            player = player_3
            gun = 3
        if keys[pygame.K_4]:
            mode = 4
            player = player_4
            gun = 4

        if keys[pygame.K_SPACE]:
            start = False
            reset = True

        # Mostrar elementos
        screen.blit(player, (ScX // 2, ScY // 2))
        title = title_font.render(
            "STARSHIP ADVENTURES", True, (255, 255, 255))
        screen.blit(title, ((ScX//2) - (title.get_width()//2),
                            (ScY//2) - (3 * title.get_height())))
        select_player = font.render(
            "SELECT SPACESHIP", True, (255, 255, 255))
        screen.blit(select_player, (ScX // 2 - select_player.get_width() //
                    2.4, ScY // 2 - player.get_height() - select_player.get_height()))
        replay = font.render("PRESS SPACE",
                             True, (255, 255, 255))
        screen.blit(replay, ((ScX//2) - (replay.get_width() //
                             2.5), (ScY//2) + (replay.get_height()//2) + (player.get_height() * 1.8)))

        # Screen refresh
        pygame.display.flip()

    while reset:
        # Variables
        running = True  # Comprobante si el programa corre o no
        Mortem = False  # Pantalla de muerte
        # Velocidad del jugador
        if mode == 1 or mode == 4:
            Vel = 250
        if mode == 2:
            Vel = 200
        if mode == 3:
            Vel = 300

        # Numero de vidas del jugador
        if mode == 1 or mode == 4:
            Vid = 4
        if mode == 2:
            Vid = 3
        if mode == 3:
            Vid = 5
        Vid_Max = Vid
        rot = 360  # Grados que puede rotar el jugador por segundo
        bat_rec = bat.get_width()  # Carga de la bateria inicial

        x = 0  # X
        y = 0  # Y

        collision_count = 0  # Contador de colisiones

        if gun == 1:
            Proy = Proy1
            bull_cout = 10  # Balas disponibles
            bull_lim = 50  # Maximo balas
            bull_cool = 1  # Tiempo de cooldown de aumento de balas en segundos
            bull_cool_act = 0.0  # Tiempo actual cooldown de regeneración de balas

            ProyVel = 500  # Velocidad del proyectil
            cooldown_time = 0.15  # Tiempo de cooldown de las balas en segundos
            current_cooldown = 0.0  # Inicializar el cooldown actual de balas

        if gun == 2:
            Proy = Proy2
            fuel = 100.0  # Porcentaje inicial del combustible
            fuel_decrement_rate = 10.0  # Decremento por segundo
            fuel_regeneration_rate = 4.0  # Regeneración por segundo
            fuel_max = fuel  # Maximo de combustible
            max_distance_min = 100  # Distancia minima que un proyectil puede recorrer
            max_distance_max = 150  # Distancia máxima que un proyectil puede recorrer

            ProyVel = 300  # Velocidad para simular llamas
            cooldown_time = 0.005  # Disparos rápidos y continuos
            current_cooldown = 0.0
            bull_cool_act = 0.0  # Tiempo actual cooldown de regeneración de balas

        if gun == 3:
            Proy = Proy3
            ProyVel = 600  # Velocidad del cohete
            cooldown_time = 1.0  # Disparos lentos
            rad_expo = 50  # Radio de la exploción
            current_cooldown = 0.0
            bull_cool_act = 0.0  # Tiempo actual cooldown de regeneración de cohetes
            bull_cout = 10  # Balas disponibles
            bull_lim = 50  # Maximo cohetes
            bull_cool = 1  # Tiempo de cooldown de aumento de cohetes en segundos
        if gun == 4:
            Proy = Proy4
            ProyX = 0  # Coordenada X del rastro
            ProyY = 0  # Coordenada Y del rastro
            current_cooldown = 0.0
            bull_cool_act = 0.0  # Tiempo actual del cooldown
            dist = 1  # Distancia d la fila, mientras menor sea el numero, mayor es la distancia
            rango = 10
            inicio = 20
            rang = 3
            sm_min = inicio - rango
            sm_max = inicio + rango
            prom = (sm_max + sm_min) // 2

        Tam_Ast_min = 50  # Tamaño minimo de los asteroides
        Tam_Ast_max = 75  # Tamaño maximo de los asteroides

        # Jugador inicial
        PlA = 0  # Ángulo iniciala
        PlX = screen.get_width() / 2  # Posición x
        PlY = screen.get_height() / 2  # Posición y
        PlPos = [PlX, PlY]  # Posición x + y
        Fric = 0.97
        movef = 0
        moveb = 0

        # Lista de proyectiles
        projectiles = []

        # Lista de asteroides
        asteroids = []

        # Lista de explosiones
        explosions = []

        # Lista de explosiones de cohete
        Rockets = []

        # Lista de poderes
        powers = []

        def add_explosion(x, y):
            explosions.append({"x": x, "y": y, "time": 0.2}
                              )  # Duración de 0.2 segundos

        def add_rocket(x, y):
            rocket_expo_rect = Rocket_expo.get_rect(center=(x, y))
            # Duración de 0.2 segundos
            Rockets.append(
                {"x": x, "y": y, "rect": rocket_expo_rect, "time": 0.2})

        # Actualización de explosiones activas
        def update_explosions(dt):
            for Rocket in Rockets[:]:
                Rocket["time"] -= dt
                if Rocket["time"] <= 0:
                    Rockets.remove(Rocket)

        # Main loop
        while running:
            # Delta time
            dt = clock.tick(60) / 1000

            # Cerrar con la 'X'
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    reset = False
                    Game = False
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                running = False
                reset = False
                Game = False
            if keys[pygame.K_x]:
                running = False
                reset = False
            # Movimiento del jugador
            keys = pygame.key.get_pressed()

            St_Vel = Vel
            if keys[pygame.K_LSHIFT]:
                St_Vel = Vel / 2

            if keys[pygame.K_LCTRL]:
                St_Vel = Vel * 1.5

            if keys[pygame.K_a]:  # Rotar izquierda
                PlA -= rot * dt * (St_Vel / Vel)

            if keys[pygame.K_d]:  # Rotar derecha
                PlA += rot * dt * (St_Vel / Vel)

            rad = math.radians(PlA)

            if keys[pygame.K_w]:  # Adelante
                PlPos[0] += St_Vel * math.sin(rad) * dt
                PlPos[1] -= St_Vel * math.cos(rad) * dt
                movef = 1

            if keys[pygame.K_s]:  # Atrás
                PlPos[0] -= St_Vel * math.sin(rad) * dt
                PlPos[1] += St_Vel * math.cos(rad) * dt
                moveb = 1

            if movef > 0.05 and not keys[pygame.K_w]:
                PlPos[1] -= St_Vel * math.cos(rad) * dt * movef
                PlPos[0] += St_Vel * math.sin(rad) * dt * movef
                movef *= Fric
            if moveb > 0.1 and not keys[pygame.K_s]:
                PlPos[1] += St_Vel * math.cos(rad) * dt * moveb
                PlPos[0] -= St_Vel * math.sin(rad) * dt * moveb
                moveb *= Fric

            # Limitar al jugador dentro de los límites de la pantalla
            PlPos[0] = max(0, min(ScX, PlPos[0]))
            PlPos[1] = max(0, min(ScY, PlPos[1]))

            # Actualizar cooldown
            current_cooldown -= dt
            bull_cool_act -= dt

            # Generar asteroides
            if random.randint(1, 60) == 1:  # Probabilidad de 1/60 por frame
                side = random.randint(1, 4)
                if side == 1:  # Izquierda
                    AstX = 0
                    AstY = random.randint(0, screen.get_height())
                elif side == 2:  # Derecha
                    AstX = screen.get_width()
                    AstY = random.randint(0, screen.get_height())
                elif side == 3:  # Arriba
                    AstX = random.randint(0, screen.get_width())
                    AstY = 0
                elif side == 4:  # Abajo
                    AstX = random.randint(0, screen.get_width())
                    AstY = screen.get_height()

                # Calcular el ángulo hacia el jugador
                angle_to_player = math.atan2(PlPos[1] - AstY + random.randint(-2000, 2000), PlPos[0] - AstX + random.randint(-2000, 2000))
                speed = random.randint(50, 100)  # Velocidad del asteroide
                size = random.randint(Tam_Ast_min, Tam_Ast_max)
                AsterRot = random.randint(-20, 20)
                asteroids.append(
                    {"x": AstX, "y": AstY, "angle": angle_to_player, "speed": speed,
                     "size": size, "Rot": AsterRot, "Rot2": 0})

            # Actualizar posición de los asteroides
            for asteroid in asteroids:
                asteroid["x"] += asteroid["speed"] * \
                    math.cos(asteroid["angle"]) * dt
                asteroid["y"] += asteroid["speed"] * \
                    math.sin(asteroid["angle"]) * dt

                # Colisión con los bordes de la pantalla
                if (asteroid["x"] < 0 or asteroid["x"] > screen.get_width() or asteroid["y"] < 0 or
                        asteroid["y"] > screen.get_height()):
                    asteroids.remove(asteroid)

            # Disparar proyectiles tipo 1
            if gun == 1:
                if keys[pygame.K_SPACE] and current_cooldown <= 0 and bull_cout > 0:
                    rad = math.radians(PlA)
                    ProyPos = [PlPos[0] + 30 *
                               math.sin(rad), PlPos[1] - 30 * math.cos(rad)]
                    projectiles.append(
                        {"pos": ProyPos, "angle": PlA, "speed": ProyVel})
                    current_cooldown = cooldown_time
                    bull_cout -= 1

                # Regenerar balas
                if bull_cool_act <= 0 and bull_cout < bull_lim:
                    bull_cout += 1
                    bull_cool_act = bull_cool

                # Actualizar posición de los proyectiles
                for projectile in projectiles:
                    rad = math.radians(projectile["angle"])
                    projectile["pos"][0] += projectile["speed"] * \
                        math.sin(rad) * dt
                    projectile["pos"][1] -= projectile["speed"] * \
                        math.cos(rad) * dt

                    # Colisión con los bordes de la pantalla
                    if (projectile["pos"][0] < 0 or projectile["pos"][0] > screen.get_width() or
                            projectile["pos"][1] < 0 or projectile["pos"][1] > screen.get_height()):
                        projectiles.remove(projectile)

            # Disparar proyectiles tipo 2
            if gun == 2:
                if keys[pygame.K_SPACE]:
                    if current_cooldown <= 0 and fuel > 1:
                        flame_dir = PlA + random.randint(-15, 15)
                        rad = math.radians(flame_dir)
                        ProyPos = [PlPos[0] + 30 *
                                   math.sin(rad), PlPos[1] - 30 * math.cos(rad)]
                        projectiles.append(
                            {"pos": ProyPos, "angle": flame_dir, "speed": ProyVel, "distance": 0})
                        current_cooldown = cooldown_time
                        fuel -= fuel_decrement_rate * dt  # Decrementar combustible
                else:
                    # Regenerar combustible
                    if fuel < fuel_max:
                        fuel += fuel_regeneration_rate * dt
                        # Asegurar que no supere el 100%
                        fuel = min(fuel, fuel_max)

                # Actualizar posición de los proyectiles
                for projectile in projectiles:
                    rad = math.radians(projectile["angle"])
                    projectile["pos"][0] += projectile["speed"] * \
                        math.sin(rad) * dt
                    projectile["pos"][1] -= projectile["speed"] * \
                        math.cos(rad) * dt
                    projectile["distance"] += projectile["speed"] * \
                        dt  # Actualizar distancia recorrida

                    # Colisión con los bordes de la pantalla o superar distancia máxima
                    if (projectile["pos"][0] < 0 or projectile["pos"][0] > screen.get_width() or
                            projectile["pos"][1] < 0 or projectile["pos"][1] > screen.get_height() or
                            projectile["distance"] > random.randint(max_distance_min, max_distance_max)):
                        projectiles.remove(projectile)

            # Disparar proyectiles tipo 3
            if gun == 3:
                if keys[pygame.K_SPACE] and current_cooldown <= 0 and bull_cout > 0:
                    rad = math.radians(PlA)
                    ProyPos = [PlPos[0] + 30 *
                               math.sin(rad), PlPos[1] - 30 * math.cos(rad)]
                    projectiles.append(
                        {"pos": ProyPos, "angle": PlA, "speed": ProyVel})
                    current_cooldown = cooldown_time
                    bull_cout -= 1
                if current_cooldown <= 0:
                    current_cooldown = 0

                # Regenerar balas
                if bull_cool_act <= 0 and bull_cout < bull_lim:
                    bull_cout += 1
                    bull_cool_act = bull_cool

                # Actualizar posición de los proyectiles
                for projectile in projectiles:
                    rad = math.radians(projectile["angle"])
                    projectile["pos"][0] += projectile["speed"] * \
                        math.sin(rad) * dt
                    projectile["pos"][1] -= projectile["speed"] * \
                        math.cos(rad) * dt

                    # Colisión con los bordes de la pantalla
                    if (projectile["pos"][0] < 0 or projectile["pos"][0] > screen.get_width() or
                            projectile["pos"][1] < 0 or projectile["pos"][1] > screen.get_height()):
                        projectiles.remove(projectile)

                # Colisiones entre proyectiles y asteroides
                for projectile in projectiles:
                    for asteroid in asteroids:
                        dx = projectile["pos"][0] - asteroid["x"]
                        dy = projectile["pos"][1] - asteroid["y"]
                        distance = math.sqrt(dx ** 2 + dy ** 2)
                        if distance < asteroid["size"] / 2:
                            # Dibujar la explosión usando el sprite Rocket_expo
                            rocket_expo_rect = Rocket_expo.get_rect(
                                center=(asteroid["x"], asteroid["y"]))
                            screen.blit(Rocket_expo, rocket_expo_rect)
                            add_explosion(asteroid["x"], asteroid["y"])
                            add_rocket(asteroid["x"], asteroid["y"])
                            projectiles.remove(projectile)
                            asteroids.remove(asteroid)
                            collision_count += 1
                            break

                update_explosions(dt)

                # Dibujar explosiones activas
                for Rocket in Rockets:
                    screen.blit(Rocket_expo, Rocket["rect"])

                # Colisiones entre asteroides y explosiones
                for asteroid in asteroids[:]:
                    asteroid_rect = pygame.Rect(asteroid["x"] - asteroid["size"] / 2,
                                                asteroid["y"] - asteroid["size"] /
                                                2, asteroid["size"],
                                                asteroid["size"])
                    for Rocket in Rockets:
                        if asteroid_rect.colliderect(Rocket["rect"]):
                            asteroids.remove(asteroid)
                            collision_count += 1
                            break

            # Disparo tipo 4
            if gun == 4:
                if keys[pygame.K_SPACE]:
                    rad = math.radians(PlA)
                    if prom > (sm_max - rang):
                        prom = sm_max - rang
                    if prom < (sm_min + prom):
                        prom = sm_min + prom
                    prom = random.randint(prom - rang, prom + rang)
                    ProyPos = [PlPos[0] - prom *
                               math.sin(rad), PlPos[1] + prom * math.cos(rad)]
                    TimeLapsed = 2
                    projectiles.append(
                        {"pos": ProyPos, "angle": PlA, "Time": TimeLapsed})

                for projectile in projectiles:
                    projectile["Time"] -= dist * dt
                    if projectile["Time"] <= 0:
                        projectiles.remove(projectile)

            # Colisiones entre proyectiles y asteroides
            for projectile in projectiles:
                for asteroid in asteroids:
                    dx = projectile["pos"][0] - asteroid["x"]
                    dy = projectile["pos"][1] - asteroid["y"]
                    distance = math.sqrt(dx ** 2 + dy ** 2)
                    if distance < asteroid["size"] / 2:
                        add_explosion(asteroid["x"], asteroid["y"])
                        projectiles.remove(projectile)
                        asteroids.remove(asteroid)
                        collision_count += 1
                        break

            # Colisiones entre jugador y asteroides
            player_rect = pygame.Rect(PlPos[0] - player.get_width() / 2, PlPos[1] -
                                      player.get_height() / 2, player.get_width(), player.get_height())
            for asteroid in asteroids:
                asteroid_rect = pygame.Rect(
                    asteroid["x"] - asteroid["size"] / 2,
                    asteroid["y"] - asteroid["size"] / 2, asteroid["size"], asteroid["size"])
                if player_rect.colliderect(asteroid_rect):
                    add_explosion(PlPos[0], PlPos[1])
                    asteroids.remove(asteroid)
                    Vid -= 1

            # Colisiones entre asteroides y asteroides
            for i, asteroid_1 in enumerate(asteroids):
                for j, asteroid_2 in enumerate(asteroids):
                    if i != j:
                        dx = asteroid_1["x"] - asteroid_2["x"]
                        dy = asteroid_1["y"] - asteroid_2["y"]
                        distance = math.sqrt(dx ** 2 + dy ** 2)
                        if distance < (asteroid_1["size"] + asteroid_2["size"]) / 2:
                            add_explosion(
                                (asteroid_1["x"] + asteroid_2["x"]) / 2,
                                (asteroid_1["y"] + asteroid_2["y"]) / 2)
                            asteroids.remove(asteroid_1)
                            asteroids.remove(asteroid_2)
                            break

            # Actualizar explosiones
            for explosion in explosions:
                explosion["time"] -= dt
                if explosion["time"] <= 0:
                    explosions.remove(explosion)

            # Actualizar explosiones
            for Rocket in Rockets:
                Rocket["time"] -= dt
                if Rocket["time"] <= 0:
                    Rockets.remove(Rocket)

            # Dibujar todo
            screen.fill("black")
            Rot_img = pygame.transform.rotate(player, -PlA)
            Rot_rect = Rot_img.get_rect(center=PlPos)
            screen.blit(Rot_img, Rot_rect.topleft)
            for asteroid in asteroids:
                asteroid["Rot2"] += asteroid["Rot"] * dt
                scaled_asteroid = pygame.transform.scale(
                    Aster, (asteroid["size"], asteroid["size"]))
                rotated_asteroid = pygame.transform.rotate(
                    scaled_asteroid, asteroid["Rot2"])
                screen.blit(rotated_asteroid,
                            (asteroid["x"] - asteroid["size"] / 2,
                             asteroid["y"] - asteroid["size"] / 2))
            for projectile in projectiles:
                Proy_Rot = pygame.transform.rotate(Proy, projectile["angle"])
                screen.blit(Proy_Rot, (projectile["pos"][0] - Proy_Rot.get_width() /
                            2, projectile["pos"][1] - Proy_Rot.get_height() / 2))
            for explosion in explosions:
                screen.blit(
                    expo, (explosion["x"] - expo.get_width() / 2, explosion["y"] - expo.get_height() / 2))
            for Rocket in Rockets:
                screen.blit(
                    Rocket_expo, (Rocket["x"] - Rocket_expo.get_width() / 2,
                                  Rocket["y"] - Rocket_expo.get_height() / 2)
                )

            # Mostrar Vidas

            Vids = 1
            cor_pos = 20
            cor_fil = 10
            fils = 10

            for n in range(Vid_Max):
                if Vid >= Vids:
                    screen.blit(cor_viv, (cor_pos, cor_fil))
                else:
                    screen.blit(cor_mor, (cor_pos, cor_fil))

                cor_pos += 35
                Vids += 1
                if Vids > fils:
                    cor_fil += 35
                    cor_pos = 20
                    fils += 10

            # Mostrar balas disponibles en la pantalla
            if gun == 1:
                bull_cout_screen = numbs.render(
                    f"{str(bull_cout).zfill(2)}", True, (255, 255, 255))
                screen.blit(bull_cout_screen, ((ScX - 50), 33))

            # Coordenadas de bateria
            if gun == 2:
                # Fijas
                bat_pos = [(ScX - 60), 33]
                bat_sup_lef = [bat_pos[0], bat_pos[1] +
                               (1/3 * bat.get_height())]
                bat_bot_lef = [bat_pos[0], bat_pos[1] +
                               (2/3 * bat.get_height() + 2)]
                # Mobiles
                bat_max = bat.get_width() - 5  # Carga maxima
                bat_rec = (bat_max / 100) * fuel  # Cuanta carga tiene

                if bat_rec >= bat_max:
                    bat_rec = bat_max
                if bat_rec <= 0:
                    bat_rec = 0

                tam_bat = (bat_pos[0] + bat_rec)
                bat_sup_rig = [tam_bat,
                               bat_pos[1] + (1/3 * bat.get_height())]
                bat_bot_rig = [tam_bat,
                               bat_bot_lef[1]]

                # Mostrar bateria
                screen.blit(bat, bat_pos)

                charge = pygame.draw.polygon(
                    screen, (255, 255, 255), (bat_sup_lef, bat_bot_lef, bat_bot_rig, bat_sup_rig))

            if gun == 3:
                show_current = str(current_cooldown)[0:4]
                if show_current == "0":
                    show_current = "0.00"
                else:
                    show_current = show_current
                bull_cool_screen = numbs.render(
                    f"{show_current}", True, (255, 255, 255))
                screen.blit(bull_cool_screen, ((ScX - 80), 33))

            # Mostrar contador de colisiones en la pantalla
            formatted_count = str(collision_count).zfill(4)
            text = numbs.render(f"{formatted_count}", True, (255, 255, 255))
            screen.blit(text, ((ScX - 80), 10))

            # Refrescar pantalla
            pygame.display.flip()

            # Finalizar el juego si las vidas son cero
            if Vid <= 0:
                Mortem = True

            # Pantalla de muerte
            while Mortem:
                # Cerrar con la 'X'
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Mortem = False
                        running = False
                        reset = False
                        Game = False
                keys = pygame.key.get_pressed()
                if keys[pygame.K_ESCAPE]:
                    Mortem = False
                    running = False
                    reset = False
                    Game = False
                if keys[pygame.K_x]:
                    Mortem = False
                    running = False
                    reset = False

                keys = pygame.key.get_pressed()
                if keys[pygame.K_r]:
                    Mortem = False
                    running = False
                screen.blit(Dead, (ScX//2 - Dead.get_width() //
                            2, ScY//2 - Dead.get_height()//2))
                GameOver = bloody.render("GAME OVER",
                                         True, (255, 255, 255))
                replay = font.render("PRESS R TO RESET",
                                     True, (255, 255, 255))
                screen.blit(GameOver, (ScX//2 - GameOver.get_width() //
                            2, ScY//2 - GameOver.get_height()//2 - Dead.get_height()))
                screen.blit(replay, (ScX//2 - replay.get_width() //
                            2, ScY//2 + replay.get_height()//2 + Dead.get_height()))
                pygame.display.flip()
            Mortem = False

pygame.quit()


"""# Colisiones entre proyectiles y powerInfLes
            for projectile in projectiles:
                for powerInfL in powers:
                    dx = projectile["pos"][0] - powerInfL["x"]
                    dy = projectile["pos"][1] - powerInfL["y"]
                    distance = math.sqrt(dx ** 2 + dy ** 2)
                    if distance < powerInfL["size"] / 2:
                        add_explosion(powerInfL["x"], powerInfL["y"])
                        projectiles.remove(projectile)
                        powers.remove(powerInfL)
                        collision_count += 1
                        break

            # Colisiones entre jugador y powerInfLes
            player_rect = pygame.Rect(PlPos[0] - player.get_width() / 2, PlPos[1] -
                                      player.get_height() / 2, player.get_width(), player.get_height())
            for powerInfL in powers:
                powerInfL_rect = pygame.Rect(
                    powerInfL["x"] - powerInfL["size"] / 2,
                    powerInfL["y"] - powerInfL["size"] / 2, powerInfL["size"], powerInfL["size"])
                if player_rect.colliderect(powerInfL_rect):
                    add_explosion(PlPos[0], PlPos[1])
                    powers.remove(powerInfL)
                    Vid -= 1



            # Actualizar posición de los powerInfLes
            for powerInfL in powers:
                powerInfL["x"] += powerInfL["speed"] * \
                    math.cos(powerInfL["angle"]) * dt
                powerInfL["y"] += powerInfL["speed"] * \
                    math.sin(powerInfL["angle"]) * dt

                # Colisión con los bordes de la pantalla
                if (powerInfL["x"] < 0 or powerInfL["x"] > screen.get_width() or powerInfL["y"] < 0 or
                        powerInfL["y"] > screen.get_height()):
                    powers.remove(powerInfL)

            # Colisiones entre jugador y powerShiLes
            player_rect = pygame.Rect(PlPos[0] - player.get_width() / 2, PlPos[1] -
                                      player.get_height() / 2, player.get_width(), player.get_height())
            for powerShiL in powers:
                powerShiL_rect = pygame.Rect(
                    powerShiL["x"] - powerShiL["size"] / 2,
                    powerShiL["y"] - powerShiL["size"] / 2, powerShiL["size"], powerShiL["size"])
                if player_rect.colliderect(powerShiL_rect):
                    add_explosion(PlPos[0], PlPos[1])
                    powers.remove(powerShiL)
                    Vid -= 1



            # Actualizar posición de los powerShiLes
            for powerShiL in powers:
                powerShiL["x"] += powerShiL["speed"] * \
                    math.cos(powerShiL["angle"]) * dt
                powerShiL["y"] += powerShiL["speed"] * \
                    math.sin(powerShiL["angle"]) * dt

                # Colisión con los bordes de la pantalla
                if (powerShiL["x"] < 0 or powerShiL["x"] > screen.get_width() or powerShiL["y"] < 0 or
                        powerShiL["y"] > screen.get_height()):
                    powers.remove(powerShiL)

            # Generar asteroides
            if random.randint(1, 3000) == 1:  # Probabilidad de 1/60 por frame
                side = random.randint(1, 4)
                if side == 1:  # Izquierda
                    AstX = 0
                    AstY = random.randint(0, screen.get_height())
                elif side == 2:  # Derecha
                    AstX = screen.get_width()
                    AstY = random.randint(0, screen.get_height())
                elif side == 3:  # Arriba
                    AstX = random.randint(0, screen.get_width())
                    AstY = 0
                elif side == 4:  # Abajo
                    AstX = random.randint(0, screen.get_width())
                    AstY = screen.get_height()

                # Calcular el ángulo hacia el jugador
                angle_to_player = math.atan2(PlPos[1] - AstY + random.randint(-2000, 2000), PlPos[0] - AstX + random.randint(-2000, 2000))
                speed = random.randint(50, 100)  # Velocidad del asteroide
                size = random.randint(Tam_Ast_min, Tam_Ast_max)
                AsterRot = random.randint(-20, 20)
                asteroids.append(
                    {"x": AstX, "y": AstY, "angle": angle_to_player, "speed": speed,
                     "size": size, "Rot": AsterRot, "Rot2": 0})"""