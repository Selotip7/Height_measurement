import cv2
import numpy as np
import math

points = []
drawing = False
image_path = r"C:\Yolo_midas\asset\testt2.jpeg"
img = cv2.imread(image_path)
img=cv2.resize(img,(800,800))
if img is None:
    print("Gagal membaca:", image_path)
    raise SystemExit

img_original = img.copy()


def measure_height():
    global points

    if len(points) < 2:
        return

    # Ambil ukuran gambar secara dinamis
    img_h, img_w = img.shape[:2]

    camera_matrix = np.array([
        [2762.19960, 0, 1114.96772],
        [0, 2978.31486, 2045.19512],
        [0, 0, 1]
    ])
    
    # Resolusi kalibrasi
    Width_cal = 2252
    Height_cal = 4000
    
    scale_x = img_w / Width_cal
    scale_y = img_h / Height_cal
    
    fx = camera_matrix[0, 0] * scale_x
    fy = camera_matrix[1, 1] * scale_y
    cx = camera_matrix[0, 2] * scale_x
    cy = camera_matrix[1, 2] * scale_y

    vx0, vy0 = points[0]
    vx1, vy1 = points[1]

    # Pastikan vy_top adalah koordinat atas (nilai Y lebih kecil)
    # dan vy_bottom adalah koordinat bawah (nilai Y lebih besar)
    vy_top = min(vy0, vy1)
    vy_bottom = max(vy0, vy1)
    
    # Parameter kamera
    camera_height = 0.88  # meter
    pitch = 20.4  # derajat

    # 1. Hitung sudut & jarak ke dasar objek (bottom)
    bottom_angle_deg = math.degrees(math.atan((vy_bottom - cy) / fy))
    beta_rad = math.radians(pitch + bottom_angle_deg)
    
    # Jarak horizontal kamera ke dasar objek
    D = camera_height / math.tan(beta_rad)

    # 2. Hitung sudut ke puncak objek (top)
    top_angle_deg = math.degrees(math.atan((vy_top - cy) / fy))
    alpha_rad = math.radians(pitch + top_angle_deg)

    # 3. Hitung tinggi objek (H)
    # Ketinggian titik atas dari tanah = D * tan(alpha)
    # Tinggi objek = Ketinggian kamera - Ketinggian titik atas dari tanah (jika di bawah horizon)
    H = camera_height - (D * math.tan(alpha_rad))

    print(f"Jarak (D)  : {D:.2f} meter")
    print(f"Tinggi (H) : {H:.2f} meter ({H*100:.1f} cm)")


def mouse_click(event, x, y, flags, param):
    global points, drawing, img

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        points = [(x, y)]
        img = img_original.copy()
        print(f"Mulai rectangle di: ({x}, {y})")

    elif event == cv2.EVENT_MOUSEMOVE and drawing:
        if len(points) == 1:
            img = img_original.copy()
            cv2.rectangle(img, points[0], (x, y), (0, 255, 0), 2)
            cv2.circle(img, points[0], 3, (0, 0, 255), -1)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        if len(points) == 1:
            points.append((x, y))
            img = img_original.copy()
            cv2.rectangle(img, points[0], points[1], (0, 255, 0), 2)
            cv2.circle(img, points[0], 3, (0, 0, 255), -1)
            cv2.circle(img, points[1], 3, (0, 0, 255), -1)
            print(f"Rectangle selesai: {points[0]} -> {points[1]}")
            measure_height()


cv2.namedWindow("Frame")
cv2.setMouseCallback("Frame", mouse_click)

while True:
    cv2.imshow("Frame", img)
    key = cv2.waitKey(1)
    if key == ord('q'):
        break
    if key == ord('r'):
        img = img_original.copy()
        points = []
        drawing = False

cv2.destroyAllWindows()
