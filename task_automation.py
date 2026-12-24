import os
import shutil

print("Welcome to Task Automation!")

folder_path = input("Enter folder path: ")

print("Organizing your files...")

if os.path.exists(folder_path):

    print("Folder found!")

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            extension = file_name.split(".")[-1].lower()

            if extension in ["jpg", "png", "jpeg"]:
                folder_name = "Images"
            elif extension in ["pdf", "docx", "txt"]:
                folder_name = "Documents"
            elif extension in ["py", "java"]:
                folder_name = "Code"
            else:
                folder_name = "Others"

            new_folder = os.path.join(folder_path, folder_name)
            os.makedirs(new_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(new_folder, file_name))

    print("All files organized successfully!")

else:
    print("Folder not found!")
    print("Thank you for using Task Automation!")