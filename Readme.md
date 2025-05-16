# 📘 Video Duration Analyzer

🎬 Video Duration Analyzer is a powerful command-line tool built in Python that recursively scans a folder, calculates the total duration of video files, and summarizes the results in a structured, colorful output. It supports per-folder breakdowns and allows users to exclude specific files or folders from the scan.

## ✨ Features

- 🕵️‍♂️ Recursively scans video files (.mp4, .mkv, .avi, .mov)
- 📂 Per-folder video duration breakdown
- ⏳ Total duration in hours and days
- 🚫 Ignore specific folders or files during scan
- 📉 Clean, colorful, and readable terminal UI
- 🎉 Graceful exit on interruption (Ctrl+C)

## 🛠️ Prerequisites
- Python 3.6+
- ffmpeg installed and added to system PATH (for ffprobe)
- tqdm library (for progress bar)

 Install tqdm if you haven't:
```
pip install tqdm
pip install ffmpeg
```
## 🚀 Getting Started

1. Clone the repository
```
git clone https://github.com/PrinceRaj82/video-duration-analyzer
cd video-duration-analyzer
```
 2. Run the script
```
python main.py
```
### You will be prompted to:

- Enter the folder path to scan

- Optionally specify folders/files to ignore

## 🧪 Example Usage
```
🎬 VIDEO DURATION ANALYZER - v1.0.0
==================================================

👤 Author        : Rajkumar Prince
📅 Run Date      : 2025-05-16 13:03:54
🌐 GitHub        :https://github.com/PrinceRaj82/video-duration-analyzer

📂 Enter folder path to scan: /Users/yourname/Videos

🛑 Do you want to ignore any folders or videos? (yes/no)
→ yes
→ Ignore path: /Users/yourname/Videos/temp
→ Ignore path: done

```
## 📦 Output Example
```
📁 Per-Folder Duration:
--------------------------------
Movies                           - 01:45:30
Series                           - 10:23:54

--------------------------------------------------
🎞️  Total videos  : 23
📊 in hours      : 12:09:24
⏱️  in days       : 0:12:09
📁 Scanned folder: /Users/yourname/Videos

🗃️ Ignored paths:
  - /Users/yourname/Videos/temp

==================================================
        Thanks for using! Have a great day 😊
==================================================

```

## 📂 File Structure
```
video-duration-analyzer/
├── main.py   # Main script
├── GUi.py   # for gui usages
├── README.md                    # Documentation
├── requirements.txt             # Dependencies (optional)
└── assets/
    └── banner.png               # (Optional) Header image

```

## 🙋‍♂️ Contributing
Want to improve the tool? PRs are welcome!

### Steps:
1. Fork the repo

2. Create your feature branch: git checkout -b feature/YourFeature

3. Commit your changes: git commit -am 'Add some feature'

4. Push to the branch: git push origin feature/YourFeature

5. Open a Pull Request

## 🐛 Issues & Feedback
If you encounter any bugs or have suggestions, please open an issue.

## 📜 License
This project is licensed under the MIT License.

# 📬 Connect with the Author
GitHub: @rajkumarprince

Portfolio: Rajkumar-prince.netlify.app

