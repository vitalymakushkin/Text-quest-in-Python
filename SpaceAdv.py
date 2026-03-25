# Space adventure, Python 3.11.0
import pygame

WINDOW_WIDTH = 1230
WINDOW_HEIGHT = 1100

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Космическое приключение")
background_track = pygame.mixer.Sound("music.ogg")
icon = pygame.image.load("icon.ico").convert_alpha()
background = pygame.image.load("Pics/back.jpg").convert_alpha()

IMAGE = [0 for i in range(19)]
IMAGE[0] = pygame.image.load("Pics/sit00.jpg").convert_alpha()
IMAGE[1] = pygame.image.load("Pics/sit01.jpg").convert_alpha()
IMAGE[2] = pygame.image.load("Pics/sit02.jpg").convert_alpha()
IMAGE[3] = pygame.image.load("Pics/sit03.jpg").convert_alpha()
IMAGE[4] = pygame.image.load("Pics/sit04.jpg").convert_alpha()
IMAGE[5] = pygame.image.load("Pics/sit05.jpg").convert_alpha()
IMAGE[6] = pygame.image.load("Pics/sit06.jpg").convert_alpha()
IMAGE[7] = pygame.image.load("Pics/sit07.jpg").convert_alpha()
IMAGE[8] = pygame.image.load("Pics/sit08.jpg").convert_alpha()
IMAGE[9] = pygame.image.load("Pics/sit09.jpg").convert_alpha()
IMAGE[10] = pygame.image.load("Pics/sit10.jpg").convert_alpha()
IMAGE[11] = pygame.image.load("Pics/sit11.jpg").convert_alpha()
IMAGE[12] = pygame.image.load("Pics/sit12.jpg").convert_alpha()
IMAGE[13] = pygame.image.load("Pics/sit13.jpg").convert_alpha()
IMAGE[14] = pygame.image.load("Pics/sit14.jpg").convert_alpha()
IMAGE[15] = pygame.image.load("Pics/sit15.jpg").convert_alpha()
IMAGE[16] = pygame.image.load("Pics/sit16.jpg").convert_alpha()
IMAGE[17] = pygame.image.load("Pics/sit17.jpg").convert_alpha()
IMAGE[18] = pygame.image.load("Pics/sit18.jpg").convert_alpha()

font = pygame.font.SysFont('Tahoma', 24)
pygame.display.set_icon(icon)

start_game = 0
situation = 0
skill = 0
money = 1000
x = 0
y = 0
game_over = 0
in_rectangle = 0

top_y = 650
top_x = 40
text_height = 30

var1_left = top_x
var1_top = top_y + 5 * text_height
var1_right = top_x + 500
var1_bottom = top_y + 6 * text_height

var2_left = top_x
var2_top = top_y + 6 * text_height
var2_right = top_x + 500
var2_bottom = top_y + 7 * text_height

var3_left = top_x
var3_top = top_y + 7 * text_height
var3_right = top_x + 500
var3_bottom = top_y + 8 * text_height

var4_left = top_x
var4_top = top_y + 8 * text_height
var4_right = top_x + 500
var4_bottom = top_y + 9 * text_height
        
