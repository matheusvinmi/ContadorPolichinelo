import cv2
from cvzone.HandTrackingModule import HandDetector

camera = cv2.VideoCapture(0) 
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

detector = HandDetector(detectionCon=0.8, maxHands=1)
desenho = []
cor = (0,0,255)

while True:
    successo, img = camera.read()
    if not successo:
        break

    # Inverte a imagem horizontalmente 
    img = cv2.flip(img, 1)

    # findHands retorna (lista_de_maos, imagem)
    maos, img = detector.findHands(img, draw=True)
    
    if maos:
        hand = maos[0] # Pega a primeira mão detectada e seu tipo (esquerda/direita)
        lmList = hand['lmList'] 
        fingers = detector.fingersUp(hand) #  funcretorna lista de dedos
        
        x, y = lmList[8][0], lmList[8][1]

        if fingers == [0, 1, 0, 0, 0]: #Qual dedo deve ser levantado para desenhar
            cv2.circle(img, (x, y), 10, cor, cv2.FILLED)
            desenho.append((x, y))
        
        # Isso evita que o programa ligue o traço de onde você parou até onde começou de novo
        else:
            desenho.append((0, 0))

        # 5 dedos levantados (Todos os dedos levantados) limpa a tela
        if fingers == [1, 1, 1, 1, 1]:
            desenho = []

    for i in range(1, len(desenho)):
        # Se o ponto atual ou o anterior for o marcador (0,0), não desenha linha
        if desenho[i-1] == (0, 0) or desenho[i] == (0, 0):
            continue
        
        # Desenha uma linha entre o ponto anterior e o atual para um traço
        cv2.line(img, desenho[i-1], desenho[i], cor, 15)

    cv2.imshow("Lousa Digital", img)
    
    key = cv2.waitKey(1)
    if key == ord('q') or key == 27: # 27 é a tecla ESC
        break

camera.release()
cv2.destroyAllWindows()