import os
import subprocess
import datetime
import threading
import json
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tqdm import tqdm
import xlsxwriter

cancel_analysis = False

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

def export_to_json(data, folder_path):
    with open(os.path.join(folder_path, "report.json"), "w") as f:
        json.dump(data, f, indent=4)

def export_to_excel(data, folder_path):
    filepath = os.path.join(folder_path, "report.xlsx")
    workbook = xlsxwriter.Workbook(filepath)
    worksheet = workbook.add_worksheet("Durations")

    worksheet.write("A1", "Folder")
    worksheet.write("B1", "Duration")

    row = 1
    for folder, duration in data["folder_durations"].items():
        worksheet.write(row, 0, os.path.basename(folder))
        worksheet.write(row, 1, format_duration(duration))
        row += 1

    worksheet.write(row + 1, 0, "Total Videos")
    worksheet.write(row + 1, 1, data["total_videos"])

    worksheet.write(row + 2, 0, "Total Duration (HH:MM:SS)")
    worksheet.write(row + 2, 1, format_duration(data["total_duration"]))

    workbook.close()

def analyze_videos(folder_path, exclude_keywords, result_text, progress_bar):
    global cancel_analysis
    cancel_analysis = False

    folder_durations = {}
    total_duration = 0
    total_videos = 0
    result_text.delete("1.0", tk.END)

    metadata = f"\n🎬 VIDEO DURATION ANALYZER - v1.0.0\n"
    metadata += f"👤 Author       : Rajkumar Prince\n"
    metadata += f"📅 Run Date     : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    metadata += f"🌐 GitHub       : https://github.com/rajkumarprince/video-duration-analyzer\n"
    metadata += "==================================================\n"
    result_text.insert(tk.END, metadata + "\n")

    exclude_keywords = [kw.strip().lower() for kw in exclude_keywords.split(",") if kw.strip()]

    for root, _, files in os.walk(folder_path):
        if any(keyword in root.lower() for keyword in exclude_keywords):
            continue

        folder_total = 0
        folder_videos = [os.path.join(root, f) for f in files if f.lower().endswith((".mp4", ".mkv", ".avi", ".mov"))]

        for video in tqdm(folder_videos, desc=f"Scanning: {os.path.basename(root)}", leave=False):
            if cancel_analysis:
                result_text.insert(tk.END, "\n❌ Analysis cancelled by user.\n")
                return
            duration = get_video_duration(video)
            folder_total += duration
            total_duration += duration
            total_videos += 1

        if folder_videos:
            folder_durations[root] = folder_total

    result_text.insert(tk.END, "\n📁 Per-Folder Duration:\n")
    for folder, duration in folder_durations.items():
        result_text.insert(tk.END, f"{os.path.basename(folder):<35} - {format_duration(duration)}\n")

    day_duration = str(datetime.timedelta(seconds=int(total_duration))) if total_duration >= 86400 else "----"

    result_text.insert(tk.END, f"\n🎞️  Total videos  : {total_videos}\n")
    result_text.insert(tk.END, f"📊 in hours      : {format_duration(total_duration)}\n")
    result_text.insert(tk.END, f"⏱️  in days       : {day_duration}\n")
    result_text.insert(tk.END, f"📁 Scanned folder: {folder_path}\n")

    data = {
        "folder_durations": folder_durations,
        "total_duration": total_duration,
        "total_videos": total_videos
    }
    export_to_json(data, folder_path)
    export_to_excel(data, folder_path)

    result_text.insert(tk.END, "\n\n✅ Reports saved as report.json and report.xlsx\n")
    result_text.insert(tk.END, "\n==================================================\n")
    result_text.insert(tk.END, "        Thanks for using! Have a great day 😊\n")
    result_text.insert(tk.END, "==================================================\n")

def browse_folder(entry):
    folder = filedialog.askdirectory()
    if folder:
        entry.delete(0, tk.END)
        entry.insert(0, folder)

def start_analysis_thread(folder_entry, keyword_entry, result_text, progress_bar):
    folder = folder_entry.get()
    if not folder or not os.path.exists(folder):
        messagebox.showerror("Error", "Please select a valid folder.")
        return
    threading.Thread(target=analyze_videos, args=(folder, keyword_entry.get(), result_text, progress_bar), daemon=True).start()

def stop_analysis():
    global cancel_analysis
    cancel_analysis = True

def create_gui():
    root = tk.Tk()
    root.title("Video Duration Analyzer")
    root.geometry("750x650")
    root.configure(bg="#e8f0fe")

    style = ttk.Style()
    style.configure("TButton", padding=6, relief="flat", background="#4CAF50", foreground="white", font=("Arial", 10, "bold"))

    tk.Label(root, text="Select Folder:", font=("Arial", 12, "bold"), bg="#e8f0fe").pack(pady=5)
    folder_entry = tk.Entry(root, width=60, font=("Arial", 10))
    folder_entry.pack(pady=5)
    ttk.Button(root, text="Browse", command=lambda: browse_folder(folder_entry)).pack()

    tk.Label(root, text="Exclude Keywords (comma-separated):", font=("Arial", 12, "bold"), bg="#e8f0fe").pack(pady=5)
    keyword_entry = tk.Entry(root, width=60, font=("Arial", 10))
    keyword_entry.pack(pady=5)

    btn_frame = tk.Frame(root, bg="#e8f0fe")
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="Start Analysis", command=lambda: start_analysis_thread(folder_entry, keyword_entry, result_text, None)).pack(side=tk.LEFT, padx=10)
    tk.Button(btn_frame, text="Stop Analysis", fg="white", bg="#d32f2f", font=("Arial", 10, "bold"), command=stop_analysis).pack(side=tk.LEFT)

    result_text = tk.Text(root, wrap="word", height=25, font=("Courier New", 10))
    result_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    root.mainloop()

if __name__ == "__main__":
    create_gui()