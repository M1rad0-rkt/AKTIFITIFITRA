import pygame
import random

# Initialisation
pygame.init()
pygame.mixer.init()  # Initialiser le mixer pour les sons

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AKTIFITIFITRA")
clock = pygame.time.Clock()
FONT = pygame.font.Font(None, 50)

# Chargement des images
back_image = pygame.image.load('Images/Back.jpg')  # Image de la fusée du joueur
back_image = pygame.transform.scale(back_image, (800, 600))
player_image = pygame.image.load('Images/player_rocket.png')  # Image de la fusée du joueur
player_image2 = pygame.image.load('Images/player_rocket2.png')  # Nouvelle joueur
player_width, player_height = player_image.get_size()
enemy_image = pygame.image.load('Images/enemy_rocket.png')  # Image de la fusée ennemie
enemy_width, enemy_height = enemy_image.get_size()
bullet_image = pygame.image.load('Images/bullet.png')  # Image du projectile
bullet_width, bullet_height = bullet_image.get_size()
bonus_image = pygame.image.load('Images/bonus.png')  # Image du bonus
bonus_width, bonus_height = bonus_image.get_size()

# Chargement des sons
shoot_sound = pygame.mixer.Sound('Sons/shoot.wav')  # Son de tir
start_game_sound = pygame.mixer.Sound('Sons/start_game.wav')  # Son du démarrage
menu_option_sound = pygame.mixer.Sound('Sons/menu_option.wav')  
cry_sound = pygame.mixer.Sound('Sons/player_cry.wav')  # Son de cri
explosion_sound = pygame.mixer.Sound('Sons/explosion.wav')  # Son d'explosion
alert = pygame.mixer.Sound('Sons/Alert.wav')  # Son d'explosion

# logo du jeu
logo = pygame.image.load("Images/logo.png")  # Remplacez par le chemin de votre image

# Définir l'image comme icône du jeu
pygame.display.set_icon(logo)

# Couleurs
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
# Variables de l'utilisateur
player_speed = 10
enemy_speed = 2
max_enemies = 5  # Limiter le nombre d'ennemis à l'écran
bullet_speed = 15

# Variables du jeu
player_x = WIDTH // 2
player_y = HEIGHT - player_height - 10
player_velocity = 0

bullets = []
enemies = []
bonuses = []
score = 0
lives = 3
game_over = False

# Fonctions de base
def afficher_texte(texte, police, couleur, surface, x, y):
    texte_obj = police.render(texte, True, couleur)
    texte_rect = texte_obj.get_rect(center=(x, y))
    surface.blit(texte_obj, texte_rect)

def creer_ennemi():
    x = random.randint(0, WIDTH - enemy_width)
    y = random.randint(-100, -40)
    return pygame.Rect(x, y, enemy_width, enemy_height)

def creer_bonus():
    x = random.randint(0, WIDTH - bonus_width)
    y = random.randint(-100, -40)
    return pygame.Rect(x, y, bonus_width, bonus_height)

def gerer_collisions():
    global score, lives
    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if bullet.colliderect(enemy):
                enemies.remove(enemy)
                bullets.remove(bullet)
                explosion_sound.play()  # Jouer le son d'explosion
                score += 10
                break
        if enemy.colliderect(pygame.Rect(player_x, player_y, player_width, player_height)):
            enemies.remove(enemy)
            lives -= 1
            if lives>= 1:
                alert.play()
            if lives <= 0:
                cry_sound.play()  # Jouer le son de cri lorsque les vies atteignent 0
                global game_over
                game_over = True

    # Gestion des collisions avec les bonus
    for bonus in bonuses[:]:
        if pygame.Rect(player_x, player_y, player_width, player_height).colliderect(bonus):
            bonuses.remove(bonus)
            score += 20  # Ajoute un bonus de score
            break


