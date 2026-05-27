import cv2
import mediapipe as mp
print(mp.__version__)
print(mp.__file__)


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

cam = cv2.VideoCapture(0)

hands = mp_hands.Hands()
choises = ['rock', 'paper', 'scissor']

def count_fingers(hand_landmarks):
    fingers = []
    tips = [4, 8, 12, 16, 20]
    #checking for thumb
    if hand_landmarks.landmark[tips[0]].x < hand_landmarks.landmark[tips[0] -1].x:
        fingers.append(1)
    else:
        fingers.append(0)

    for t in tips[1:] :
        if hand_landmarks.landmark[t].y < hand_landmarks.landmark[t- 2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers.count(1)

while cam.isOpened():
    ret, frame = cam.read()
    
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)
    # print(results.multi_hand_landmarks  )
    player = ''
    if results.multi_hand_landmarks:

        for i in results.multi_hand_landmarks:            

            mp_draw.draw_landmarks(frame, i, mp_hands.HAND_CONNECTIONS, mp_draw.DrawingSpec(color = (255,0,0), thickness = 2, circle_radius = 2), mp_draw.DrawingSpec(color = (255,0,0), thickness = 2, circle_radius = 2))
            count = count_fingers(i)
            if count == 0:
                player = 'rock'
            elif count == 2 :
                player = 'scissor'
            elif count >= 4:
                player = 'paper'
            print(player)
    cv2.imshow('handsdetection', frame)
    if cv2.waitKey(1) == 27:
        break
cam.release()
cv2.destroyAllWindows()
    



#     if cv2.waitKey(1) == 27:
#         break
# cam.release()
# cv2.destroyAllWindows()