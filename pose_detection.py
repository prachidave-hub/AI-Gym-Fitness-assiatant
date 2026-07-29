import cv2
import mediapipe as mp

# MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

# Drawing Utility
mp_draw = mp.solutions.drawing_utils

# Open Camera
cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    image = cv2.cvtColor(frame,
                         cv2.COLOR_BGR2RGB)
    results = pose.process(image)

    image = cv2.cvtColor(image,
                         cv2.COLOR_RGB2BGR)

    if results.pose_landmarks:
        mp_draw.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

    cv2.imshow("AI Pose Detection", image)

    # Press Q to Exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()