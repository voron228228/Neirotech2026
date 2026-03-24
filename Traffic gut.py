import cv2
import numpy as np

red = 'red'
green = 'green'
# Путь к видеофайлу
frame = "C:\\Users\\Нейротех\\Downloads\\Day1 2\\TraficControl\\for_pub\\robot_2026-03-13_11-11-07.avi"

cap = cv2.VideoCapture(frame)

# Цветовые диапазоны в HSV
red_lower1 = np.array([0, 100, 150])
red_upper1 = np.array([5, 255, 255])
red_lower2 = np.array([160, 100, 150])
red_upper2 = np.array([180, 255, 255])

yellow_lower = np.array([0, 155, 240])
yellow_upper = np.array([129, 190, 240])

green_lower = np.array([40, 50, 100])
green_upper = np.array([80, 255, 255])

svet_lower = np.array([20, 0, 20])
svet_upper = np.array([90, 70, 90])

def detect_and_draw(mask, color_bgr, frame):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    lights = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 190:
            x, y, w, h = cv2.boundingRect(cnt)
            if 0.7 < w / h < 1.5:
                cv2.rectangle(frame, (x, y), (x + w, y + h), color_bgr, 2)
                lights.append((x + w // 2, y + h // 2))  # центр сигнала
                if color_bgr == (0, 0, 255): #если красный
                    cv2.putText(frame, red, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    print('Stop')
                elif color_bgr == (40, 255, 255):
                    cv2.putText(frame, "yellow", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    print('Wait')
                elif color_bgr == (0, 255, 0): #если зелёный
                    cv2.putText(frame, green, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    print('RUN RUN')

    return lights

def detect_svetofor(mask, frame):
    contours1, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    coord = []
    for cnt in contours1:
        area1 = cv2.contourArea(cnt)
        if area1 > 900:
            x1, y1, w1, h1 = cv2.boundingRect(cnt)
            if x1 > 270 and y1 >100:
                if 0.7 < w1 / h1 < 1.4:
                    cv2.rectangle(frame, (x1+10, y1+100), (x1 + w1 + 20, y1 + h1 - 200), (0, 20, 0), 2)
                    coord.append((x1 + w1 + 10 // 2, y1 + h1 + 30 // 2))  # центр сигнала
                    cv2.putText(frame, 'Svetofor', (x1, y1+150), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)


while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) #перевод в hsv

    # Маски для каждого цвета
    mask_red1 = cv2.inRange(hsv, red_lower1, red_upper1)
    mask_red2 = cv2.inRange(hsv, red_lower2, red_upper2)
    mask_red = cv2.bitwise_or(mask_red1, mask_red2)

    mask_green = cv2.inRange(hsv, green_lower, green_upper)

    mask_yellow = cv2.inRange(hsv, yellow_lower, yellow_upper)

    mask_svet =  cv2.inRange(hsv, svet_lower, svet_upper)

    #Поиск и отрисовка сигналов
    green_lights = detect_and_draw(mask_green, (0, 255, 0), frame)  # Зелёный
    yellow_lights = detect_and_draw(mask_yellow, (0, 230, 255), frame) #Жёлтый
    red_lights = detect_and_draw(mask_red, (0, 0, 255), frame) #Красный

    svetofor = detect_svetofor(mask_svet, frame) #Светофор

    cv2.imshow('traffic', frame)
    if cv2.waitKey(90) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows("q")