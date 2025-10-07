import pygame
import math
from datetime import datetime


pygame.init()
screen = pygame.display.set_mode((640, 480))

center = (320, 240)   # midten af uret
radius = 200         # radius på cirklen

running = True #styrer om programmet kører eller ej
clock = pygame.time.Clock()  # styrer FPS (frames per second)

while running: # hvis running er true, kør programmet
    for event in pygame.event.get(): # henter alle bruger- og system-events (tastatur, mus, luk-vindue osv.)
        if event.type == pygame.QUIT: # hvis brugeren klikker på luk-vindue knappen
            running = False # sæt running til false, så programmet stopper

    # Baggrundsfarven
    screen.fill((10, 40, 50)) 

    # Tegner den store cirkel
    pygame.draw.circle(screen, (0, 150, 70), center, radius, 0)

    # Tegner de der 12 streger som der er rundt om i uret
    for i in range(12): # 12 streger
        angle = math.radians(i * 30) # 360/12 = 30 grader mellem hver streg
        start_x = center[0] + (radius - 10) * math.cos(angle) # beregner startpunktet for stregen, som ligger 10 pixels indenfor cirklens kant (radius - 10)
        start_y = center[1] + (radius - 10) * math.sin(angle) # center[0] og center[1] flytter koordinaterne, så midten af cirklen er i centrum af skærmen
        end_x = center[0] + radius * math.cos(angle) # beregner slutpunktet for stregen, som ligger lige på cirklens kant (radius)
        end_y = center[1] + radius * math.sin(angle) # center[0] og center[1] flytter koordinaterne, så midten af cirklen er i centrum af skærmen
        pygame.draw.line(screen, (255, 255, 255), (start_x, start_y), (end_x, end_y), 3) # tegner en hvid linje fra start til end punkt, 3 er tykkelsen på linjen

         # Tegner tal ved hver timeposition
    font = pygame.font.SysFont("serif", 22, bold=True)
    for i in range(1, 13):
        angle = math.radians(i * 30 - 90)
        num_x = center[0] + (radius - 40) * math.cos(angle)
        num_y = center[1] + (radius - 40) * math.sin(angle)
        text = font.render(str(i), True, (255, 215, 0))  
        text_rect = text.get_rect(center=(num_x, num_y))
        screen.blit(text, text_rect)

    # Henter den lokale tid
    now = datetime.now() #giver den nuværende lokale tid
    hour = now.hour # laver tiden i 12 timers format
    minute = now.minute # henter minutter
    second = now.second # henter sekunder

    # Beregn vinkler (starter kl 12 = -90 grader)
    second_angle = math.radians(second * 6 - 90)   # 360grader / 60 sek - -90 grader laver startpunktet til så den peger opad - math.radians = konverterer grader til radianer
    minute_angle = math.radians(minute * 6 - 90 + second * 0.1)  # 360grader / 60 min - 0.1 gør at minutviseren bevæger sig liiiidt for hvert sekund der går - (fordi 1 minut = 6grader, og 1 sekund = 1/60 minut = 0.1grader).
    hour_angle = math.radians(hour * 30 - 90 + minute * 0.5) # 360grader / 12 timer = 30grader - 0.5 gør at timeviseren bevæger sig liiiidt for hvert minut der går (fordi 1 time = 30grader, og 1 minut = 1/60 time = 0.5grader).

    # Tegner timeviseren
    hour_x = center[0] + (radius * 0.5) * math.cos(hour_angle) # 0.5 gør at viseren kun er halvt så lang som radius
    hour_y = center[1] + (radius * 0.5) * math.sin(hour_angle) 
    pygame.draw.line(screen, (200, 200, 200), center, (hour_x, hour_y), 6) 

    # Tegner minutviseren
    min_x = center[0] + (radius * 0.75) * math.cos(minute_angle) # 0.75 gør at viseren er 3/4 så lang som radius
    min_y = center[1] + (radius * 0.75) * math.sin(minute_angle)
    pygame.draw.line(screen, (240, 240, 240), center, (min_x, min_y), 4)

    # Tegner sekundviser 
    sec_x = center[0] + (radius * 0.9) * math.cos(second_angle) # 0.9 gør at viseren er næsten lige så lang som radius
    sec_y = center[1] + (radius * 0.9) * math.sin(second_angle)
    pygame.draw.line(screen, (0, 200, 100), center, (sec_x, sec_y), 2)

    # Tegner midtercirkel
    pygame.draw.circle(screen, (180, 180, 180), center, 12)

        # Tilføj tekst (ROLEX)
    font = pygame.font.SysFont("serif", 40, bold=True)   # vælger skrifttype, størrelse og gørr den fed
    text = font.render("ROLEX", True, (200, 180, 50))    # guld farve
    text_rect = text.get_rect(center=(center[0], center[1] - 100))  # placeret lidt over midten

    screen.blit(text, text_rect) # tegner teksten på skærmen

    pygame.draw.circle(screen, (0, 0, 0), center, 14)
    pygame.draw.circle(screen, (212, 175, 55), center, 10)    


    #henter datoen
    today = datetime.now().strftime("%d-%m-%Y")
    rect_width, rect_height = 90, 32
    rect_x = center[0] - rect_width // 2
    rect_y = center[1] + 50
    pygame.draw.rect(screen, (18, 122, 46), (rect_x, rect_y, rect_width, rect_height), border_radius=6)
    font = pygame.font.SysFont("serif", 16, bold=True)
    date_text = font.render(today, True, (200, 180, 50))
    text_rect = date_text.get_rect(center=(rect_x + rect_width // 2, rect_y + rect_height // 2))

    screen.blit(date_text, text_rect)

    # Opdaterer skærmen
    pygame.display.flip() 
    clock.tick(60)  # 60 FPS

pygame.quit()
