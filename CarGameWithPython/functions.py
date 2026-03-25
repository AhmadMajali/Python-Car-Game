import pygame

def print_Cur_Time(win, Time):
    CTfont = pygame.font.SysFont('Arial', 21, True, False)
    CTime = CTfont.render(f'Driving Time : {Time}', True, (50, 200, 255))
    win.blit(CTime, (10, 20))

def print_Score(win, score):
    Sfont = pygame.font.SysFont('Arial', 21, True, False)
    ScoreText = Sfont.render(f'Score: {score}', True, (255, 255, 255))
    win.blit(ScoreText, (10, 50))

def print_End_text(win, Time):
    ETfont = pygame.font.SysFont('Times New Roman', 38, True, False)
    TSfont = pygame.font.SysFont('Arial', 23, True, False)

    EndText = ETfont.render('Game Over! ', True, (255, 0, 0))
    TimeS = TSfont.render(f'Driven Time : {Time}', True, (255, 200, 0))
    win.blit(EndText, (50, 140))
    win.blit(TimeS, (65, 180))
