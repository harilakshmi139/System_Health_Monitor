import os
import shutil
from datetime import datetime


# 1. Check disk usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    return total, used, free


# 2. Calculate folder size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)
            except (PermissionError, OSError):
                continue

    return total_size


# 3. Find largest files
def largest_files(path, n):
    file_list = []

    for root, dirs, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))
            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)

    return file_list[:n]


# 4. Convert bytes into readable format
def human_size(num_bytes):
    size = float(num_bytes)

    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} PB"


# 5. Main program
def main():

    path = input("Enter folder path (Press Enter for current folder): ").strip()

    if not path:
        path = os.getcwd()

    path = os.path.abspath(path)

    if not os.path.isdir(path):
        print("Error: Folder does not exist!")
        return

    total, used, free = disk_usage(path)
    folder = folder_size(path)
    largest = largest_files(path, 5)

    now = datetime.now()

    print("\n===== SYSTEM HEALTH REPORT =====")
    print("Date:", now.strftime("%Y-%m-%d %H:%M:%S"))

    print("\nDISK INFORMATION")
    print("Total:", human_size(total))
    print("Used:", human_size(used))
    print("Free:", human_size(free))

    print("\nFOLDER SIZE")
    print(human_size(folder))

    print("\nTOP 5 LARGEST FILES")

    for size, file_path in largest:
        print(human_size(size), "-", file_path)

    # 6. Save summary in log file
    free_percent = (free / total) * 100

    with open("health_log.txt", "a") as log:
        log.write(
            f"{now} | Free Disk: {free_percent:.2f}% | "
            f"Folder Size: {human_size(folder)}\n"
        )

    print("\nReport saved successfully!")
    print("Check health_log.txt")


# 7. Run the program
if __name__ == "__main__":
    main()