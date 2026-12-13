from pathlib import Path

FILE_CATEGORIES = {
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic"
    ],
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf"
    ],
    "Spreadsheets": [
        ".xls", ".xlsx", ".csv"
    ],
    "Presentations": [
        ".ppt", ".pptx", ".key"
    ],
    "Audio": [
        ".mp3", ".wav", ".aac", ".m4a", ".flac"
    ],
    "Videos": [
        ".mp4", ".mov", ".avi", ".mkv", ".m4v"
    ],
    "Archives": [
        ".zip", ".rar", ".tar", ".gz", ".7z"
    ],
    "Code": [
        ".py", ".java", ".js", ".html", ".css",
        ".cpp", ".c", ".json"
    ],
}

def get_category(file):
    extension = file.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"

def get_folder():
    home = Path.home()

    while True:
        print("\nChoose a folder to organize:")
        print("1 - Downloads")
        print("2 - Desktop")
        print("3 - Documents")
        print("4 - Custom Folder")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            folder = home / "Downloads"

        elif choice == "2":
            folder = home / "Desktop"

        elif choice == "3":
            folder = home / "Documents"

        elif choice == "4":
            folder_path = input(
                "\nEnter the folder path: "
            ).strip()

            if folder_path == "":
                print("Folder path cannot be empty.")
                continue

            folder = Path(folder_path).expanduser()

        else:
            print("Invalid option. Please choose a number from 1 to 4.")
            continue

        if not folder.exists():
            print("That folder does not exist.")
            continue

        if not folder.is_dir():
            print("That path is not a folder.")
            continue

        return folder

def preview_files(files):
    category_counts = {}

    for file in files:
        category = get_category(file)

        if category in category_counts:
            category_counts[category] += 1
        else:
            category_counts[category] = 1

    print(f"\nFound {len(files)} file(s) to organize:")
    print("--------------------------------")

    for category, count in category_counts.items():
        print(f"{category}: {count}")

    return category_counts

def get_unique_filename(destination_folder, file):
    destination_file = destination_folder / file.name

    if not destination_file.exists():
        return destination_file

    counter = 1

    while True:
        new_name = f"{file.stem}_{counter}{file.suffix}"
        destination_file = destination_folder / new_name

        if not destination_file.exists():
            return destination_file

        counter += 1

def get_confirmation(message):
    while True:
        answer = input(message).strip().lower()

        if answer == "yes":
            return True

        elif answer == "no":
            return False

        else:
            print("Please enter yes or no.")

print("\n================================")
print("        FILE ORGANIZER")
print("================================")

folder = get_folder()

print(f"\nSelected folder: {folder}")

files = [item for item in folder.iterdir() if item.is_file()]

if len(files) == 0:
    print("No files found to organize.")

else:
    preview_files(files)

    confirm = get_confirmation(
        "\nOrganize these files? (yes/no): "
    )

    if not confirm:
        print("Organization cancelled.")

    else:
        moved_count = 0
        renamed_count = 0
        error_count = 0
        organized_counts = {}

        for item in files:
            category = get_category(item)

            destination_folder = folder / category
            original_name = item.name

            try:
                destination_folder.mkdir(exist_ok=True)

                destination_file = get_unique_filename(
                    destination_folder, item
                )

                item.rename(destination_file)

                moved_count += 1

                if category in organized_counts:
                    organized_counts[category] += 1
                else:
                    organized_counts[category] = 1

                if original_name != destination_file.name:
                    renamed_count += 1
                    print(
                        f"Renamed: {original_name} -> "
                        f"{destination_file.name}"
                    )

                print(
                    f"Moved: {destination_file.name} -> {category}"
                )

            except OSError as error:
                error_count += 1
                print(
                    f"Could not move {original_name}: {error}"
                )

        print("\n================================")
        print("     ORGANIZATION COMPLETE")
        print("================================")

        print(f"\nFiles organized: {moved_count}")

        if renamed_count > 0:
            print(f"Files renamed:   {renamed_count}")

        if error_count > 0:
            print(f"Files not moved: {error_count}")

        print("\nFILES BY CATEGORY")
        print("--------------------------------")

        for category, count in organized_counts.items():
            print(f"{category}: {count}")

        print("\nYour files have been organized successfully.")