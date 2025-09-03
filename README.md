# ForeignLanguage
A lightweight Python app that automatically translates and renames video files (MP4 or similar formats) into English using Selenium and Google Translate. The program scans a chosen folder, detects non-English titles, and replaces them with their English translations.

## Features
- Works only on video files (`.mp4` and similar).
- Uses **Google Translate** via Selenium for precise translation.
- Automatically renames all non-English video titles to English.
- Easy setup with a built-in `install` command.
- User-friendly `.bat` launcher with only 3 commands.

---

## ▶ Usage Instructions

1. Run `app.bat`.  
   You will see three available commands:

   - **install** → Creates a virtual environment and installs all dependencies automatically.  
   - **folder `<path>`** → Set the folder containing your video files. Example:  
     ```bash
     folder J:\Animes\!anime
     ```  
     The program will rename all video files in that folder to English.
   - **exit** → Closes the program.

---

## Requirements
- Python 3.9+  
- Google Chrome (latest version)  
- ChromeDriver (matching your Chrome version)

The `install` command will automatically install all necessary Python dependencies inside a virtual environment.

---

## ⚠️ Notes
- The program only processes video files (`.mp4` or similar). Other file types will be ignored.  
- Internet connection is required since it relies on **Google Translate**.  
- File renaming is automatic — make backups if necessary before running.

---

## License & Rights
This project is provided **"as is"** without any warranty.  
- You are free to use, modify, and share the code.  
- The author is **not responsible** for any issues, file loss, or errors caused by the program.  
- Google Translate is a third-party service, and its usage is subject to Google’s terms of service.  
- By using this program, you agree to take responsibility for your own usage.

---

## Contribution
Pull requests and suggestions are welcome! If you find bugs or want to improve functionality, feel free to open an issue or submit changes.
