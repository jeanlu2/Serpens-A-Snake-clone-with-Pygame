import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
FPS = 60
BACKGROUND_COLOR = "CYAN"

INITIAL_BODY_SIZE = 5 #head inclusive 
SNAKE_SIZE = SCREEN_WIDTH*0.05 #same width as height
SNAKE_COLOR = 'GREEN'
INITIAL_POSX = SCREEN_WIDTH*0.5
INITIAL_POSY = SCREEN_HEIGHT*0.5

INITIAL_DIFFICULTY = 5
FONT_SIZE = SCREEN_HEIGHT*0.10
DIFFICULTY_INCREASE_RATE = 0.5

SCORE_REC_HEIGHT = SCREEN_HEIGHT*0.10

class MyScreen:
    def __init__(self):
        self.scoreRec = pygame.Rect(0, SCREEN_HEIGHT - SCORE_REC_HEIGHT, SCREEN_WIDTH, SCORE_REC_HEIGHT)

        self.screenBounds = [pygame.Rect(-1, 0, 1, self.scoreRec.top), pygame.Rect(SCREEN_WIDTH + 1, 0, 1, self.scoreRec.top),
                             pygame.Rect(0, -1, SCREEN_WIDTH, 1), pygame.Rect(0, self.scoreRec.top + 1, SCREEN_WIDTH, 1)]
        
        self.gameOver = False
        self.text = None

        self.fruitPos = [0, 0]
        self.score = 0
        self.generateStart = True

    def checkGameOver(self, snake):
        if snake[0].collidelist(self.screenBounds) != -1:
            self.gameOver = True
            return True

        for i in range(1, len(snake)):
            if snake[0].colliderect(snake[i]):
                self.gameOver = True
                return True
            
        return False

    def printGameOver(self, screen, font):

        self.text = font.render("Game Over! \n Press 'SPACE' to restart ", True, "WHITE")
        pygame.draw.rect(screen, "GRAY", (SCREEN_WIDTH*0.20, SCREEN_HEIGHT*0.20, SCREEN_WIDTH*0.60, SCREEN_HEIGHT*0.60))
        screen.blit(self.text, (SCREEN_WIDTH*0.35, SCREEN_HEIGHT*0.45))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 2
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return 1
        return 0

    def generateFruit(self, screen, snake):    

        if self.generateStart:
            self.generateStart = False
            snake.difficulty += DIFFICULTY_INCREASE_RATE

            self.fruitPos = [random.randint(0, SCREEN_WIDTH - int(SNAKE_SIZE) - 1), random.randint(0, self.scoreRec.top - int(SNAKE_SIZE) - 1)]
            for i in range(len(snake.body)):
                if self.fruitPos[0] == snake.body[i].left and self.fruitPos[1] == snake.body[i].top:
                    while self.fruitPos == snake.body[i].lefttop:
                        self.fruitPos = [random.randint(0, SCREEN_WIDTH - 2), random.randint(0, self.scoreRec.top - 2)]
        
        tempRec = pygame.Rect(self.fruitPos[0], self.fruitPos[1], SNAKE_SIZE, SNAKE_SIZE)

        if (tempRec.colliderect(snake.body[0])):
            self.generateStart = True
            snake.bodySize += 1
            self.score += 1
            snake.growSnake()

        pygame.draw.rect(screen, "PINK", tempRec)
        pygame.draw.rect(screen, "BLACK", tempRec, 2) 

    def drawScore(self, screen, font):
        self.text = font.render(f"Score {self.score} ", True, "WHITE")
        pygame.draw.rect(screen, "GRAY", self.scoreRec)
        screen.blit(self.text, (SCREEN_WIDTH*0.45, SCREEN_HEIGHT*0.90))


    
class Snake:
    def __init__(self):
        self.newPos = [INITIAL_POSX, INITIAL_POSY]
        self.prevPos = [INITIAL_POSX, INITIAL_POSY]

        self.body = []        
        
        self.lastPressedKey = 'd'
        self.bodySize = INITIAL_BODY_SIZE

        self.time = 0
        self.difficulty = INITIAL_DIFFICULTY

        for i in range(self.bodySize):
            self.body.insert(i, pygame.Rect(INITIAL_POSX - i*SNAKE_SIZE, INITIAL_POSY, SNAKE_SIZE, SNAKE_SIZE))  

    def moveSnake(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    if self.lastPressedKey != 's':
                       self.lastPressedKey = 'w'

                elif event.key == pygame.K_a:
                    if self.lastPressedKey != 'd':
                        self.lastPressedKey = 'a' 

                elif event.key == pygame.K_s:
                    if self.lastPressedKey != 'w':
                        self.lastPressedKey = 's'

                elif event.key == pygame.K_d:
                    if self.lastPressedKey != 'a':
                        self.lastPressedKey = 'd'

        return True

    def drawSnake(self, screen):
        i = 0
        while (i < self.bodySize):

            pygame.draw.rect(screen, SNAKE_COLOR, self.body[i])
            pygame.draw.rect(screen, "BLACK", self.body[i], 2) 
            i += 1

    def updateSnake(self):
        self.time += 1

        if self.time < (FPS / self.difficulty):
            return
        else:
            self.time = 0

        i = 0
        self.newPos[0] = self.body[0].left
        self.newPos[1] = self.body[0].top

        #update new pos just for the head [0]
        match self.lastPressedKey:
            case 'w':
                self.newPos[1] -= SNAKE_SIZE
            case 'a':
                self.newPos[0] -= SNAKE_SIZE
            case 's':
                self.newPos[1] += SNAKE_SIZE
            case _:
                self.newPos[0] += SNAKE_SIZE

        while (i < self.bodySize):
            #save last position
            self.prevPos[0] = self.body[i].left
            self.prevPos[1] = self.body[i].top

            #update position
            self.body[i].left = self.newPos[0]
            self.body[i].top = self.newPos[1]

            #takeover
            self.newPos[0] = self.prevPos[0]
            self.newPos[1] = self.prevPos[1]

            i += 1

    def growSnake(self):
        newRec = self.body[-1].copy()

        match self.lastPressedKey:
            case 'w':
                newRec.top += SNAKE_SIZE
            case 'a':
                newRec.left += SNAKE_SIZE
            case 's':
                newRec.top -= SNAKE_SIZE
            case _:
                newRec.left -= SNAKE_SIZE

        self.body.append(newRec)


def main():
    pygame.init()
    pygame.font.init()

    myScreen = MyScreen()
    snake = Snake()
  
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    font = pygame.font.Font(None, int(FONT_SIZE))

    clock = pygame.time.Clock()

    pygame.display.set_caption("Serpens")

    running = True
    while running:

        screen.fill(BACKGROUND_COLOR)

        if (myScreen.gameOver):
            result = myScreen.printGameOver(screen, font)

            if (result == 1):
                myScreen = MyScreen()
                snake = Snake()
            elif (result == 2):
                running = False

        else:
            running = snake.moveSnake()

            myScreen.drawScore(screen, font)
            
            snake.updateSnake()
            
            myScreen.generateFruit(screen, snake)

            myScreen.checkGameOver(snake.body)

            snake.drawSnake(screen)


        pygame.display.flip()       
        clock.tick(FPS)

    pygame.quit()

main()