def SET_TEXT():
    # Здесь переменной strr присваиваются значения в зависимости от ситуации
    # strr = 0 - выводятся все варианты действий до звездочки
    # strr = 1 - выводится только первый вариант
    # strr = 2 - выводится только второй вариант
    # strr = 3 - выводится первый вариант, обозначенный зеленым цветом
    # strr = 4 - выводится первый вариант, обозначенный красным цветом

    if situation == 0:
        strr = 0
        
    if situation == 1:
        strr = 0
     
    if situation == 2:
        if skill == 3:
            strr = 1
        if skill != 3:
            strr = 2
    
    if situation == 3:
        if skill == 2:
            strr = 1
        if skill != 2:
            strr = 2

    if situation == 4:
        if skill == 1:
            strr = 1
        if skill != 1:
            strr = 2

    if situation == 5:
        if money == 2000:
            strr = 1
        if money != 2000:
            strr = 2

    if situation == 6:
        strr = 0

    if situation == 7:
        strr = 0
        
    if situation == 8:
        strr = 0
        
    if situation == 9:
        strr = 3
        
    if situation == 10:
        strr = 0

    if situation == 11:
        strr = 0

    if situation == 12:
        strr = 3

    if situation == 13:
        strr = 4
        
    if situation == 14:
        strr = 4
        
    if situation == 15:
        strr = 0
        
    if situation == 16:
        strr = 4
        
    if situation == 17:
        strr = 3
        
    if situation == 18:
        strr = 3

    # Открываем файл ситуаций
    txt = open("situations.txt", "r", encoding='utf-8')

    # Просматриваем файл до нужной ситуации
    while True:
        line = txt.readline()
        if line[0] == '*':
            if line[1] == str(int(situation / 10)) and line[2] == str(int(situation % 10)):
                break
            if line[1] == 'e' and line[2] == 'n':
                break
            
    # Пишем текст ситуации
    i = 0
    while True:
        line = txt.readline()
        if line[0] == '*':
            break
        line1 = line.rstrip()
        text1 = font.render(line1, True, YELLOW)
        window.blit(text1, (20, 20 + i * text_height))
        i = i + 1

    # Пишем варианты действий
    text1 = font.render('Ваши действия:', True, YELLOW)
    window.blit(text1, (top_x, top_y + 4 * text_height))
    
    i = 0
    if strr == 0:
        while True:
            line = txt.readline()
            if line[0] == '*':
                break
            line1 = line.rstrip()
            if i == 0 and in_rectangle != 1:
                text1 = font.render(line1, True, CYAN)
            if i == 0 and in_rectangle == 1:
                text1 = font.render(line1, True, WHITE)
            if i == 1 and in_rectangle != 2:
                text1 = font.render(line1, True, CYAN)
            if i == 1 and in_rectangle == 2:
                text1 = font.render(line1, True, WHITE)
            if i == 2 and in_rectangle != 3:
                text1 = font.render(line1, True, CYAN)
            if i == 2 and in_rectangle == 3:
                text1 = font.render(line1, True, WHITE)
            if i == 3 and in_rectangle != 4:
                text1 = font.render(line1, True, CYAN)
            if i == 3 and in_rectangle == 4:
                text1 = font.render(line1, True, WHITE)
            window.blit(text1, (var1_left, var1_top + i * text_height))
            i = i + 1

    if strr == 1:
        line = txt.readline()
        line1 = line.rstrip()
        if i == 0 and in_rectangle != 1:
            text1 = font.render(line1, True, CYAN)
    
    if strr == 2:
        line = txt.readline()
        line = txt.readline()
        line1 = line.rstrip()
        if i == 0 and in_rectangle != 1:
            text1 = font.render(line1, True, CYAN)

    if strr == 3:
        line = txt.readline()
        line1 = line.rstrip()
        if i == 0 and in_rectangle != 1:
            text1 = font.render(line1, True, GREEN)

    if strr == 4:
        line = txt.readline()
        line1 = line.rstrip()
        if i == 0 and in_rectangle != 1:
            text1 = font.render(line1, True, RED)

    if strr == 1 or strr == 2 or strr == 3 or strr == 4:
        if i == 0 and in_rectangle == 1:
            text1 = font.render(line1, True, WHITE)
        window.blit(text1, (var1_left, var1_top + i * text_height))
        
    txt.close()

    # Отобразим навык персонажа и его деньги
    text1 = font.render('Ваш навык:', True, YELLOW)
    window.blit(text1, (top_x, top_y))
    if skill == 1:
        text1 = font.render('Силач', True, CYAN)
        window.blit(text1, (top_x, top_y + text_height))
    if skill == 2:
        text1 = font.render('Умник', True, CYAN)
        window.blit(text1, (top_x, top_y + text_height))
    if skill == 3:
        text1 = font.render('Романтик', True, CYAN)
        window.blit(text1, (top_x, top_y + text_height))

    text1 = font.render('Ваши деньги:', True, YELLOW)
    window.blit(text1, (top_x, top_y + 2 * text_height))
    text1 = font.render(str(money), True, CYAN)
    window.blit(text1, (top_x, top_y + 3 * text_height))
    
