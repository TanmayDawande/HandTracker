import cv2
import mediapipe as mp
import time

cap = cv2.VideoCapture(0)
mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils
pTime = 0
cTime = 0


while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x*w), int(lm.y*h)
                if id == 4:
                    cv2.circle(img, (cx, cy), 15, (255, 123, 25), cv2.FILLED)
                if id == 8:
                    cv2.circle(img, (cx, cy), 15, (255, 123, 25), cv2.FILLED)
                if id == 12:
                    cv2.circle(img, (cx, cy), 15, (255, 123, 25), cv2.FILLED)
                if id == 16:
                    cv2.circle(img, (cx, cy), 15, (255, 123, 25), cv2.FILLED)
                if id == 20:
                    cv2.circle(img, (cx, cy), 15, (255, 123, 25), cv2.FILLED)

            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime

    cv2.putText(img, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 255, 255), 3)
    cv2.putText(img, 'FPS', (10, 30), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 0), 3)

    cv2.imshow("Hand Detection Camera", img)
    cv2.waitKey(1)