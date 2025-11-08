import pygame, random, math
pygame.init()

# Screen setup
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders 🚀")

# Clock (controls FPS)
clock = pygame.time.Clock()

# --- Player Setup ---
playerImg = pygame.Surface((50, 50))
playerImg.fill((0, 255, 0))
playerX = 370
playerY = 480
playerX_change = 0

# --- Multiple Enemies Setup ---
num_of_enemies = 6
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []

for i in range(num_of_enemies):
    enemyImg.append(pygame.Surface((40, 40)))
    enemyImg[i].fill((255, 0, 0))
    enemyX.append(random.randint(0, 760))
    enemyY.append(random.randint(50, 150))
    enemyX_change.append(2)
    enemyY_change.append(25)

# --- Bullet Setup ---
bulletImg = pygame.Surface((5, 20))
bulletImg.fill((255, 255, 0))
bulletX = 0
bulletY = 480
bulletY_change = 8
bullet_state = "ready"

# --- Score and Font ---
score = 0
font = pygame.font.Font(None, 36)
game_over_font = pygame.font.Font(None, 80)

# --- (Optional) Sound ---
# To use, place a 'shoot.wav' file in same folder and uncomment:
# pygame.mixer.init()
# bullet_sound = pygame.mixer.Sound("shoot.wav")

# --- Functions ---
def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    # bullet_sound.play()  # uncomment if using sound
    screen.blit(bulletImg, (x + 22, y - 20))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX)**2 + (enemyY - bulletY)**2)
    return distance < 27

def show_score():
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

def game_over_text():
    over_text = game_over_font.render("GAME OVER", True, (255, 50, 50))
    screen.blit(over_text, (220, 250))
    sub_text = font.render("Press R to Restart or Q to Quit", True, (255, 255, 255))
    screen.blit(sub_text, (220, 330))

# --- Game Loop ---
running = True
game_over = False

while running:
    screen.fill((0, 0, 20))
    clock.tick(60)  # 60 FPS for smooth gameplay

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Restart or Quit after Game Over
        if game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    # Reset everything
                    score = 0
                    playerX = 370
                    playerY = 480
                    enemyX = [random.randint(0, 760) for _ in range(num_of_enemies)]
                    enemyY = [random.randint(50, 150) for _ in range(num_of_enemies)]
                    enemyX_change = [2 for _ in range(num_of_enemies)]
                    enemyY_change = [25 for _ in range(num_of_enemies)]
                    game_over = False
                elif event.key == pygame.K_q:
                    running = False
            continue  # skip the rest of the loop while game over

        # Player control
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX
                fire_bullet(bulletX, bulletY)
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                playerX_change = 0

    if game_over:
        game_over_text()
        pygame.display.update()
        continue

    # --- Player Movement ---
    playerX += playerX_change
    playerX = max(0, min(750, playerX))

    # --- Enemy Movement ---
    for i in range(num_of_enemies):
        # Game over condition
        if enemyY[i] > 440:
            game_over = True
            break

        enemyX[i] += enemyX_change[i]

        if enemyX[i] <= 0 or enemyX[i] >= 760:
            enemyX_change[i] *= -1
            enemyY[i] += enemyY_change[i]

        # Collision
        if isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
            bulletY = 480
            bullet_state = "ready"
            score += 1
            enemyX[i] = random.randint(0, 760)
            enemyY[i] = random.randint(50, 150)

            # Gradually increase difficulty
            if score % 5 == 0:
                for j in range(num_of_enemies):
                    if enemyX_change[j] > 0:
                        enemyX_change[j] += 0.2
                    else:
                        enemyX_change[j] -= 0.2

        enemy(enemyX[i], enemyY[i], i)

    # --- Bullet Movement ---
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change
    if bulletY <= 0:
        bulletY = 480
        bullet_state = "ready"

    # --- Draw Everything ---
    player(playerX, playerY)
    show_score()
    pygame.display.update()
