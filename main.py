import pygame
import random

pygame.init()

largura_da_janela = 626
altura_da_janela = 417

# Criação da Janela
janela = pygame.display.set_mode([largura_da_janela, altura_da_janela])
pygame.display.set_caption("BOXE")

imagem_menu = pygame.image.load(r"assets\imagem_menu.png")

imagem_fundo = pygame.image.load(r"assets\imagemDeFundo.jpg")

imagem_game_over = pygame.image.load(r"assets\gameover.png")

imagem_vitoria = pygame.image.load(r"assets\imagem_vitoria.png")

# Criação dos Boxeadores
largura_dos_boxeadores = 88
altura_dos_boxeadores = 200

boxeador_jogador = pygame.image.load(r"assets\boxeador_jogador.png")
boxeador_jogador = pygame.transform.scale(boxeador_jogador, (largura_dos_boxeadores, altura_dos_boxeadores))

boxeador_inimigo = pygame.image.load(r"assets\boxeador_inimigo.png")
boxeador_inimigo = pygame.transform.scale(boxeador_inimigo, (largura_dos_boxeadores, altura_dos_boxeadores))

# Vida dos Boxeadores
vida_jogador = 100
vida_inimigo = 100

# Posição X e Y do Jogador
pos_x_boxeador_jogador = 130
pos_y_boxeador_jogador = 200

# Posição X e Y do Inimigo
pos_x_boxeador_inimigo = 406
pos_y_boxeador_inimigo = 200

# Posição X Mínima e Máxima da Janela
pos_x_minima = 0
pos_x_maxima = largura_da_janela - largura_dos_boxeadores

# Velocidade dos Boxeadores
velocidade_do_jogador = 5
velocidade_do_inimigo = 5

# Largura e Altura dos Socos
largura_do_soco = 52
altura_do_soco = 40

# Soco do Jogador
soco_jogador = pygame.image.load(r"assets\socoJogador.png")
soco_jogador = pygame.transform.scale(soco_jogador, (largura_do_soco, altura_do_soco))

contagem_soco_jogador = 0
soco_jogador_liberado = True
soco_jogador_ativo = False
duracao_soco_jogador = 10

# Soco do Inimigo
soco_inimigo = pygame.image.load(r"assets\socoInimigo.png")
soco_inimigo = pygame.transform.scale(soco_inimigo, (largura_do_soco, altura_do_soco))

cooldown_soco_inimigo = 0
contagem_soco_inimigo = 0
soco_inimigo_liberado = False
soco_inimigo_ativo = True
duracao_soco_inimigo = 10

# Sons
def sortear_som_soco():
    global soco_sfx1, soco_sfx2, soco_sfx3, soco_sfx4
    global sorteio_som_soco

    sorteio_som_soco = random.randint(0, 3)

    soco_sfx1 = pygame.mixer.Sound(r"assets\punch_sfx1.mp3")
    soco_sfx2 = pygame.mixer.Sound(r"assets\punch_sfx2.mp3")
    soco_sfx3 = pygame.mixer.Sound(r"assets\punch_sfx3.mp3")
    soco_sfx4 = pygame.mixer.Sound(r"assets\punch_sfx4.mp3")

    match sorteio_som_soco:
        case 0:
            soco_sfx1.play()
        case 1:
            soco_sfx2.play()
        case 2:
            soco_sfx3.play()
        case 3:
            soco_sfx4.play()

gongo = pygame.mixer.Sound(r"assets\gongo.mp3")
menu_sfx = pygame.mixer.Sound(r"assets\menu_sfx.mp3")
plateia_sfx = pygame.mixer.Sound(r"assets\plateia_sfx1.mp3")
plateia_comemorando_sfx = pygame.mixer.Sound(r"assets\plateia_comemorando_sfx.mp3")
plateia_vaiando_sfx = pygame.mixer.Sound(r"assets\plateia_vaiando_sfx.mp3")

# Dano dos Socos
dano_soco_inimigo = 7.5
dano_soco_jogador = 5

