import os
import shutil

print("=== File Organizer ===")
print("Enter folder path, or press Enter for Downloads:")

folder = input("Path: ")

if folder == "":
    folder = os.path.join(os.path.expanduser("~"), "Downloads")

print(f"Organizing: {folder}")

types = {
    "Pictures": [".jpg", ".jpeg", ".png", ".webp", ".gif"],
    "PDFs": [".pdf"],
    "Word": [".docx", ".doc"],
    "Excel": [".xlsx", ".xls"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"],
    "Zip": [".zip", ".rar"]
}

count = 0
for file in os.listdir(folder):
    full_path = os.path.join(folder, file)
    if os.path.isfile(full_path):
        ext = os.path.splitext(file)[1].lower()
        for folder_name, extensions in types.items():
            if ext in extensions:
                new_folder = os.path.join(folder, folder_name)
                os.makedirs(new_folder, exist_ok=True)
                try:
                    shutil.move(full_path, os.path.join(new_folder, file))
                    count += 1
                except:
                    pass
                break

print(f"Done! Organized {count} files!")
print("Thank you for using File Organizer!")
input("Press Enter to close...")