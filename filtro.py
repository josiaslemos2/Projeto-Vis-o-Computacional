import cv2
import numpy as np
from opening import Abrir_vídeos

gerenciador = Abrir_vídeos("video1.mp4", "video2.mp4")
frames_reduzidos = gerenciador.diminuir_qualidade(640, 480)
frame1 = frames_reduzidos["video1.mp4"]
frame2 = frames_reduzidos["video2.mp4"]
