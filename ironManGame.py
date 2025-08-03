import pygame, pyautogui, random

pygame.init()
WIDTH, HEIGHT = pyautogui.size()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Iron Man")

fly = False
gameOver = False
score = 0
passAsteroid = False

background = pygame.transform.scale(pygame.image.load("sky2.jpg").convert(), (WIDTH, HEIGHT))

scrollSpeed = 3
asteroidFrequency = 4000 
lastAsteroid = pygame.time.get_ticks() - asteroidFrequency

scoreFont = pygame.font.SysFont("Arial", 50)

class Ironman(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image_orig = pygame.image.load("ironman.png").convert_alpha()
        self.image = self.image_orig
        self.rect = self.image.get_rect(center=(x, y))
        self.velocity = 0

    def update(self, fly, gameOver):
        if fly and not gameOver:
            self.velocity = min(self.velocity + 0.5, 8)
            if self.rect.bottom < HEIGHT:
                self.rect.y += self.velocity
                
            if pygame.mouse.get_pressed()[0]:
                self.velocity = -10
                
            angle = max(min(self.velocity * 3, 25), -25)
            self.image = pygame.transform.rotate(self.image_orig, -angle)
            self.rect = self.image.get_rect(center=self.rect.center)
        else:
            self.image = pygame.transform.rotate(self.image_orig, -90)
            self.rect = self.image.get_rect(center=self.rect.center)

class Asteroid(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("asteroid.png").convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        self.rect.x += scrollSpeed
        if self.rect.left > WIDTH:
            self.kill()

ironman = Ironman(WIDTH - 50, HEIGHT - 300)
ironman_group = pygame.sprite.Group(ironman)
asteroidGroup = pygame.sprite.Group()

clock = pygame.time.Clock()
run = True

while run:
    clock.tick(60)
    screen.blit(background, (0, 0))

    if fly and not gameOver:
        timeNow = pygame.time.get_ticks()
        if timeNow - lastAsteroid > asteroidFrequency:
            spawnY = random.randint(100, HEIGHT - 100)
            asteroid = Asteroid(-50, spawnY)
            asteroidGroup.add(asteroid)
            lastAsteroid = timeNow

        asteroidGroup.update()

        if len(asteroidGroup) > 0:
            iron = ironman_group.sprites()[0]
            asteroid = asteroidGroup.sprites()[0]

            if iron.rect.left > asteroid.rect.left and iron.rect.right < asteroid.rect.right and not passAsteroid:
                passAsteroid = True
                print("passing")

            if passAsteroid and iron.rect.left > asteroid.rect.right:
                score += 1
                passAsteroid = False

    ironman_group.update(fly, gameOver)
    ironman_group.draw(screen)
    asteroidGroup.draw(screen)

    scoreText = scoreFont.render(str(score), True, "white")
    screen.blit(scoreText, (50, 50))

    if pygame.sprite.spritecollideany(ironman, asteroidGroup):
        gameOver = True
        fly = False

    if ironman.rect.bottom >= HEIGHT:
        gameOver = True
        fly = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not fly and not gameOver:
                fly = True
                
            elif gameOver:
                ironman.rect.center = (WIDTH // 2 + 500, HEIGHT - 300)
                ironman.velocity = 0
                asteroidGroup.empty()
                fly = False
                gameOver = False
                score = 0
                passAsteroid = False
                lastAsteroid = pygame.time.get_ticks() - asteroidFrequency

    pygame.display.update()

pygame.quit()
