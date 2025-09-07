def convert_pdf_to_png(pdf_path, output_folder="output_images"):
    try:
        from pdf2image import convert_from_path
        import os
        
        images = convert_from_path(pdf_path=pdf_path)
        os.makedirs(output_folder, exist_ok=True)

        for i, image in enumerate(images):
            image_filename = os.path.join(output_folder, f"page_{i+1}.png")
            image.save(image_filename, "PNG")
            print(f"Saved {image_filename}")

    except Exception as e:
        print(f"An error occurred: {e}")