# Stamina dos Boxeadores (feita para durar 5 segundos de uso de defesa)
stamina_jogador = 600
stamina_inimigo = 600

largura_defesa = 30
altura_defesa = 131

# Defesa do Jogador
defesa_jogador = pygame.image.load(r"assets\defesaJogador.png")
defesa_jogador = pygame.transform.scale(defesa_jogador, (largura_defesa, altura_defesa))
defesa_jogador_ativada = False

# Defesa do Inimigo
defesa_inimigo = pygame.image.load(r"assets\defesaInimigo.png")
defesa_inimigo = pygame.transform.scale(defesa_inimigo, (30, 131))
defesa_inimigo_ativada = False

# Ações do Inimigo
acao_inimigo = random.randint(0, 1)
movimentacao_inimigo = random.randint(0, 1)

# Execução do Jogo
clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)
contagem_movimentacao = 0

jogando = False
menu = True
loop = True

contador_texto_aperte_enter = 0
contador_texto_aperte_espaco = 0
contador_texto_voltar_menu = 0

gongo_soou = False
plateia_comemorou = False
plateia_vaiou = False

contador_menu_sfx = 0
contador_plateia_sfx = 1

def resetar_jogo():
    global vida_jogador, vida_inimigo
    global pos_x_boxeador_jogador, pos_x_boxeador_inimigo
    global stamina_jogador, stamina_inimigo
    global soco_jogador_ativo, soco_inimigo_ativo
    global soco_jogador_liberado, soco_inimigo_liberado

    vida_jogador = 100
    vida_inimigo = 100

    pos_x_boxeador_jogador = 130
    pos_x_boxeador_inimigo = 406

    stamina_jogador = 600
    stamina_inimigo = 600

    soco_jogador_ativo = False
    soco_inimigo_ativo = False

    soco_jogador_liberado = True
    soco_inimigo_liberado = False

