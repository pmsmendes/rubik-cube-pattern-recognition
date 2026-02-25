import os
import shutil
import random

def split_dataset(dataset_dir, output_dir, train_ratio=0.6, val_ratio=0.2, test_ratio=0.2, seed=42):
    random.seed(seed)
    assert abs(train_ratio + val_ratio + test_ratio - 1.0) < 1e-6, "Ratios must sum to 1."

    # Create output directories
    for split in ['train', 'val', 'test']:
        split_dir = os.path.join(output_dir, split)
        os.makedirs(split_dir, exist_ok=True)

    # For each class in dataset_dir
    for class_name in os.listdir(dataset_dir):
        class_dir = os.path.join(dataset_dir, class_name)
        if not os.path.isdir(class_dir):
            continue

        images = [f for f in os.listdir(class_dir) if os.path.isfile(os.path.join(class_dir, f))]
        random.shuffle(images)

        n_total = len(images)
        n_train = int(n_total * train_ratio)
        n_val = int(n_total * val_ratio)
        n_test = n_total - n_train - n_val  # Ensure all images are used

        splits = {
            'train': images[:n_train],
            'val': images[n_train:n_train+n_val],
            'test': images[n_train+n_val:]
        }

        for split, split_images in splits.items():
            split_class_dir = os.path.join(output_dir, split, class_name)
            os.makedirs(split_class_dir, exist_ok=True)
            for img in split_images:
                src = os.path.join(class_dir, img)
                dst = os.path.join(split_class_dir, img)
                shutil.copy2(src, dst)

if __name__ == "__main__":
    dataset_dir = "dataset"  # Change this to your dataset directory
    output_dir = "dataset_split"  # Output directory for split dataset
    os.mkdir(dataset_dir)
    for i in os.listdir('./images_pll'):
        if i.split('_')[0] not in os.listdir('./dataset/'):
            os.mkdir(f'./dataset/{i.split("_")[0]}')

        shutil.copy2(f'./images_pll/{i}', f'./dataset/{i.split("_")[0]}/{i}')
    split_dataset(dataset_dir, output_dir)