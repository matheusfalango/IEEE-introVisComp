import cv2 as cv
import mediapipe as mp
import math

video = cv.VideoCapture(0)
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

maos = mp_hands.Hands()

while True:
  sucesso, frame = video.read()

  if sucesso:
    frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    results = maos.process(frame_rgb)
    pontos_maos = results.multi_hand_landmarks

    h,w,c = frame.shape

    if pontos_maos:
      for land in pontos_maos:
        mp_drawing.draw_landmarks(frame, land, mp_hands.HAND_CONNECTIONS)

        for id, coord in enumerate(land.landmark):
          if id == 8:
            x_pontaIndicador = coord.x
            coordind_x = x_pontaIndicador*w
            y_pontaIndicador = coord.y
            coordind_y = y_pontaIndicador*h
          if id == 4:
            x_pontaDedao = coord.x
            coordind_x = x_pontaDedao*w
            y_pontaDedao = coord.y
            coordind_y = y_pontaDedao*h
        
        #COntinuar aqui o código de medir a distancia entre os pontos
        
    cv.imshow("Detector de mão", frame)

    if cv.waitKey(10) == ord("s"):
      break

  else:
    break

video.release()
cv.destroyAllWindows()
