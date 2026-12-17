import mediapipe as mp
import cv2
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)


def main():
    while True:
        attempt = 0
        success, img = cap.read()
        while not success and attempt < 5:
            time.sleep(0.2)
            success, img  = cap.read()
            attempt += 1
        if not success:
            print("Failed to read frame.")
            break;

        img = cv2.flip(img,1)
        cv2.imshow ("Image", img)

        if cv2.waitkey(1) & 0xFF == ord('q'):
            break
    cap.release() 
    cv2.destroyAllWindows()     

if __name__ == "__main__":
    main()

"""
MediaPipe API mismatch

MediaPipe 1.4.0, which exposes the newer tasks API; it doesn’t provide mp.solutions. But main.py uses the older Solutions API (mp.solutions.hands and drawing_utils).

You can either migrate the hand-tracking code to MediaPipe Tasks, or use a legacy MediaPipe release in a Python version it supports. Your venv is Python 3.14.4, so check compatibility before trying to downgrade.



These are the things to consider while making the project
"""