def menu_principal():
    global player_x, player_y, bullets, enemies, score, lives, game_over
    
    # Jouer un son au démarrage du menu
    start_game_sound.play()
    
    while True:
        screen.blit(back_image, (0, 0))
        afficher_texte("AKTIFITIFITRA", FONT, GREEN, screen, WIDTH // 2, 100)
        afficher_texte("1. Commencer", FONT, GRAY, screen, WIDTH // 2, 250)
        afficher_texte("2. Aides et astuces", FONT, GRAY, screen, WIDTH // 2, 350)
        afficher_texte("3. Quitter", FONT, GRAY, screen, WIDTH // 2, 450)

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    menu_option_sound.play()  # Son de sélection
                    boucle_de_jeu()
                elif event.key == pygame.K_2:
                    menu_option_sound.play()  # Son de sélection
                    ecran_aide()
                elif event.key == pygame.K_3:
                    menu_option_sound.play()  # Son de sélection
                    pygame.quit()
                    exit()


def ecran_aide():
    while True:
        screen.blit(back_image, (0, 0))
        afficher_texte("Aides et Astuces", FONT, WHITE, screen, WIDTH // 2, 100)
        afficher_texte("Déplacez-vous avec les flèches.", FONT, GRAY, screen, WIDTH // 2, 250)
        afficher_texte("Tirez avec la barre espace.", FONT, GRAY, screen, WIDTH // 2, 300)
        afficher_texte("Appuyez sur 'B' pour revenir.", FONT, GRAY, screen, WIDTH // 2, 400)
        afficher_texte("Après 200 points, votre avion changera !", FONT, GREEN, screen, WIDTH // 2, 450)

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_b:
                menu_option_sound.play()  # Son de sélection
                return

def boucle_de_jeu():
    start_game_sound.stop()
    global player_x, player_y, bullets, enemies, score, lives, game_over, player_image
    player_x = WIDTH // 2
    player_y = HEIGHT - player_height - 10
    bullets.clear()
    enemies.clear()
    bonuses.clear()
    score = 0
    lives = 3
    game_over = False
    player_image = player_image  
    
    while not game_over:
        screen.blit(back_image, (0, 0))
        afficher_texte(f"Score: {score}", FONT, WHITE, screen, WIDTH // 2, 50)
        afficher_texte(f"Vies: {lives}", FONT, WHITE, screen, 100, 50)
 

        # Changer d'avion après avoir atteint 200 points
        if score >= 200:
            player_image = player_image2 # Change l'avion après 200 points

        # Dessiner le joueur (avec l'image)
        screen.blit(player_image, (player_x, player_y))

        # Dessiner les balles (avec l'image)
        for bullet in bullets:
            screen.blit(bullet_image, bullet)

        # Dessiner les ennemis (avec l'image)
        for enemy in enemies:
            screen.blit(enemy_image, enemy)

        # Dessiner les bonus
        for bonus in bonuses:
            screen.blit(bonus_image, bonus)

        # Gestion des collisio+9ns
        gerer_collisions()

        # Ajuster la limite maximale d'ennemis en fonction du score
        dynamic_max_enemies = max_enemies + (score // 100)  # Augmente max_enemies de 1 tous les 100 points

        if len(enemies) < dynamic_max_enemies:
            if random.randint(1, 50) == 1:  # Probabilité inchangée
                enemies.append(creer_ennemi())

        # Ajouter de nouveaux bonus, mais avec moins de chance (1 chance sur 500)
        if len(bonuses) < 3 and random.randint(1, 500) == 1:
            bonuses.append(creer_bonus())

        # Déplacer les ennemis
        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if lives <= 0:
                game_over = True

        # Déplacer les bonus
        for bonus in bonuses[:]:
            bonus.y += 3  # Vitesse de descente des bonus
            if bonus.y > HEIGHT:
                bonuses.remove(bonus)

        # Déplacement du joueur (utiliser les touches gauche, droite, haut et bas)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
            player_x += player_speed
        if keys[pygame.K_UP] and player_y > 0:
            player_y -= player_speed
        if keys[pygame.K_DOWN] and player_y < HEIGHT - player_height:
            player_y += player_speed

        # Tirer des balles
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullet = pygame.Rect(player_x + player_width // 2 - bullet_width // 2, player_y, bullet_width, bullet_height)
                    bullets.append(bullet)
                    shoot_sound.play()  # Jouer le son à chaque tir

        # Déplacer les balles
        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.y < 0:
                bullets.remove(bullet)

        pygame.display.flip()

        # Vérification de la fin du jeu
        if game_over:
            afficher_score_final()

        clock.tick(60)

def afficher_score_final():
    while True:  # Attendre que l'utilisateur fasse un choix
        screen.blit(back_image, (0, 0))  # Remplir l'écran de noir lors de la fin du jeu
        afficher_texte(f"Game Over! Score final: {score}", FONT, RED, screen, WIDTH // 2, HEIGHT // 2 - 50)
        afficher_texte(f"   'R' recommencer ou 'M' retourner au menu.", FONT, WHITE, screen, WIDTH // 2, HEIGHT // 2 + 50)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    boucle_de_jeu()  # Redémarre le jeu
                    return  # Quitter l'écran de score
                if event.key == pygame.K_m:
                    menu_principal()  # Retour au menu principal
                    return  # Quitter l'écran de score

        clock.tick(60)  # Limiter les FPS pour éviter de consommer trop de ressources

    
# Lancement du menu principal
menu_principal()
