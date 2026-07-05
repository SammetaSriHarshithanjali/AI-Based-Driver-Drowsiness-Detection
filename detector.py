import cv2
import dlib
import imutils
import numpy as np
from imutils import face_utils

from EAR import eye_aspect_ratio
from MAR import mouth_aspect_ratio
from HeadPose import getHeadTiltAndCoords


print("[INFO] loading facial landmark predictor...")

detector = dlib.get_frontal_face_detector()

predictor = dlib.shape_predictor(
    "./dlib_shape_predictor/shape_predictor_68_face_landmarks.dat"
)

frame_width = 1024
frame_height = 576

image_points = np.array([
    (359, 391),
    (399, 561),
    (337, 297),
    (513, 301),
    (345, 465),
    (453, 469)
], dtype="double")


(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

(mStart, mEnd) = (49, 68)

EYE_AR_THRESH = 0.25
MOUTH_AR_THRESH = 0.79
EYE_AR_CONSEC_FRAMES = 3

COUNTER = 0


status_data = {
    "ear": 0,
    "mar": 0,
    "head_tilt": 0,
    "drowsy": False
}


def process_frame(frame):

    global COUNTER

    frame = imutils.resize(frame, width=1024, height=576)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    size = gray.shape

    rects = detector(gray, 0)

    if len(rects) > 0:

        text = "{} face(s) found".format(len(rects))

        cv2.putText(frame, text, (10, 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 0, 255),
                    2)

    for rect in rects:

        (bX, bY, bW, bH) = face_utils.rect_to_bb(rect)

        cv2.rectangle(frame,
                      (bX, bY),
                      (bX + bW, bY + bH),
                      (0, 255, 0),
                      1)

        shape = predictor(gray, rect)

        shape = face_utils.shape_to_np(shape)

        # EAR Calculation
        leftEye = shape[lStart:lEnd]
        rightEye = shape[rStart:rEnd]

        leftEAR = eye_aspect_ratio(leftEye)
        rightEAR = eye_aspect_ratio(rightEye)

        ear = (leftEAR + rightEAR) / 2.0

        status_data["ear"] = round(ear, 2)

        leftEyeHull = cv2.convexHull(leftEye)
        rightEyeHull = cv2.convexHull(rightEye)

        cv2.drawContours(frame, [leftEyeHull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [rightEyeHull], -1, (0, 255, 0), 1)

        if ear < EYE_AR_THRESH:

            COUNTER += 1

            if COUNTER >= EYE_AR_CONSEC_FRAMES:

                status_data["drowsy"] = True

                cv2.putText(frame,
                            "DROWSINESS ALERT!",
                            (400, 50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 0, 255),
                            3)

        else:

            COUNTER = 0
            status_data["drowsy"] = False

        # MAR Calculation
        mouth = shape[mStart:mEnd]

        mar = mouth_aspect_ratio(mouth)

        status_data["mar"] = round(mar, 2)

        mouthHull = cv2.convexHull(mouth)

        cv2.drawContours(frame, [mouthHull], -1, (0, 255, 0), 1)

        cv2.putText(frame,
                    "MAR: {:.2f}".format(mar),
                    (650, 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2)

        if mar > MOUTH_AR_THRESH:

            cv2.putText(frame,
                        "Yawning!",
                        (800, 20),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 0, 255),
                        2)

        # Head Pose
        for (i, (x, y)) in enumerate(shape):

            if i == 33:
                image_points[0] = np.array([x, y], dtype='double')

            elif i == 8:
                image_points[1] = np.array([x, y], dtype='double')

            elif i == 36:
                image_points[2] = np.array([x, y], dtype='double')

            elif i == 45:
                image_points[3] = np.array([x, y], dtype='double')

            elif i == 48:
                image_points[4] = np.array([x, y], dtype='double')

            elif i == 54:
                image_points[5] = np.array([x, y], dtype='double')

        (head_tilt_degree,
         start_point,
         end_point,
         end_point_alt) = getHeadTiltAndCoords(
            size,
            image_points,
            frame_height
        )

        status_data["head_tilt"] = int(head_tilt_degree[0])

        cv2.line(frame, start_point, end_point, (255, 0, 0), 2)

        cv2.line(frame, start_point, end_point_alt, (0, 0, 255), 2)

        cv2.putText(frame,
                    'Head Tilt: ' + str(head_tilt_degree[0]),
                    (170, 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 0, 255),
                    2)

    return frame