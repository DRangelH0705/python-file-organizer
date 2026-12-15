import os
import shutil
import sys

folder_path = "Test Files"

file_categories = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".mp3": "Audio"
}

def check_folder():
    if os.path.exists(folder_path):
        return True
    
    else:
        print(f"Error: {folder_path} Does Not Exist!")
        sys.exit()

def get_files():
    if check_folder():
        return os.listdir(folder_path)
    
def move_files(file_list):

    files_moved = 0

    for file in file_list:
        file_source = os.path.join(folder_path, file)
    
        if os.path.isfile(file_source):
            extension_name = os.path.splitext(file)[1].lower()

            if extension_name in file_categories:
                folder_name = file_categories[extension_name]

            else:
                folder_name = "Other"

            destination_path = os.path.join(folder_path, folder_name)
        
            try:
                os.makedirs(destination_path, exist_ok=True)

            except PermissionError:
                print(f"Error: Unable to Create {folder_name}")
                continue

            try:
                shutil.move(file_source, destination_path)

            except shutil.Error:
                print(f"Error: {file} Already Exists!")
                continue

            except PermissionError:
                print(f"Error: Unable to Move {file}")
                continue

            files_moved += 1


    return files_moved

def main():
    file_list = get_files()

    total_files_moved = move_files(file_list)

    print(f"Amount of Files Moved: {total_files_moved}")

main()