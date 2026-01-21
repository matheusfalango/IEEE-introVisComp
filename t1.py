import mediapipe as mp
import cv2 as cv

#video = cv.VideoCapture("T:/Estudos Eng Comp/HarpIA/frente.mp4")
video = cv.VideoCapture(0)
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

mp_drawing = mp.solutions.drawing_utils
cnt = 0
flag = False
tol = 0.03
y_left_shoulder = 0
y_right_shoulder = 0
y_left_elbow = 1
y_right_elbow = 1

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
                if id == 12:
                    y_left_shoulder = coord.y
                if id == 11:
                    y_right_shoulder = coord.y
                if id == 14:
                    y_left_elbow = coord.y
                if id ==13:
                    y_right_elbow = coord.y
                if (y_right_elbow < y_right_shoulder + tol and y_left_elbow < y_left_shoulder + tol):
                    if (not(flag)):
                        cnt+=1
                    flag = True
                else:
                    flag = False

                #print (flag)
                print(cnt)
                cv.putText(frame, str(cnt) + " flexoes", (25, 40), cv.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2, cv.LINE_AA, False)
                #print (y_right_elbow)
                #print (y_right_shoulder)
        cv.imshow("pose estimation 3000", frame)
        if cv.waitKey(20) == ord("s"):
            break
    else:
        break
video.release()
cv.destroyAllWindows()