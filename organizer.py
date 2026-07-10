from pathlib import Path
import shutil

categories = {
    ".jpg": "images",
    ".jpeg": "images",
    ".bmp": "images",
    ".ico": "images",
    ".png": "images",
    ".webp": "images",
    ".avif": "images",
    ".gif": "images",
    ".svg": "images",
    ".mp4": "videos",
    ".mov": "videos",
    ".avi": "videos",
    ".webm": "videos",
    ".pdf": "documents",
    ".txt": "documents",
    ".doc": "documents",
    ".docx": "documents",
    ".xlsx": "documents",
    ".odt": "documents",
    ".mp3": "audio",
    ".wav": "audio",
    ".flac": "audio",
    ".ogg": "audio",
    ".zip": "archives",
    ".7z": "archives",
    ".rar": "archives",
    ".tar": "archives",
    ".gz": "archives",
    ".json": "data",
    ".xml": "data"
}

#print("================================")
#print("        FILE ORGANIZER          ")
#print("================================")

#def organize_directory(directory):
    #organized = False

    #if directory.exists() and directory.is_dir():
        #for path in directory.iterdir():
            #if path.is_file():
                #if path.suffix in categories:
                    #category = categories[path.suffix]
                    #destination = directory / category
                    #destination.mkdir(exist_ok=True)
                    
                    # Move the file here
                    #shutil.move(path, destination)
                    #organized = True

        #if not organized:
            #return print("Already organized")
        #else: 
            #print("Path exist, but it isnt a directory")
    #else:
        #return print("Directory not Found")


def organize_directory(directory):
    moved_files = 0

    if not directory.exists():
        return False, "Directory not found."

    if not directory.is_dir():
        return False, "Selected path is not a folder."

    for path in directory.iterdir():
        if path.is_file():
            extension = path.suffix.lower()

            if extension in categories:
                category = categories[extension]
                destination = directory / category
                destination.mkdir(exist_ok=True)

                shutil.move(str(path), str(destination))
                moved_files += 1

    if moved_files == 0:
        return True, "Folder is already organized."

    return True, f"Successfully organized {moved_files} file(s)."

def main():
    directory = Path(input("Enter your directory: "))

    organize_directory(directory)

if __name__ == "__main__":
    main()