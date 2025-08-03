import pygame, random, pyautogui

fly = False
gameOver = False

pygame.init()
print(pyautogui.size())
WIDTH, HEIGHT = pyautogui.size()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

background = pygame.image.load("background.png")
ground = pygame.image.load("ground.png")

background = pygame.transform.scale(background, (WIDTH, HEIGHT))
ground = pygame.transform.scale(ground, (WIDTH+200, HEIGHT/6))

gameState = "start"

scoreFont = pygame.font.SysFont("Arial", 50)
groundScroll = 0
scrollSpeed = 5
score = 0
pipeGap = 400
pipeFreqeuncy = 3500
passPipe = False

lastPipe = pygame.time.get_ticks() - pipeFreqeuncy

class Bird(pygame.sprite.Sprite):
    def __init__(self, x,y):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.images = []
        self.index = 0
        self.counter = 0
        self.velocity = 0
        
        for i in range(3):
            self.images.append(pygame.image.load(f'flappybird{i+1}.png'))
            
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        
    def update(self):
        print(self.velocity)
        if fly:
            self.velocity += 2
            
            if self.velocity > 8:
                self.velocity = 8
                
            if self.rect.y < HEIGHT-HEIGHT/6-40:
                self.rect.y += self.velocity
        
        if not gameOver:
            print(pygame.mouse.get_pressed())
            if pygame.mouse.get_pressed()[0] == 1:
                self.velocity = -10
                
            self.counter += 1
            flapCooldown = 5
            
            if self.counter > flapCooldown:
                self.counter = 0
                self.index += 1
                
                if self.index > 2:
                    self.index = 0
            self.image = self.images[self.index]
            self.image = pygame.transform.rotate(self.images[self.index], self.velocity)
        else:
            self.image = pygame.transform.rotate(self.images[self.index], -90)     
    
class Pipes(pygame.sprite.Sprite):
    def __init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("pipes.png")
        
        self.rect = self.image.get_rect()
        if position == "top":
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y-pipeGap/2]
        if position ==  "bottom":
             self.rect.topleft = [x, y + pipeGap/2]
             
    def update(self):
        self.rect.x -= scrollSpeed
        if self.rect.right < 0:
            self.kill()
                             
birdGroup = pygame.sprite.Group()
flappyBird = Bird(100, HEIGHT/2)
birdGroup.add(flappyBird)

pipesGroup = pygame.sprite.Group()
         
run = True                         

while run:
    if gameState == "start":
        message = "Welcome to the Flappy Bird Game! Click on the screen to start! \n Click on the screen to make the bird fly and pass the pipes without touching them\n To restart click on the screen with your mouse"
        ms = scoreFont.render(message, True, "red")
        screen.blit(ms, (WIDTH/20 - 500, HEIGHT/3))
        pygame.display.update()
    
    if gameState == "play":
        screen.blit(background, (0, 0))
        screen.blit(ground, (groundScroll, HEIGHT-HEIGHT/6))
        pipesGroup.draw(screen)
        score1 = scoreFont.render(str(score), True, "white")
        screen.blit(score1, (50, 50))
        birdGroup.draw(screen)
        birdGroup.update()
        #print(pygame.time.get_ticks())
        
        if flappyBird.rect.bottom > HEIGHT-HEIGHT/6:
            gameOver = True
            fly = False
        
        if pygame.sprite.groupcollide(birdGroup, pipesGroup, False, False) or flappyBird.rect.top < 0:
            gameOver = True    
            fly = False
            
        if len(pipesGroup) > 0:
            print(pipesGroup.sprites)
            if flappyBird.rect.left > pipesGroup.sprites()[0].rect.left and flappyBird.rect.right < pipesGroup.sprites()[0].rect.right and passPipe == False:
                passPipe = True
            if passPipe:
                if flappyBird.rect.left > pipesGroup.sprites()[0].rect.right:
                    score += 1
                    passPipe = False
                
        if not gameOver and fly:
            currentTime = pygame.time.get_ticks()
            print(currentTime)
            if currentTime - lastPipe > pipeFreqeuncy:
                
                pipeHeight = random.randint(-100, 100)
                print(pipeHeight + HEIGHT/2)
                bPipe = Pipes(WIDTH, (HEIGHT/2 + pipeHeight), "bottom")
                tPipe = Pipes(WIDTH, (HEIGHT/2 + pipeHeight), "top")
                pipesGroup.add(bPipe)
                pipesGroup.add(tPipe)
                lastPipe = currentTime
                
            pipesGroup.update()
            groundScroll -= scrollSpeed
            if groundScroll <-100:
                groundScroll = 0
                
        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                run = False
                pygame.quit()
                
            if i.type == pygame.MOUSEBUTTONDOWN and not fly and not gameOver:
                fly = True    
        
        pygame.display.update()