while loop:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                loop = False

    # MENU PRINCIPAL
    if menu:
        if contador_menu_sfx == 0:
            menu_sfx.play(-1)

        if contador_menu_sfx >= 2340: # 2340 = 39 segundos, que é o tamanho do áudio
            contador_menu_sfx = 0
        
        contador_menu_sfx += 1

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_RETURN]:
            menu = False
            jogando = True
            menu_sfx.stop()

        janela.blit(imagem_menu, (0, 0))
        texto_aperte_enter = font.render("APERTE  [ ENTER ]  PARA LUTAR", True, "black")

        contador_texto_aperte_enter += 1
        if contador_texto_aperte_enter <= 30:
            janela.blit(texto_aperte_enter, (125, 160))
        
        if contador_texto_aperte_enter >= 60:
            contador_texto_aperte_enter = 0
        
        clock.tick(60)

    # JOGO RODANDO
    if jogando:
        if gongo_soou == False:
            gongo.play()
            gongo_soou = True
        
        if contador_plateia_sfx == 1:
            plateia_sfx.play()

        if contador_plateia_sfx >= 2100: # 2100 = 35 segundos de áudio
            contador_plateia_sfx = 0

        contador_plateia_sfx += 1

        # Fechar Janela caso aperte QUIT

        teclas = pygame.key.get_pressed()

        #Posição X e Y do Soco do Jogador
        pos_x_soco_jogador = pos_x_boxeador_jogador + 90
        pos_y_soco_jogador = pos_y_boxeador_jogador + 40

        #Posição X e Y do Soco do Inimigo
        pos_x_soco_inimigo = pos_x_boxeador_inimigo - largura_do_soco
        pos_y_soco_inimigo = pos_y_boxeador_inimigo + 40

        # Posição X e Y da Defesa do Jogador
        pos_x_defesa_jogador = pos_x_boxeador_jogador + 85
        pos_y_defesa_jogador = pos_y_boxeador_jogador

        # Posição X e Y da Defesa do Inimigo
        pos_x_defesa_inimigo = pos_x_boxeador_inimigo - 30
        pos_y_defesa_inimigo = pos_y_boxeador_inimigo

        # Barreiras de Colisão
        rect_jogador = pygame.Rect(pos_x_boxeador_jogador, pos_y_boxeador_jogador, largura_dos_boxeadores, altura_dos_boxeadores)
        rect_inimigo = pygame.Rect(pos_x_boxeador_inimigo, pos_y_boxeador_inimigo, largura_dos_boxeadores, altura_dos_boxeadores)

        rect_soco_jogador = pygame.Rect(pos_x_soco_jogador, pos_y_soco_jogador, largura_do_soco, altura_do_soco)
        rect_soco_inimigo = pygame.Rect(pos_x_soco_inimigo, pos_y_soco_inimigo, largura_do_soco, altura_do_soco)

        rect_defesa_jogador = pygame.Rect(pos_x_defesa_jogador, pos_y_defesa_jogador, largura_defesa, altura_defesa)
        rect_defesa_inimigo = pygame.Rect(pos_x_defesa_inimigo, pos_y_defesa_inimigo, largura_defesa, altura_defesa)

        # Empurrar Inimigo com Barreira do Jogador
        if defesa_jogador_ativada:
            if rect_defesa_jogador.colliderect(rect_inimigo):
                pos_x_boxeador_inimigo = pos_x_boxeador_jogador + largura_defesa + largura_dos_boxeadores

            if rect_defesa_jogador.colliderect(rect_defesa_inimigo) and defesa_inimigo_ativada == True:
                pos_x_boxeador_inimigo = pos_x_boxeador_jogador + largura_defesa * 2 + largura_dos_boxeadores
            
            if pos_x_boxeador_inimigo > pos_x_maxima:
                pos_x_boxeador_inimigo = pos_x_maxima

        # Empurrar Jogador com Barreira do Inimigo
        if defesa_inimigo_ativada:
            if rect_defesa_inimigo.colliderect(rect_jogador):
                pos_x_boxeador_jogador = pos_x_boxeador_inimigo - largura_dos_boxeadores - largura_defesa
            
            if rect_defesa_inimigo.colliderect(rect_defesa_jogador) and defesa_jogador_ativada:
                pos_x_boxeador_jogador = pos_x_boxeador_inimigo - largura_dos_boxeadores - largura_defesa * 2
            
            if pos_x_boxeador_jogador < pos_x_minima:
                pos_x_boxeador_jogador = pos_x_minima

        # Janela
        janela.blit(imagem_fundo, (0, 0))

        # Posição dos Boxeadores
        janela.blit(boxeador_jogador, (pos_x_boxeador_jogador, pos_y_boxeador_jogador))
        janela.blit(boxeador_inimigo, (pos_x_boxeador_inimigo, pos_y_boxeador_inimigo))

        # Barra de Vida do Jogador
        pygame.draw.rect(janela, (100, 100, 100), (pos_x_boxeador_jogador, pos_y_boxeador_jogador - 24, largura_dos_boxeadores, 7))
        pygame.draw.rect(janela, (0, 255, 0), (pos_x_boxeador_jogador, pos_y_boxeador_jogador - 24, largura_dos_boxeadores * vida_jogador/100, 7))

        #Barra de Vida do Inimigo
        pygame.draw.rect(janela, (100, 100, 100), (pos_x_boxeador_inimigo, pos_y_boxeador_inimigo - 24, largura_dos_boxeadores, 7))
        pygame.draw.rect(janela, (0, 255, 0), (pos_x_boxeador_inimigo, pos_y_boxeador_inimigo - 24, largura_dos_boxeadores * vida_inimigo/100, 7))

        # Barra de Stamina do Jogador
        pygame.draw.rect(janela, (100,100,100), (pos_x_boxeador_jogador, pos_y_boxeador_jogador - 15, largura_dos_boxeadores, 7))
        pygame.draw.rect(janela, (0,175,255), (pos_x_boxeador_jogador, pos_y_boxeador_jogador - 15, largura_dos_boxeadores * (stamina_jogador/6/100), 7))

        # Barra de Stamina do Inimigo
        pygame.draw.rect(janela, (100,100,100), (pos_x_boxeador_inimigo, pos_y_boxeador_inimigo - 15, largura_dos_boxeadores, 7))
        pygame.draw.rect(janela, (0,175,255), (pos_x_boxeador_inimigo, pos_y_boxeador_inimigo - 15, largura_dos_boxeadores * (stamina_inimigo /6/100), 7))

        # Movimentação do Jogador para a ESQUERDA
        if teclas[pygame.K_LEFT]:
            pos_x_boxeador_jogador -= velocidade_do_jogador

            if (pos_x_boxeador_jogador < pos_x_minima):
                pos_x_boxeador_jogador = pos_x_minima

        # Movimentação do Jogador para a DIREITA
        if teclas[pygame.K_RIGHT]:
            pos_x_boxeador_jogador += velocidade_do_jogador

            if pos_x_boxeador_jogador > pos_x_boxeador_inimigo - largura_dos_boxeadores:
                pos_x_boxeador_jogador = pos_x_boxeador_inimigo - largura_dos_boxeadores

            if pos_x_boxeador_jogador > pos_x_maxima:
                pos_x_boxeador_jogador = pos_x_maxima

        # Movimentação do Inimigo
        contagem_movimentacao += 1

        # Tomadas de Decisão do Inimigo
        if contagem_movimentacao == 15:
            movimentacao_inimigo = random.randint(0, 2)
            
            if stamina_inimigo > 0:
                acao_inimigo = random.randint(0, 3)
            else:
                acao_inimigo = random.randint(0, 2)

            contagem_movimentacao = 0

            if acao_inimigo != 2:
                defesa_inimigo_ativada = False

        # Movimentação do Inimigo para a ESQUERDA
        if movimentacao_inimigo == 0 or movimentacao_inimigo == 1:
            pos_x_boxeador_inimigo -= velocidade_do_inimigo

            if pos_x_boxeador_inimigo < pos_x_boxeador_jogador + largura_dos_boxeadores:
                pos_x_boxeador_inimigo = pos_x_boxeador_jogador + largura_dos_boxeadores

            if (pos_x_boxeador_inimigo < pos_x_minima):
                pos_x_boxeador_inimigo = pos_x_minima

        # Movimentação do Inimigo para a DIREITA
        if movimentacao_inimigo == 2:
            pos_x_boxeador_inimigo += velocidade_do_inimigo

            if (pos_x_boxeador_inimigo > pos_x_maxima):
                pos_x_boxeador_inimigo = pos_x_maxima

        # Cooldown do Soco do Jogador
        if soco_jogador_liberado == False:
            cooldown_soco_jogador += 1
            if cooldown_soco_jogador >= 30:
                soco_jogador_liberado = True

        # Ativação do Soco com tecla K.x
        if teclas[pygame.K_x] and soco_jogador_liberado == True:
            cooldown_soco_jogador = 0
            contagem_soco_jogador = 0
            soco_jogador_liberado = False
            soco_jogador_ativo = True
            duracao_soco_jogador = 10

            # Colisão do Soco do Jogador no Inimigo
            if rect_soco_jogador.colliderect(rect_inimigo):
                if pos_x_boxeador_inimigo < pos_x_maxima:
                    pos_x_boxeador_inimigo += 20
                
                if defesa_inimigo_ativada:
                    vida_inimigo -= dano_soco_jogador / 2
                    
                else:
                    vida_inimigo -= dano_soco_jogador
                
                sortear_som_soco()
                
            if vida_inimigo <= 0:
                jogando = False
                plateia_sfx.stop()

        # Duração do Soco do Jogador na Tela
        if soco_jogador_ativo == True:
            janela.blit(soco_jogador, (pos_x_soco_jogador, pos_y_soco_jogador))

            contagem_soco_jogador += 1

            if contagem_soco_jogador >= duracao_soco_jogador:
                soco_jogador_ativo = False

        defesa_jogador_ativada = False

        # Ativação da Defesa do Jogador com K.z
        if teclas[pygame.K_z] and soco_jogador_ativo == False and stamina_jogador > 0:
                janela.blit(defesa_jogador, (pos_x_defesa_jogador, pos_y_defesa_jogador))
                defesa_jogador_ativada = True
                stamina_jogador -= 1

        # Cooldown do Soco do Inimigo
        if soco_inimigo_liberado == False:
            cooldown_soco_inimigo += 1
            if cooldown_soco_inimigo >= 30:
                soco_inimigo_liberado = True

        # Ativação do Soco do Inimigo
        if (acao_inimigo == 1 or acao_inimigo == 2) and soco_inimigo_liberado == True:
            cooldown_soco_inimigo = 0
            contagem_soco_inimigo = 0
            soco_inimigo_liberado = False
            soco_inimigo_ativo = True
            duracao_soco_inimigo = 10

            # Colisão do Soco do Inimigo no Jogador        
            if rect_soco_inimigo.colliderect(rect_jogador):
                if pos_x_boxeador_jogador > pos_x_minima:
                    pos_x_boxeador_jogador -= 20
                
                if defesa_jogador_ativada:
                    vida_jogador -= dano_soco_inimigo / 2
                else:
                    vida_jogador -= dano_soco_inimigo
                
                sortear_som_soco()

            if vida_jogador <= 0:
                jogando = False
                plateia_sfx.stop()

        # Duração do Soco do Inimigo na Tela
        if soco_inimigo_ativo == True:
            janela.blit(soco_inimigo, (pos_x_soco_inimigo, pos_y_soco_inimigo))

            contagem_soco_inimigo += 1

            if contagem_soco_inimigo >= duracao_soco_inimigo:
                soco_inimigo_ativo = False

        # Ativação da Defesa do Inimigo
        if acao_inimigo == 3 and stamina_inimigo > 0:
            janela.blit(defesa_inimigo, (pos_x_defesa_inimigo, pos_y_defesa_inimigo))
            defesa_inimigo_ativada = True
            stamina_inimigo -= 1
        
        clock.tick(60)

    # Tela de GAME OVER
    if jogando == False and vida_jogador <= 0 and menu == False:
        if plateia_vaiou == False:
            plateia_vaiando_sfx.play()
            plateia_vaiou = True

        janela.blit(imagem_game_over, (0, 0))

        texto_aperte_espaco = font.render("Aperte [ ESPAÇO ] para lutar novamente!", True, "white")

        contador_texto_aperte_espaco += 1
        if contador_texto_aperte_espaco <= 30:
            janela.blit(texto_aperte_espaco, (75, altura_da_janela / 2 + 50))
        
        if contador_texto_aperte_espaco >= 60:
            contador_texto_aperte_espaco = 0

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_SPACE]:
            resetar_jogo()
            jogando = True
            gongo_soou = False
            contador_plateia_sfx = 0
            plateia_vaiou = False
            plateia_vaiando_sfx.stop()
        
        clock.tick(60)
    
    # Tela de VITÓRIA
    if jogando == False and vida_inimigo <= 0 and menu == False:
        if plateia_comemorou == False:
            plateia_comemorando_sfx.play()
            plateia_comemorou = True

        janela.blit(imagem_vitoria, (0, 0))

        teclas = pygame.key.get_pressed()
        
        if teclas[pygame.K_SPACE]:
            resetar_jogo()
            menu = True
            contador_menu_sfx = 0
            plateia_comemorando_sfx.stop()
            plateia_comemorou = False
            contador_plateia_sfx = 0

        contador_texto_voltar_menu += 1
        if contador_texto_voltar_menu <= 30:
            texto_voltar_menu = font.render("Aperte [ ESPAÇO ] para retornar ao Menu", True, "black")
            janela.blit(texto_voltar_menu, (75, altura_da_janela / 2 + 120))
        
        if contador_texto_voltar_menu >= 60:
            contador_texto_voltar_menu = 0
        
        gongo_soou = False
    
        clock.tick(60)

    pygame.display.update()