def downsize(source_image_path, target_path="", new_width=1080, new_height=1920):
    from PIL import Image

    img = Image.open(source_image_path)
    new_size = (new_width, new_height)
    img_resized = img.resize(new_size, Image.LANCZOS)

    if target_path and target_path.endswith((".jpg", ".png")):
        img_resized.save(target_path)
        print(f"Image downsized and saved as '{target_path}'")
    else:
        img_resized.save("downsized_image.jpg")
        print(f"Image downsized and saved as 'downsized_image.jpg'")