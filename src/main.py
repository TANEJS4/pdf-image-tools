def main():
    from utils.pdf_converter import convert_pdf_to_png
    from utils.image_resizer import downsize

    while True:
        print("Welcome to the PDF and Image Tool!")
        print("Please select an option:")
        print("1. Convert PDF to PNG")
        print("2. Downsize an image")
        print("3. Convert PDF to PNG and then downsize the first page")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            pdf_path = input("Enter the path to the PDF file: ")
            output_folder = input("Enter the output folder (default: 'output_images'): ") or "output_images"
            convert_pdf_to_png(pdf_path, output_folder)

        elif choice == '2':
            source_image_path = input("Enter the path to the image file: ")
            target_path = input("Enter the target path for the downsized image (leave blank for default 'downsized_image.jpg'): ")
            new_width = int(input("Enter the new width (default: 1080): ") or 1080)
            new_height = int(input("Enter the new height (default: 1920): ") or 1920)
            downsize(source_image_path, target_path, new_width, new_height)

        elif choice == '3':
            pdf_path = input("Enter the path to the PDF file: ")
            output_folder = input("Enter the output folder (default: 'output_images'): ") or "output_images"
            convert_pdf_to_png(pdf_path, output_folder)
            downsize(source_image_path=f"{output_folder}/page_1.png", target_path="downsized_image.jpg", new_width=1080, new_height=1920)

        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()