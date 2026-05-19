import cv2
import math
from cvzone.PoseModule import PoseDetector

camera = cv2.VideoCapture(0) 
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)


detector = PoseDetector() # PoseDetector é o recurso do midipip para reconhecer a pose

contador = 0
estagio = "baixo"  # alto ou baixo

while True:
    sucesso, img = camera.read()
    if not sucesso:
        break

    img = cv2.flip(img, 1)

    # Encontra a pose no frame
    img = detector.findPose(img, draw=True)

    # Extrai a lista de pontos (lmList)
    lmList, bboxInfo = detector.findPosition(img, draw=False)
    
    if lmList:
        # Eixo y 
        y_pulso_esquerdo = lmList[15][1]
        y_pulso_direito = lmList[16][1]
        y_ombro_esquerdo = lmList[11][1]
        y_ombro_direito = lmList[12][1]

        # Eixo x
        x_ombro_esquerdo = lmList[11][0]
        x_ombro_direito = lmList[12][0]
        x_tornozelo_esquerdo = lmList[27][0]
        x_tornozelo_right = lmList[28][0]

        # Calcula a largura atual dos ombros na tela
        largura_ombros = abs(x_ombro_esquerdo - x_ombro_direito)
        
        # Calcula a distância atual entre os tornozelos
        distancia_tornozelos = abs(x_tornozelo_esquerdo - x_tornozelo_right)

        # Braços acima dos ombros E pernas abertas (distância maior que a dos ombros)
        bracos_no_alto = y_pulso_esquerdo < y_ombro_esquerdo and y_pulso_direito < y_ombro_direito
        pernas_abertas = distancia_tornozelos > (largura_ombros * 1.2) # 20% mais largo que os ombros

        # Braços abaixo dos ombros e pernas fechadas (distância menor ou igual à dos ombros)
        bracos_em_baixo = y_pulso_esquerdo > y_ombro_esquerdo and y_pulso_direito > y_ombro_direito
        pernas_fechadas = distancia_tornozelos < (largura_ombros * 1.1)

        # --- Lógica para o contador ---
        if bracos_no_alto and pernas_abertas:
            if estagio == "baixo":
                estagio = "alto"
                
        if bracos_em_baixo and pernas_fechadas:
            if estagio == "alto":
                estagio = "baixo"
                contador += 1
                print(f"Polichinelos: {contador}")

    # Tela
    # Desenha um retângulo para o fundo do contador
    cv2.rectangle(img, (50, 50), (250, 180), (0, 0, 255), cv2.FILLED)

    # Exibe o número de repetições
    cv2.putText(img, str(contador), (90, 150), cv2.FONT_HERSHEY_SIMPLEX, 3, (255, 255, 255), 5)
    
    # Exibe o status atual para debug
    cv2.putText(img, f"Status: {estagio.upper()}", (50, 220), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Contador de Polichinelos", img)
    
    key = cv2.waitKey(1)

    if key == ord('r') or key == ord('R'):
        contador = 0
        estagio = "baixo"
        print("Contador reiniciado!")
      
    elif key == ord('q') or key == 27:
        break

camera.release()
cv2.destroyAllWindows()