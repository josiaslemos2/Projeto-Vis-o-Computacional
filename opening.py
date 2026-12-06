import cv2
import numpy as np
import time 

widht = 640
height = 480

class Abrir_vídeos: 
    def __init__(self, *caminho):
        self.caminho = caminho
        self.cap = [cv2.VideoCapture(caminho) for caminho in self.caminho]

    def diminuir_qualidade(self, width, height):
        dict = {}

        for caminho in self.caminho:
            frames_reduzidos = [] 

            while self.cap.isOpened():
                ret, frame = self.cap.read()
                if not ret:
                    break
                frame_novo = cv2.resize(frame, (width, height))
                frames_reduzidos.append(frame_novo)
            self.cap.release()
            dict[caminho] = frames_reduzidos  
        return dict

