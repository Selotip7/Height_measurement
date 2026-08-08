# Height & Distance Measurement using OpenCV & Camera Trigonometry

Proyek/Skrip ini digunakan untuk  **tinggi objek ($H$)** secara interaktif dari sebuah gambar menggunakan prinsip matematika trigonometri dan model kamera pinhole (termasuk matriks intrinsik kamera).

---

## 📌 Fitur Utama
1. **Interactive Bounding Box (Rectangle Drawing):** Pengguna dapat melakukan *drag-and-drop* mouse untuk menggambar *rectangle* pada gambar.
2. **Estimasi Jarak ($D$):** Menghitung jarak horizontal kamera ke posisi alas/dasar objek dalam satuan meter.
3. **Estimasi Tinggi ($H$):** Menghitung tinggi asli objek dari permukaan dalam satuan meter dan centimeter.
4. **Rescaling Intrinsik Otomatis:** Menyesuaikan focal length ($f_x, f_y$) dan optical center ($c_x, c_y$) terhadap ukuran gambar yang di-resize secara dinamis.

---

## 📐 Prinsip & Rumus Matematika

### 1. Model Kamera & Skala
Matriks intrinsik kamera awal dikalibrasi pada resolusi $W_{\text{cal}} \times H_{\text{cal}}$:
$$\text{scale}_x = \frac{W_{\text{img}}}{W_{\text{cal}}}, \quad \text{scale}_y = \frac{H_{\text{img}}}{H_{\text{cal}}}$$
$$f_x = f_{x0} \cdot \text{scale}_x, \quad f_y = f_{y0} \cdot \text{scale}_y$$
$$c_x = c_{x0} \cdot \text{scale}_x, \quad c_y = c_{y0} \cdot \text{scale}_y$$

### 2. Perhitungan Jarak Horizontal ($D$)
Berdasarkan koordinat bagian bawah objek ($y_{\text{bottom}}$):
$$\theta_{\text{bottom}} = \arctan\left(\frac{y_{\text{bottom}} - c_y}{f_y}\right)$$
$$\beta = \text{pitch} + \theta_{\text{bottom}}$$
$$D = \frac{H_{\text{kamera}}}{\tan(\beta)}$$

### 3. Perhitungan Tinggi Objek ($H$)
Berdasarkan koordinat bagian atas objek ($y_{\text{top}}$):
$$\theta_{\text{top}} = \arctan\left(\frac{y_{\text{top}} - c_y}{f_y}\right)$$
$$\alpha = \text{pitch} + \theta_{\text{top}}$$
$$H = H_{\text{kamera}} - \left(D \cdot \tan(\alpha)\right)$$

---

## ⚙️ Persyaratan (Prerequisites)

Pastikan pustaka Python berikut telah terinstal:
```bash
pip install opencv-python numpy