def CLICK1():
    global situation, money, skill, game_over
    finish = 0

    if situation == 0 and finish == 0:
        skill = 1
        situation = 1
        finish = 1
        
    if situation == 1 and finish == 0:
        situation = 2
        finish = 1

    if situation == 2 and skill == 3 and finish == 0:
        situation = 6
        finish = 1    
        
    if situation == 2 and skill != 3 and finish == 0:
        situation = 5
        finish = 1
        
    if situation == 3 and skill == 2 and finish == 0:
        situation = 7
        finish = 1    
        
    if situation == 3 and skill != 2 and finish == 0:
        situation = 5
        finish = 1
        
    if situation == 4 and skill == 1 and finish == 0:
        situation = 8
        money = 2000
        finish = 1    
        
    if situation == 4 and skill != 1 and finish == 0:
        situation = 5
        finish = 1
        
    if situation == 5 and money == 2000 and finish == 0:
        situation = 9
        money = 0
        finish = 1

    if situation == 5 and money != 2000 and finish == 0:
        situation = 10
        finish = 1
        
    if situation == 6 and finish == 0:
        situation = 11
        finish = 1
        
    if situation == 7 and finish == 0:
        situation = 12
        finish = 1
        
    if situation == 8 and finish == 0:
        situation = 14
        finish = 1
        
    if situation == 9 and finish == 0:
        game_over = 1
        
    if situation == 10 and finish == 0:
        situation = 16
        finish = 1
        
    if situation == 11 and finish == 0:
        situation = 18
        finish = 1
        
    if situation == 12 and finish == 0:
        game_over = 1
        
    if situation == 13 and finish == 0:
        game_over = 1
        
    if situation == 14 and finish == 0:
        game_over = 1
        
    if situation == 15 and finish == 0:
        situation = 5
        finish = 1
        
    if situation == 16 and finish == 0:
        game_over = 1
        
    if situation == 17 and finish == 0:
        game_over = 1
        
    if situation == 18 and finish == 0:
        game_over = 1

    pygame.display.update()
    
def CLICK2():
    global situation, money, skill
    finish = 0

    if situation == 0 and finish == 0:
        skill = 2
        situation = 1
        finish = 1
        
    if situation == 1 and finish == 0:
        situation = 3
        finish = 1
        
    if situation == 7 and finish == 0:
        situation = 13
        finish = 1
        
    if situation == 8 and finish == 0:
        situation = 15
        finish = 1
        
    if situation == 10 and finish == 0:
        situation = 17
        money = 0
        finish = 1

    pygame.display.update()
    
def CLICK3():
    global situation, skill
    finish = 0

    if situation == 0 and finish == 0:
        skill = 3
        situation = 1
        finish = 1
        
    if situation == 1 and finish == 0:
        situation = 4
        finish = 1
        
    if situation == 7 and finish == 0:
        situation = 13
        finish = 1

    pygame.display.update()
    
def CLICK4():
    global situation
    finish = 0
    
    if situation == 1 and finish == 0:
        situation = 5
        finish = 1
        
    if situation == 7 and finish == 0:
        situation = 13
        finish = 1

    pygame.display.update()
                
def main():
    global start_game, x, y, in_rectangle
    
    clock = pygame.time.Clock()
    run = True
    
    if start_game == 0:       
        background_track.play(-1)
        start_game = 1

    while run:
        window.blit(background, (0, 0))
        pygame.draw.rect(window, YELLOW, (723, top_y - 2, 404, 404))
        window.blit(IMAGE[situation], (725, top_y))
    
        SET_TEXT()
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:                    
                if event.key == pygame.K_ESCAPE:
                    run = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    x = event.pos[0]
                    y = event.pos[1]
                if x > var1_left and x < var1_right and y > var1_top and y < var1_bottom:
                    CLICK1()
                if x > var2_left and x < var2_right and y > var2_top and y < var2_bottom:
                    CLICK2()
                if x > var3_left and x < var3_right and y > var3_top and y < var3_bottom:
                    CLICK3()
                if x > var4_left and x < var4_right and y > var4_top and y < var4_bottom:
                    CLICK4()
                    
            elif event.type == pygame.MOUSEMOTION:
                in_rectangle = 0
                x = event.pos[0]
                y = event.pos[1]
                if x > var1_left and x < var1_right and y > var1_top and y < var1_bottom:
                    in_rectangle = 1
                if x > var2_left and x < var2_right and y > var2_top and y < var2_bottom:
                    in_rectangle = 2
                if x > var3_left and x < var3_right and y > var3_top and y < var3_bottom:
                    in_rectangle = 3
                if x > var4_left and x < var4_right and y > var4_top and y < var4_bottom:
                    in_rectangle = 4
                    
        clock.tick(50)
        if game_over == 1:
            run = False
            
    pygame.quit()

if __name__ == "__main__":
    main()
