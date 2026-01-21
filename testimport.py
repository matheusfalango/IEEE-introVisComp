import os
print("Diretório atual:", os.getcwd())

try:
    import cv2 as cv
    print("✓ OpenCV importado")
    print("OpenCV version:", cv.__version__)
    
    import mediapipe as mp
    print("✓ MediaPipe importado")
    print("MediaPipe version:", mp.__version__)
    
    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose()
    print("✓ MediaPipe Pose inicializado com sucesso!")
    
except Exception as e:
    print("❌ Erro:", e)
    import traceback
    traceback.print_exc()