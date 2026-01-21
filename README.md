# DRFI Salient Object Detection

## I. Yêu cầu hệ thống (Prerequisites)

1. **Visual Studio 2019 hoặc 2022** với workload **Desktop development with C++**.
2. **OpenCV** phiên bản **3.x hoặc 4.x**.
3. **Python 3.x** (dùng để chạy script đánh giá) với các thư viện:
   - `opencv-python`
   - `scikit-learn`
   - `matplotlib`
   - `tqdm`

---

## II. Cấu trúc thư mục nộp bài

```text
.
├── Source/                 # Mã nguồn C++
│   ├── MainDRFI.cpp        # File chính xử lý logic
│   ├── SalDRFI.cpp/.h      # Thuật toán DRFI
│   ├── DRFI_App.sln        # Visual Studio Solution
│   └── ...
├── Model/
│   └── drfiModelCpp.data   # Model đã huấn luyện (BẮT BUỘC)
├── Scripts/
│   └── evaluation_full.py  # Script Python đánh giá
└── README.md               # File hướng dẫn này

```

---

## III. Hướng dẫn build chương trình (Quan trọng)

Do đường dẫn cài đặt **OpenCV** trên mỗi máy có thể khác nhau, giảng viên/người dùng cần cấu hình lại đường dẫn thư viện trước khi build.

### Bước 1: Mở project

- Mở file `Source/DRFI_App.sln` bằng **Visual Studio**.

### Bước 2: Cấu hình OpenCV

- Chuột phải vào project **DRFI_App** → **Properties**.
- Đảm bảo:
  - **Configuration:** `Debug` hoặc `Release`
  - **Platform:** `x64`

Cấu hình các mục sau:

- **C/C++ → General → Additional Include Directories**
  ```text
  C:\opencv\build\include
  ```

* **Linker -> General -> Additional Library Directories**

  ```text
  C:\opencv\build\x64\vc15\lib
  ```

* **Linker -> Input -> Additional Dependencies**

  Kiểm tra tên file `.lib` phù hợp với phiên bản OpenCV đang dùng, ví dụ:

  ```text
  opencv_world450d.lib   (Debug)
  ```

### Bước 3: Build

* Nhấn **F7** hoặc **Build -> Build Solution**.
* File `.exe` s? ???c t?o t?i:

```text
x64/Debug/
```

hoặc

```text
x64/Release/
```

---

## IV. Cài đặt môi trường chạy (Setup)

Để chương trình chạy không lỗi, cần thực hiện 2 bước copy file sau:

### 1. Copy file model

* Vào thư mục `Model/`.
* Copy file:

  ```text
  drfiModelCpp.data
  ```
* Dán vào **thư mục chứa file `.exe`** (ví dụ `x64/Debug/`).

Nếu thiếu sẽ báo lỗi:

> `LOI: Khong tim thay file model...`

### 2. Copy file DLL OpenCV

* Vào thư mục cài đặt OpenCV, thường là:

  ```text
  C:\opencv\build\x64\vc15\bin
  ```
* Copy file `.dll` ví dụ:

  ```text
  opencv_world450d.dll
  ```
* Dán vào cùng thư mục chứa file `.exe`.

*Nếu thiếu sẽ báo lỗi:*

> `The code execution cannot proceed because opencv_world...dll was not found.`

---

## V. Hướng dẫn chạy demo (Running)

Chương trình hỗ trợ chạy qua **Command Line** để xử lý dataset.

### Bước 1

* Mở thư mục chứa file `.exe` (ví dụ `x64/Debug`).

### Bước 2

* Mở Command Prompt tại thư mục này.

### Bước 3

Chạy chương trình theo cú pháp:

```bash
DRFI_App.exe "<Duong_dan_toi_thu_muc_Dataset>"
```

**Ví dụ:**

```bash
DRFI_App.exe "D:/Data/rgb_dataset/DUT-OMRON"
```

```bash
DRFI_App.exe "D:/Data/rgb_dataset/SOD"
```

**Lưu ý:**

* Chương trình sẽ tự động tạo thư mục kết quả tại thư mục chứa file thực thi (ví dụ `Result_DUT-OMRON`).
* Kết quả là ảnh **Saliency Map** với hậu tố `_res.png`.

---

## VI. Hướng dẫn đánh giá (Metrics)

Sử dụng script Python để tính **MAE, F-measure, AUC** và vẽ biểu đồ.

### Bước 1: Cài đặt thư viện Python

```bash
pip install opencv-python scikit-learn matplotlib tqdm
```

### Bước 2: Cấu hình script

* Mở file `Scripts/evaluation_full.py`.
* Tìm phần **CẤU HÌNH ĐƯỜNG DẪN**.
* Sửa:

  * `path_pred` → thư mục kết quả (`Result_...`)
  * `path_gt` → thư mục Ground Truth của dataset

### Bước 3: Chạy đánh giá

```bash
python evaluation_full.py
```

Kết quả:

* Hiển thị các chỉ số đánh giá trên màn hình
* Lưu biểu đồ PR / ROC vào thư mục kết quả

---

