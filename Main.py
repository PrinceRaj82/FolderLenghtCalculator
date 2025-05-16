import os
import subprocess
import datetime
from tqdm import tqdm
import sys

def get_video_duration(filepath):
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", filepath],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT
        )
        return float(result.stdout)
    except:
        return 0

def format_duration(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    sec = int(seconds % 60)
    return f"{hours:02}:{minutes:02}:{sec:02}"

def print_metadata_header():
    author = "Rajkumar Prince"
    version = "v1.0.0"
    github = "https://github.com/PrinceRaj82/video-duration-analyzer"
    run_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\033[1;36m🎬 VIDEO DURATION ANALYZER - {}".format(version))
    print("="*50 + "\033[0m\n")
    print(f"👤 Author        : \033[1;32m{author}\033[0m")
    print(f"📅 Run Date      : \033[1;33m{run_date}\033[0m")
    print(f"🌐 GitHub        : \033[4;34m{github}\033[0m\n")

def print_summary_ui(folder_path, ignored_paths, folder_durations, total_duration, total_videos):
    duration_hms = format_duration(total_duration)
    day_duration = str(datetime.timedelta(seconds=int(total_duration))) if total_duration >= 86400 else "----"

    print("\033[1;36m" + "="*30 + "\033[0m")
    print("VIDEO DURATION ANALYZER")
    print("="*30 + "\033[0m")

    print("\n📁 Per-Folder Duration:")
    print("-"*30)
    for folder, duration in folder_durations.items():
        print(f"{os.path.basename(folder):<35} - {format_duration(duration)}")

    print("\n\033[1;36m" + "-"*50 + "\033[0m")
    print(f"🎞️  Total Videos  : \033[1;35m{total_videos}\033[0m")
    print(f"📊 In Hours      : \033[1;35m{duration_hms}\033[0m")
    print(f"⏱️  In Days       : \033[1;90m{day_duration}\033[0m")
    print(f"📁 Scanned folder: {folder_path}\n")

    if ignored_paths:
        print("🗃️ Ignored paths:")
        for p in ignored_paths:
            print(f"  - {p}")

    print("\n\033[1;36m" + "="*50)
    print("\033[1;32m        Thanks for using! Have a great day 😊")
    print("\033[1;36m" + "="*50 + "\033[0m")

if __name__ == "__main__":
    try:
        print_metadata_header()

        root_folder = input("\n📂 Enter folder path to scan: ").strip()

        ignore_choice = input("\n🛑 Do you want to ignore any folders or videos? (yes/no)\n→ ").strip().lower()
        ignored = []
        if ignore_choice == 'yes':
            print("📁 Enter paths (relative or full) to ignore. Type 'done' when finished:")
            while True:
                p = input("→ Ignore path: ").strip()
                if p.lower() == 'done':
                    break
                if os.path.exists(p):
                    ignored.append(os.path.abspath(p))
                    print(f"✅ Ignoring: {p}")
                else:
                    print("❌ Invalid path. Please try again.")

        folder_durations = {}
        total_duration = 0
        total_videos = 0

        for root, dirs, files in os.walk(root_folder):
            if any(os.path.abspath(root).startswith(ig) for ig in ignored):
                continue

            folder_total = 0
            folder_videos = []
            for file in files:
                if file.lower().endswith((".mp4", ".mkv", ".avi", ".mov")):
                    full_path = os.path.join(root, file)
                    if any(os.path.abspath(full_path).startswith(ig) for ig in ignored):
                        continue
                    folder_videos.append(full_path)

            for video in tqdm(folder_videos, desc=f"🔍 Scanning: {os.path.basename(root)}", leave=False):
                duration = get_video_duration(video)
                folder_total += duration
                total_duration += duration
                total_videos += 1

            if folder_videos:
                folder_durations[root] = folder_total

        print_summary_ui(root_folder, ignored, folder_durations, total_duration, total_videos)

    except KeyboardInterrupt:
        # Graceful exit on Ctrl+C, print thank you message
        print("\n\n\033[1;36m" + "="*50)
        print("\033[1;32m        Thanks for using! Have a great day 😊")
        print("\033[1;36m" + "="*50 + "\033[0m")
        sys.exit(0)
