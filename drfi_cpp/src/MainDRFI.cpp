#include "DRFI/SalDRFI.h"
#include <opencv2/highgui/highgui.hpp>
#include <iostream>
#include <vector>
#include <string>
#include <direct.h> // Thu vien tao thu muc tren Windows (_mkdir)

using namespace std;
using namespace cv;

// Khai bao ham
void processOneImage(SalDRFI& drfi, string inputPath, string outputFolder);

// Ham chuan hoa duong dan: Them dau / o cuoi va doi nguoc dau slash de tranh loi
string fixPath(string path) {
    if (path.empty()) return "";
    for (int i = 0; i < path.length(); i++) {
        if (path[i] == '\\') path[i] = '/';
    }
    if (path.back() != '/') path += "/";
    return path;
}

int main(int argc, char* argv[])
{
    // --- 1. KIEM TRA THAM SO DAU VAO ---
    if (argc < 2) {
        printf("LOI: Ban chua nhap duong dan dataset!\n");
        printf("Cach dung: .\\DRFI_App.exe \"<Duong_dan_dataset>\"\n");
        printf("Vi du:     .\\DRFI_App.exe \"D:/Data/rgb_dataset/DUT-OMRON\"\n");
        system("pause");
        return -1;
    }

    // --- 2. KHOI TAO MODEL ---
    SalDRFI drfi;
    string modelPath = "drfiModelCpp.data";
    FILE* f = fopen(modelPath.c_str(), "rb");
    if (f == NULL) {
        printf("LOI: Khong tim thay file '%s' trong thu muc Debug!\n", modelPath.c_str());
        system("pause");
        return -1;
    }
    fclose(f);
    drfi.load(modelPath);
    printf("--> Da load Model thanh cong!\n\n");

    // --- 3. XU LY DUONG DAN INPUT & OUTPUT ---
    string inputDir = string(argv[1]);
    inputDir = fixPath(inputDir); // Chuan hoa duong dan input

    // Lay ten dataset tu duong dan de dat ten thu muc ket qua
    // Vi du: Input la ".../rgb_dataset/ECSSD/" -> Lay duoc chu "ECSSD"
    string tempName = inputDir.substr(0, inputDir.length() - 1); // Bo dau / cuoi cung
    size_t lastSlash = tempName.find_last_of("/");
    string datasetName = tempName.substr(lastSlash + 1);

    // Tao thu muc ket qua nam NGANG HANG voi file .exe
    string outputDir = "Result_" + datasetName + "/";
    _mkdir(outputDir.c_str()); // Lenh tao thu muc cua Windows

    printf("DATASET: %s\n", datasetName.c_str());
    printf("Input:   %s\n", inputDir.c_str());
    printf("Output:  %s\n", outputDir.c_str());
    printf("--------------------------------------------------\n");

    // --- 4. QUET FILE VA CHAY ---
    vector<String> filenames;
    // Tim tat ca file .jpg trong thu muc input
    glob(inputDir + "*.jpg", filenames, false);

    // Neu khong thay, thu tim trong thu muc con Imgs (Truong hop DUTS-TE)
    if (filenames.empty()) {
        glob(inputDir + "Imgs/*.jpg", filenames, false);
    }

    if (filenames.empty()) {
        printf("CANH BAO: Khong tim thay anh .jpg nao trong thu muc nay!\n");
        printf("Hay kiem tra lai duong dan.\n");
        system("pause");
        return 0;
    }

    printf("Tim thay %llu anh. Bat dau xu ly...\n", filenames.size());

    // Vong lap xu ly tung anh
    for (size_t i = 0; i < filenames.size(); ++i) {
        // In tien do moi 50 anh de do spam man hinh
        if (i % 50 == 0 || i == filenames.size() - 1) {
            printf("   -> [%llu/%llu] Dang xu ly: %s ...\n", i + 1, filenames.size(), filenames[i].c_str());
        }
        processOneImage(drfi, filenames[i], outputDir);
    }

    printf("\n>>> DA XONG! Ket qua duoc luu tai: %s\n", outputDir.c_str());
    // Khong dung system("pause") de co the chay lien tiep nhieu lenh neu muon
    return 0;
}

void processOneImage(SalDRFI& drfi, string inputPath, string outputFolder)
{
    Mat img = imread(inputPath);
    if (img.empty()) return;

    Mat sal = drfi.getSalMap(img);

    // Lay ten file goc (bo duoi .jpg)
    // Phai xu ly ca dau / va \ vi glob tra ve duong dan tuy he dieu hanh
    size_t lastSlash = inputPath.find_last_of("/\\");
    string fileName = inputPath.substr(lastSlash + 1);
    size_t lastDot = fileName.find_last_of(".");
    string rawName = fileName.substr(0, lastDot);

    // Luu ket qua: ten_goc_res.png vao thu muc output
    string savePath = outputFolder + rawName + "_res.png";
    imwrite(savePath, sal * 255);
}