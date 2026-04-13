import os
import shutil


def organize_files(folder_path):
    """Move files into category folders based on extension."""
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Audio": [".mp3", ".wav"],
        "Others": []
    }

    if not os.path.isdir(folder_path):
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    summary = {
        "moved": 0,
        "by_category": {category: 0 for category in file_types.keys()},
    }

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1].lower()
            destination_category = "Others"

            for folder, extensions in file_types.items():
                if ext in extensions:
                    destination_category = folder
                    break

            dest_folder = os.path.join(folder_path, destination_category)
            os.makedirs(dest_folder, exist_ok=True)
            destination_path = os.path.join(dest_folder, file)

            # Prevent accidental overwrite if duplicate names exist.
            if os.path.exists(destination_path):
                base, ext = os.path.splitext(file)
                index = 1
                while True:
                    candidate = os.path.join(dest_folder, f"{base}_{index}{ext}")
                    if not os.path.exists(candidate):
                        destination_path = candidate
                        break
                    index += 1

            shutil.move(file_path, destination_path)
            summary["moved"] += 1
            summary["by_category"][destination_category] += 1

    return summary


def main():
    print("=== File Organizer by Extension ===\n")
    folder = input("Enter folder path: ")

    try:
        result = organize_files(folder)
        print("Files organized successfully!")
        print(f"Total moved: {result['moved']}")
    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()