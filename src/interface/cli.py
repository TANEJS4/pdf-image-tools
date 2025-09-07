def display_menu():
    print("Welcome to the PDF and Image Tool!")
    print("Please select an option:")
    print("1. Convert PDF to PNG")
    print("2. Downsize an Image")
    print("3. Execute Both Functions")
    print("4. Exit")

def get_pdf_conversion_input():
    pdf_path = input("Enter the path of the PDF file: ")
    output_folder = input("Enter the output folder (default is 'output_images'): ") or "output_images"
    return pdf_path, output_folder

def get_image_resizing_input():
    source_image_path = input("Enter the path of the image to downsize: ")
    target_path = input("Enter the target path for the downsized image (leave blank for default 'downsized_image.jpg'): ") or "downsized_image.jpg"
    return source_image_path, target_path

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            pdf_path, output_folder = get_pdf_conversion_input()
            from utils.pdf_converter import convert_pdf_to_png
            convert_pdf_to_png(pdf_path, output_folder)

        elif choice == '2':
            source_image_path, target_path = get_image_resizing_input()
            from utils.image_resizer import downsize
            downsize(source_image_path, target_path)

        elif choice == '3':
            pdf_path, output_folder = get_pdf_conversion_input()
            from utils.pdf_converter import convert_pdf_to_png
            convert_pdf_to_png(pdf_path, output_folder)

            source_image_path = input("Enter the path of the image to downsize: ")
            target_path = input("Enter the target path for the downsized image (leave blank for default 'downsized_image.jpg'): ") or "downsized_image.jpg"
            from utils.image_resizer import downsize
            downsize(source_image_path, target_path)

        elif choice == '4':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()