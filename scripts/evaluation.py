import os
import cv2
import numpy as np
from sklearn import metrics
from tqdm import tqdm

# ======================================================
# S-MEASURE
# ======================================================
def compute_s_measure(pred, gt):
    if np.sum(gt) == 0:
        return 1 - np.mean(pred)
    if np.sum(gt) == gt.size:
        return np.mean(pred)

    fg = pred * gt
    bg = (1 - pred) * (1 - gt)

    def object_score(region, mask):
        if np.sum(mask) == 0:
            return 0
        mu = np.mean(region[mask == 1])
        sigma = np.std(region[mask == 1])
        return 2 * mu / (mu * mu + 1 + sigma + 1e-8)

    S_object = 0.5 * (
        object_score(fg, gt) + object_score(bg, 1 - gt)
    )

    h, w = gt.shape
    ys, xs = np.where(gt > 0)
    cx = int(np.mean(xs))
    cy = int(np.mean(ys))

    gt_regions = [
        gt[:cy, :cx], gt[:cy, cx:],
        gt[cy:, :cx], gt[cy:, cx:]
    ]
    pred_regions = [
        pred[:cy, :cx], pred[:cy, cx:],
        pred[cy:, :cx], pred[cy:, cx:]
    ]

    weights = [r.size / gt.size for r in gt_regions]

    def region_score(p, g):
        if g.size == 0:
            return 0
        return 1 - np.mean(np.abs(p - g))

    S_region = sum(
        w * region_score(p, g)
        for w, p, g in zip(weights, pred_regions, gt_regions)
    )

    return 0.5 * S_object + 0.5 * S_region


# ======================================================
# E-MEASURE (RETURN BOTH MAX & MEAN)
# ======================================================
def compute_e_measure(pred, gt, num_thresholds=255):
    scores = []
    thresholds = np.linspace(0, 1, num_thresholds)

    for t in thresholds:
        bin_pred = (pred >= t).astype(float)

        mu_pred = np.mean(bin_pred)
        mu_gt = np.mean(gt)

        align = (bin_pred - mu_pred) * (gt - mu_gt)
        denom = (bin_pred - mu_pred) ** 2 + (gt - mu_gt) ** 2 + 1e-8
        enhanced = (2 * align) / denom

        score = np.mean((enhanced + 1) ** 2) / 4
        scores.append(score)

    return np.max(scores), np.mean(scores)


# ======================================================
# F-MEASURE (RETURN BOTH MAX & MEAN)
# ======================================================
def compute_f_measure(pred, gt, beta2=0.3):
    thresholds = np.linspace(0, 1, 255)
    f_scores = []

    for t in thresholds:
        bin_pred = (pred >= t).astype(int)

        tp = np.sum((bin_pred == 1) & (gt == 1))
        fp = np.sum((bin_pred == 1) & (gt == 0))
        fn = np.sum((bin_pred == 0) & (gt == 1))

        precision = tp / (tp + fp + 1e-8)
        recall = tp / (tp + fn + 1e-8)

        f = (1 + beta2) * precision * recall / (beta2 * precision + recall + 1e-8)
        f_scores.append(f)

    return np.max(f_scores), np.mean(f_scores)


# ======================================================
# EVALUATION FUNCTION
# ======================================================
def evaluate_dataset(pred_folder, gt_folder, dataset_name):
    print("\n" + "=" * 60)
    print(f"DANG CHAM DIEM DATASET: {dataset_name}")

    pred_files = [f for f in os.listdir(pred_folder) if f.endswith("_res.png")]
    if len(pred_files) == 0:
        print("KHONG tim thay file ket qua!")
        return

    mae_list, auc_list = [], []
    s_list = []
    fmax_list, fmean_list = [], []
    emax_list, emean_list = [], []

    count = 0

    for filename in tqdm(pred_files):
        raw_name = filename.replace("_res.png", "")
        gt_path = os.path.join(gt_folder, raw_name + ".png")
        if not os.path.exists(gt_path):
            continue

        pred_img = cv2.imread(os.path.join(pred_folder, filename), 0)
        gt_img = cv2.imread(gt_path, 0)
        if pred_img is None or gt_img is None:
            continue

        if pred_img.shape != gt_img.shape:
            pred_img = cv2.resize(pred_img, (gt_img.shape[1], gt_img.shape[0]))

        pred = pred_img.astype(float) / 255.0
        gt = (gt_img.astype(float) / 255.0 > 0.5).astype(int)

        # MAE
        mae_list.append(np.mean(np.abs(pred - gt)))

        # S-measure
        s_list.append(compute_s_measure(pred, gt))

        # F-measure
        fmax, fmean = compute_f_measure(pred, gt)
        fmax_list.append(fmax)
        fmean_list.append(fmean)

        # E-measure
        emax, emean = compute_e_measure(pred, gt)
        emax_list.append(emax)
        emean_list.append(emean)

        # AUC
        if np.sum(gt) > 0:
            try:
                auc_list.append(metrics.roc_auc_score(gt.flatten(), pred.flatten()))
            except:
                pass

        count += 1

    print(f"\nKET QUA CUOI CUNG ({dataset_name}):")
    print(f"So luong anh:      {count}")
    print(f"MAE:              {np.mean(mae_list):.4f}")
    print(f"S-measure:        {np.mean(s_list):.4f}")
    print(f"F-measure max:    {np.mean(fmax_list):.4f}")
    print(f"F-measure mean:   {np.mean(fmean_list):.4f}")
    print(f"E-measure max:    {np.mean(emax_list):.4f}")
    print(f"E-measure mean:   {np.mean(emean_list):.4f}")
    print(f"AUC:              {np.mean(auc_list):.4f}")
    print("=" * 60)


# ======================================================
# RUN
# ======================================================
# evaluate_dataset(
#     r"D:\23120109\Image and video processing\Backup source\source\build\Debug\Result_ECSSD",
#     r"D:\23120109\Image and video processing\Backup source\source\dataset\rgb_dataset\ECSSD\Imgs",
#     "ECSSD"
# )

evaluate_dataset(
    # Path to predicted results
    # Please change this path to your own result folder
    r"D:\23120109\Image and video processing\Backup source\source\build\Debug\Result_DUTS-TE",
    # Path to ground truth images
    # Please change this path to your own GT folder
    r"D:\23120109\Image and video processing\Backup source\source\dataset\rgb_dataset\DUTS-TE\Imgs",
    "DUTS-TE"
)

evaluate_dataset(
    r"D:\23120109\Image and video processing\Backup source\source\build\Debug\Result_DUT-OMRON",
    r"D:\23120109\Image and video processing\Backup source\source\dataset\rgb_dataset\DUT-OMRON\Imgs",
    "DUT-OMRON"
)

evaluate_dataset(
    r"D:\23120109\Image and video processing\Backup source\source\build\Debug\Result_HKU-IS",
    r"D:\23120109\Image and video processing\Backup source\source\dataset\rgb_dataset\HKU-IS\Imgs",
    "HKU-IS"
)

evaluate_dataset(
    r"D:\23120109\Image and video processing\Backup source\source\build\Debug\Result_Pascal-S",
    r"D:\23120109\Image and video processing\Backup source\source\dataset\rgb_dataset\Pascal-S\Imgs",
    "Pascal-S"
)

