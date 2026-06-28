# pyrefly: ignore [missing-import]
import cv2
# pyrefly: ignore [missing-import]
import mediapipe as mp
# pyrefly: ignore [missing-import]
import pygame
import time
import threading

pygame.mixer.init()


camara = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

mp_draw = mp.solutions.drawing_utils

# delay agar teks berubah dahulu
def play_delayed(soundName):
    time.sleep(0.3)  
    pygame.mixer.music.load(soundName)
    pygame.mixer.music.play()

# play sound
def soundPlay(soundName):
    threading.Thread(target=play_delayed, args=(soundName,), daemon=True).start()

flag = False
last_finger_count = -1
while True:
    ret, cap = camara.read()
    if not ret:
        break
    # khusus mediapipe ubah ke RGB
    rgb_cap = cv2.cvtColor(cap, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_cap)
    finger_count = 0
    

    if results.multi_hand_landmarks:
        for idx, hand_landmark in enumerate(results.multi_hand_landmarks):
            mp_draw.draw_landmarks(cap, hand_landmark, mp_hands.HAND_CONNECTIONS)
            lm = hand_landmark.landmark
            # deteksi tangan kiri atau kanan
            hand_label = results.multi_handedness[idx].classification[0].label
            # Thumb — arah x tergantung tangan kiri/kanan
            # mediapipe mirror, jadi "Right" = tangan kiri di layar
            if hand_label == "Right":
                if lm[4].x < lm[3].x:
                    finger_count += 1
            else:
                if lm[4].x > lm[3].x:
                    finger_count += 1

            if lm[8].y < lm[5].y:
                finger_count += 1
            
            if lm[12].y < lm[9].y:
                finger_count += 1
            
            if lm[16].y < lm[13].y:
                finger_count += 1
            
            if lm[20].y < lm[17].y:
                finger_count += 1
    
    if results.multi_hand_landmarks:
        # Reset flag jika jumlah jari berubah
        if finger_count != last_finger_count:
            flag = False
            last_finger_count = finger_count

        if finger_count == 0:
            text = "Hidup jokowi"
            if not flag:
                soundPlay("hidup-jokowi.mp3")
                flag = True
        elif finger_count == 1:
            text = "akan saya lawan"
            if not flag:
                soundPlay("jokowi-saya-akan-lawan.mp3")
                flag = True
        elif finger_count == 5:
            text = "Hey Antek Antek Asing"
            if not flag:
                soundPlay("hey-antek-asing.mp3")
                flag = True
        else:
            text = ""
    else:
        text=""
        flag = False
        last_finger_count = -1
    
    # custom teks agar tengah
    h, w, _ = cap.shape
    (text_width, text_height), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)
    x = (w - text_width) // 2
    y = h - 50
    cv2.putText(cap, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    
    cv2.imshow("Hand Signs", cap)
    if cv2.waitKey(1) & 0xFF == ord('c'):
        break

camara.release()
cv2.destroyAllWindows()


