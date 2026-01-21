import cv2 as cv
import mediapipe as mp

video = cv.VideoCapture(0)
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

mp_drawing = mp.solutions.drawing_utils
while True:
    sucesso, frame = video.read()

    if sucesso:
        #Converte o frame de BGR (formato padrão do OpenCV) para RGB (formato exigido pelo MediaPipe)
        frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        results = pose.process(frame_rgb)   #Processa o frame RGB para detectar a pose humana
        pontos_pose = results.pose_landmarks #Obtém os pontos (landmarks) da pose detectada, se houver
        if pontos_pose:
            mp_drawing.draw_landmarks(frame, pontos_pose, mp_pose.POSE_CONNECTIONS)  #Desenha os pontos ("juntas") e conexões ("ossos") da pose sobre o frame original
            for id, coord in enumerate(pontos_pose.landmark): #Dentro desse loop, é possível acessar as coordenadas de cada landmark específico
                print(id, coord)
        cv.imshow("pose estimation 3000", frame)
        if cv.waitKey(20) == ord("s"):
            break
    else:
        break
    
video.release()