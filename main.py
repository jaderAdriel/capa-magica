import cv2
import numpy as np
import time

class CapaInvisibilidade:

    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        time.sleep(2)

        self.background = None
        # https://www.selecolor.com/en/hsv-color-picker/
        self.lower_red1 = np.array([0, 120, 70])
        self.upper_red1 = np.array([10, 255, 255])

        self.lower_red2 = np.array([170, 120, 70])
        self.upper_red2 = np.array([180, 255, 255])


    def capturar_fundo(self):
        print("Capturando o fundo em 5 segundo... SAIA DA FRENTE!!!")
        time.sleep(5)

        for i in range(30):
            ret, temp_img = self.cap.read()

            if ret:
                self.background = np.flip(temp_img, axis=1)

        if self.background is None:
            print("Não foi possivel captar o fundo")
            return
        
        print("Fundo capturado com sucesso")

    def criar_mascara(self, frame_hsv):
        mascara1 = cv2.inRange(frame_hsv, self.lower_red1, self.upper_red1)
        mascara2 = cv2.inRange(frame_hsv, self.lower_red2, self.upper_red2)

        mask = cv2.bitwise_or(mascara1, mascara2)

        
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5,5), np.uint8))

        mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3,3), np.uint8))

        return mask

    def magica(self, frame, mask):
        mask_inv = cv2.bitwise_not(mask)

        frame_atual_sem_capa = cv2.bitwise_and(frame, frame, mask=mask_inv)

        fundo_capa = cv2.bitwise_and(self.background, self.background, mask=mask)

        resultado = cv2.add(frame_atual_sem_capa, fundo_capa)

        return resultado

    def executar(self):
        print("Começando a mágica")

        if self.background is None:
            self.capturar_fundo()

        print("Começando a mágica")

        while self.cap.isOpened():
            ret, frame = self.cap.read()
            
            if not ret:
                break
            
            frame = np.flip(frame, axis=1)

            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

            mascara = self.criar_mascara(hsv)

            resultado_final = self.magica(frame, mascara)

            cv2.imshow("Resultado final", resultado_final)

            key = cv2.waitKey(10)

            if key == 27: #ESC
                break

        self.cap.release()
        cv2.destroyAllWindows()

def main():
    app = CapaInvisibilidade()
    app.executar()


if __name__ == "__main__":
    main()