import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 800), output_format="JPEG"):
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)

            
            img.thumbnail(size)

            
            base_name, _ = os.path.splitext(filename)
            new_filename = f"{base_name}.{output_format.lower()}"
            save_path = os.path.join(output_folder, new_filename)

            img.save(save_path, output_format)
            print(f"Saved: {save_path}")


if __name__ == "__main__":
    input_folder = "input_images"
    output_folder = "resized_images"
    resize_images(input_folder, output_folder, size=(500, 500), output_format="PNG")
