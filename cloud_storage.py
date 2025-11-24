import os
import shutil

# Folder where files will be stored
STORAGE_FOLDER = "storage"

# Create the storage folder if it doesn't exist
os.makedirs(STORAGE_FOLDER, exist_ok=True)

def upload_file(source_path):
    """Uploads a file to the storage folder"""

    if not os.path.exists(source_path):
        print("❌ File not found on your computer!")
        return

    filename = os.path.basename(source_path)
    destination = os.path.join(STORAGE_FOLDER, filename)

    shutil.copy(source_path, destination)
    print(f"✅ Uploaded: {filename} into storage/")


def download_file(filename, download_path):
    """Downloads a file from storage to a given folder"""

    file_path = os.path.join(STORAGE_FOLDER, filename)

    if not os.path.exists(file_path):
        print("❌ File not found inside storage!")
        return

    shutil.copy(file_path, download_path)
    print(f"⬇️ Downloaded: {filename} to {download_path}")


def list_files():
    """Lists all files inside storage folder"""

    files = os.listdir(STORAGE_FOLDER)

    if not files:
        print("📂 Storage is empty.")
    else:
        print("\n📁 Files inside cloud storage:")
        for f in files:
            print(" -", f)


# -------------------------
# MENU / MAIN PROGRAM
# -------------------------
while True:
    print("\n=== Mini Cloud Storage (Python Only) ===")
    print("1. Upload file")
    print("2. List stored files")
    print("3. Download file")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        path = input("Enter full file path to upload: ")
        upload_file(path)

    elif choice == "2":
        list_files()

    elif choice == "3":
        filename = input("Enter filename to download: ")
        dest = input("Enter destination folder: ")
        download_file(filename, dest)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("❌ Invalid choice, try again!")
