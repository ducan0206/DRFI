cmake_minimum_required(VERSION 3.10)
project(DRFI_CPP)

# T?t c?nh báo l?i v?t và l?i fopen
add_compile_options(/wd4244 /wd4305 /wd4996)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# --- THÊM DÒNG NÀY ?? ÉP DÙNG OPENCV C?A WINDOWS ---
# L?u ý: Ki?m tra ???ng d?n này có ?úng trong máy b?n không
set(OpenCV_DIR "C:/opencv/build/x64/vc15/lib") 
# ---------------------------------------------------

find_package(OpenCV REQUIRED)

# In ra ?? ki?m tra xem nó ?ã tìm ?úng ch?a (ph?i ra C:/opencv/...)
message(STATUS "OpenCV found at: ${OpenCV_DIR}") 
message(STATUS "OpenCV libs: ${OpenCV_LIBS}")

include_directories(
    ${OpenCV_INCLUDE_DIRS}
    src
    src/CmLib
    src/CmLib/EfficientGraphBased
    src/DRFI
    src/RF_Reg_C
)

file(GLOB_RECURSE SOURCES "src/*.cpp")

add_executable(DRFI_App ${SOURCES})

target_link_libraries(DRFI_App ${OpenCV_LIBS})