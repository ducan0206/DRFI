# DRFI Salient Object Detection

## I. Yêu c?u h? th?ng (Prerequisites)

1. **Visual Studio 2019 ho?c 2022** v?i workload **Desktop development with C++**.
2. **OpenCV** phiên b?n **3.x ho?c 4.x**.
3. **Python 3.x** (dùng ?? ch?y script ?ánh giá) v?i các th? vi?n:

   * `opencv-python`
   * `scikit-learn`
   * `matplotlib`
   * `tqdm`

---

## II. C?u trúc th? m?c n?p bài

```text
.
??? Source/                 # Mã ngu?n C++
?   ??? MainDRFI.cpp        # File chính x? lý logic
?   ??? SalDRFI.cpp/.h      # Thu?t toán DRFI
?   ??? DRFI_App.sln        # Visual Studio Solution
?   ??? ...
??? Model/
?   ??? drfiModelCpp.data   # Model ?ã hu?n luy?n (B?T BU?C)
??? Scripts/
?   ??? evaluation_full.py  # Script Python ?ánh giá
??? README.md               # File h??ng d?n này
```

---

## III. H??ng d?n build ch??ng trình (Quan tr?ng)

Do ???ng d?n cài ??t **OpenCV** trên m?i máy có th? khác nhau, gi?ng viên vui lòng c?u hình l?i ???ng d?n th? vi?n tr??c khi build.

### B??c 1: M? project

* M? file `Source/DRFI_App.sln` b?ng **Visual Studio**.

### B??c 2: C?u hình OpenCV

* Chu?t ph?i vào project **DRFI_App** ? **Properties**.
* ??m b?o:

  * **Configuration:** `Debug` ho?c `Release`
  * **Platform:** `x64`

C?u hình các m?c sau:

* **C/C++ ? General ? Additional Include Directories**

  ```text
  C:\opencv\build\include
  ```

* **Linker ? General ? Additional Library Directories**

  ```text
  C:\opencv\build\x64\vc15\lib
  ```

* **Linker ? Input ? Additional Dependencies**

  Ki?m tra tên file `.lib` phù h?p v?i phiên b?n OpenCV ?ang dùng. Ví d?:

  ```text
  opencv_world450d.lib   (Debug)
  ```

### B??c 3: Build

* Nh?n **F7** ho?c **Build ? Build Solution**.
* File `.exe` s? ???c t?o t?i:

```text
x64/Debug/
```

ho?c

```text
x64/Release/
```

---

## IV. Cài ??t môi tr??ng ch?y (Setup)

?? ch??ng trình ch?y không l?i, c?n th?c hi?n **2 b??c copy file** sau:

### 1. Copy file model

* Vào th? m?c `Model/`.
* Copy file:

  ```text
  drfiModelCpp.data
  ```
* Dán vào **th? m?c ch?a file `.exe`** (ví d? `x64/Debug/`).

*N?u thi?u s? báo l?i:*

> `LOI: Khong tim thay file model...`

### 2. Copy file DLL OpenCV

* Vào th? m?c cài ??t OpenCV, th??ng là:

  ```text
  C:\opencv\build\x64\vc15\bin
  ```
* Copy file `.dll` t??ng ?ng, ví d?:

  ```text
  opencv_world450d.dll
  ```
* Dán vào cùng th? m?c ch?a file `.exe`.

*N?u thi?u s? báo l?i:*

> `The code execution cannot proceed because opencv_world...dll was not found.`

---

## V. H??ng d?n ch?y demo (Running)

Ch??ng trình h? tr? ch?y qua **Command Line** ?? x? lý dataset.

### B??c 1

* M? th? m?c ch?a file `.exe` (ví d? `x64/Debug`).

### B??c 2

* M? cmd t?i th? m?c ch?a file th?c thi.

### B??c 3

Ch?y ch??ng trình theo cú pháp:

```bash
DRFI_App.exe "<Duong_dan_toi_thu_muc_Dataset>"
```

**Ví d?:**

```bash
DRFI_App.exe "D:/Data/rgb_dataset/DUT-OMRON"
```

```bash
DRFI_App.exe "D:/Data/rgb_dataset/SOD"
```

**L?u ý:**

* Ch??ng trình s? t? ??ng t?o th? m?c k?t qu? ? t?i th? m?c ch?a file th?c thi (ví d? `Result_DUT-OMRON`).
* K?t qu? là ?nh **Saliency Map** v?i h?u t? `_res.png`.

---

## VI. H??ng d?n ?ánh giá (Metrics)

S? d?ng script Python ?? tính **MAE, F-measure, AUC** và v? bi?u ??.

### B??c 1: Cài ??t th? vi?n Python

```bash
pip install opencv-python scikit-learn matplotlib tqdm
```

### B??c 2: C?u hình script

* M? file `Scripts/evaluation_full.py`.
* Tìm ph?n **CAU HINH DUONG DAN**.
* S?a:

  * `path_pred` ? th? m?c k?t qu? (`Result_...`)
  * `path_gt` ? th? m?c Ground Truth c?a dataset

### B??c 3: Ch?y ?ánh giá

```bash
python evaluation_full.py
```

K?t qu?:

* Hi?n th? các ch? s? ?ánh giá trên màn hình.
* L?u bi?u ?? **PR / ROC** vào th? m?c k?t qu?.

---


