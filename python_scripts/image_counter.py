import os
import pandas as pd

images_folder = "images"

# Insektet e ruajtura ne subfolders (pilivesa)
subfolders = [f.name for f in os.scandir(images_folder) if f.is_dir()]

#krijojme nje dir classes, per te ruajtur emrat e klasave
classes_dir = 'classes'
classes_name = 'dragonflies_classes.txt'
# Ruajme emrat e klasave ne nje file text
file_path = os.path.join(classes_dir, classes_name)

#krijojme dir classes
os.makedirs(classes_dir, exist_ok=True)
with open(file_path, 'w') as f:
    f.write('\n'.join(subfolders))

print(f"List saved to {file_path}")
print(f"Total number of dragonflies downloaded: {len(subfolders)}")

# Numri i imazheve per cdo pilivese
for folder_name in subfolders:
    folder_path = os.path.join(images_folder, folder_name)

    # zakonisht jane vetem jpg dhe jpeg
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp')
    images_id = [f for f in os.listdir(folder_path) if f.lower().endswith(valid_extensions)]

downloaded_data = []
for folder_name in subfolders:
    folder_path = os.path.join(images_folder, folder_name)
    images_id = [f for f in os.listdir(folder_path) if f.lower().endswith(valid_extensions)]
    downloaded_data.append({
        "Scientific name": folder_name,
        "Image Count": len(images_id),
        "Image Names": images_id
    })

df = pd.DataFrame(downloaded_data)
df = df.sort_values(by="Image Count", ascending=False)
total_images = df["Image Count"].sum()
print(f"\nTotal images across all folders: {total_images}")
print(df)
