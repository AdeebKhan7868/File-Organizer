import os
import shutil

def organise(folder_path, extension):

    folder = os.path.join(folder_path, extension.upper().lstrip("."))
    os.makedirs(folder, exist_ok=True)

    files = sorted(os.listdir(folder_path))

    for file in files:
        file_path = os.path.join(folder_path, file)

        if not os.path.isfile(file_path):
            continue
        
        if file.lower().endswith(extension.lower()):
            shutil.move(file_path, os.path.join(folder, file))
            print(f"Moved {file} to {folder}")

organise(r"C:/users/mrakh/documents", "pdf")