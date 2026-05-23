import pygame

pygame.init()

ventana = pygame.display.set_mode((553,658))


pygame.display.set_caption("Mi primer juego")

fondo = pygame.image.load('imagenes/fondo.png')

circulo = pygame.image.load('imagenes/o.png')
equis = pygame.image.load('imagenes/x.png')
ganadorO = pygame.image.load('imagenes/ganadorO.png')
ganadorX = pygame.image.load('imagenes/ganadorX.png')
juegoF = pygame.image.load('imagenes/juegoFinalizado.png')
diagonalI = pygame.image.load('imagenes/diagonalI.png')
horizontal = pygame.image.load('imagenes/horizontal.png')
vertical = pygame.image.load('imagenes/vertical.png')
diagonalD = pygame.image.load('imagenes/diagonalD.png')

fondo = pygame.transform.scale(fondo, (553,658))
circulo = pygame.transform.scale(circulo, (98,130))
equis = pygame.transform.scale(equis, (98,130))
ganadorO = pygame.transform.scale(ganadorO, (300,145))
ganadorX = pygame.transform.scale(ganadorX, (300,145))
juegoF = pygame.transform.scale(juegoF, (300,145))
diagonalI = pygame.transform.scale(diagonalI, (350,420))
horizontal = pygame.transform.scale(horizontal, (350,100))
vertical = pygame.transform.scale(vertical, (130,394))
diagonalD = pygame.transform.scale(diagonalD, (420,350))
coordenadas = [[(130,133),(228,133),(326,133)],
               [(130,263),(228,263),(326,263)],
               [(130,393),(228,393),(326,393)]]

jugadas = [['','',''],
           ['','',''],
           ['','','']]

turno = 'X'
game_over = False
reloj = pygame.time.Clock()
def graficarJugadas():
    ventana.blit(fondo,(0,0))
    for fila in range(3):
        for columna in range(3):
            if jugadas[fila][columna] =='X':
                escribirX(fila,columna)
            elif jugadas[fila][columna] == 'O':
                escribirO(fila,columna)
                
def escribirX(fila,columna):
    ventana.blit(equis, coordenadas[fila][columna])
    
def escribirO(fila,columna):
    ventana.blit(circulo, coordenadas[fila][columna])
    
def ganador():
    for i in range(3):
        if jugadas[i][0] == jugadas[i][1] == jugadas[i][2] != '':
            if i ==0:
                ventana.blit(horizontal, (104,174))
                print("Si se ejecuto2")
                pygame.display.update()
            if i==1:
                ventana.blit(horizontal, (104,304))
                print("Si se ejecuto3")
                pygame.display.update()
            if i==2:
                ventana.blit(horizontal, (104,434))
                print("Si se ejecuto4")
                pygame.display.update()
                
            return True
        
        if jugadas[0][i]== jugadas[1][i] == jugadas[2][i] != '':
            if i ==0:
                ventana.blit(vertical, (149,129))
                print("Si se ejecuto2")
                pygame.display.update()
            if i==1:
                ventana.blit(vertical, (247,129))
                print("Si se ejecuto3")
                pygame.display.update()
            if i==2:
                ventana.blit(vertical, (345,129))
                print("Si se ejecuto4")
                pygame.display.update()
                
            
            return True
        
    if jugadas[0][0] == jugadas[1][1] == jugadas[2][2] != '':
        ventana.blit(diagonalI, (100,111))
        print("Si se ejecuto1")
        pygame.display.update()
        
        return True
    
    if jugadas[0][2] == jugadas[1][1] == jugadas[2][0] != '':
        ventana.blit(diagonalD, (96,145))
        print("Si se ejecuto1")
        pygame.display.update()
        return True
    
    return False

while not game_over:
    
    reloj.tick(30)
    
    for eventos in pygame.event.get():
        
        if eventos.type == pygame.QUIT:
            game_over = True
            
        elif eventos.type == pygame.MOUSEBUTTONDOWN:
            mouseX, mouseY = eventos.pos
            
            if (mouseX >= 130 and mouseX < 424) and (mouseY  >= 133 and mouseY < 523):
                
                columna = (mouseX - 130) // 98
                fila = (mouseY - 133) //130
                print(mouseX,mouseY)
                
                if jugadas[fila][columna] == "":
                    jugadas[fila][columna] = turno
                    graficarJugadas()
                    fin = ganador()
                    
                    if fin:
                        
                        if turno=='X':
                            
                            ventana.blit(juegoF,(115,5))
                            ventana.blit(ganadorX, (125,510))
                            pygame.display.update()
                            pygame.time.delay(7000)
                            
                        if turno=='O':
                            
                            ventana.blit(juegoF, (115,5))
                            ventana.blit(ganadorO, (125,510))
                            pygame.display.update()
                            pygame.time.delay(7000)
                            
                        print("El jugador ", turno, "ha ganado")
                        game_over = True
                        pygame.display.update()
                        
                    turno = 'O' if turno == 'X' else 'X'
                    
    graficarJugadas()
    
    pygame.display.update()
    
pygame.quit
    
    