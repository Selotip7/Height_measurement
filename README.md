# Height Measurement using OpenCV & Camera Trigonometry

This project/script interactively calculates an object's height ($H$) from an image using trigonometric principles and the pinhole camera model (including the camera intrinsic matrix).

---

## 📌 Key Features
1. **Interactive Bounding Box (Rectangle Drawing):** Users can click and drag the mouse to draw a bounding box around the target object in the image.
2. **Distance Estimation ($D$):** Calculates the horizontal distance from the camera to the base/bottom position of the object in meters.
3. **Height Estimation ($H$):** Calculates the real-world height of the object from the ground level in both meters and centimeters.
4. **Automatic Intrinsic Rescaling:** Dynamically adjusts the focal length ($f_x, f_y$) and optical center ($c_x, c_y$) to match resized image dimensions.

---

## 📐 Mathematical Principles & Formulas

### 1. Camera Model & Scaling
The initial camera intrinsic matrix is calibrated at a resolution of $W_{\text{cal}} \times H_{\text{cal}}$:

- scale_x = W_img / W_cal
- scale_y = H_img / H_cal

- fx = fx_0 × scale_x
- fy = fy_0 × scale_y

- cx = cx_0 × scale_x
- cy = cy_0 × scale_y$

### 2. Horizontal Distance Calculation ($D$)
Based on the bottom coordinate of the object ($y_{\text{bottom}}$):
$$\theta_{\text{bottom}} = \arctan\left(\frac{y_{\text{bottom}} - c_y}{f_y}\right)$$
|| $$\beta = \text{pitch} + \theta_{\text{bottom}}$$
|| $$D = \frac{H_{\text{camera}}}{\tan(\beta)}$$

### 3. Object Height Calculation ($H$)
Based on the top coordinate of the object ($y_{\text{top}}$):
$$\theta_{\text{top}} = \arctan\left(\frac{y_{\text{top}} - c_y}{f_y}\right)$$
|| $$\alpha = \text{pitch} + \theta_{\text{top}}$$
|| $$H = H_{\text{camera}} - \left(D \cdot \tan(\alpha)\right)$$

---

## ⚙️ Prerequisites

Ensure the following Python libraries are installed:
```bash
pip install opencv-python numpy
