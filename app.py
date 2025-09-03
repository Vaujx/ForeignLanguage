import os
import sys
import subprocess
from urllib.parse import quote

PROJECT_DIR = r"J:\Personal stuffs\JJ's projects\foreignwords"
VENV_DIR = os.path.join(PROJECT_DIR, 'venv')

def install_deps():
    if not os.path.exists(VENV_DIR):
        import venv
        venv.create(VENV_DIR, with_pip=True)
    
    if sys.platform == "win32":
        pip_path = os.path.join(VENV_DIR, 'Scripts', 'pip.exe')
    else:
        pip_path = os.path.join(VENV_DIR, 'bin', 'pip')
    
    subprocess.check_call([pip_path, 'install', 'selenium', 'webdriver-manager'])
    print("Dependencies installed in the virtual environment.")
    print("Please activate the virtual environment and run the script again.")
    print(f"For Windows: {VENV_DIR}\\Scripts\\activate.bat")
    print("Then, run the script with: python your_script_name.py")
    sys.exit(0)

print("Welcome to the Video Title Translator CLI.")
print("Commands:")
print("  install - Install dependencies in the project virtual environment.")
print("  folder <directory> - Process videos in the given directory.")
print("  quit - Exit the program.")

while True:
    cmd = input("> ").strip()
    if not cmd:
        continue
    
    parts = cmd.split(maxsplit=1)
    command = parts[0].lower()
    
    if command == "install":
        install_deps()
    
    elif command == "folder":
        if len(parts) < 2:
            print("Please provide a directory path.")
            continue
        directory = parts[1]
        if not os.path.isdir(directory):
            print("Invalid directory.")
            continue
        
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from webdriver_manager.chrome import ChromeDriverManager
        except ImportError:
            print("Dependencies not installed or not in virtual environment. Run 'install' first and activate the venv.")
            continue
        
        # Setup browser
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        
        media_extensions = {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.mp3'}
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f)) and os.path.splitext(f)[1].lower() in media_extensions]
        
        for file in files:
            base, ext = os.path.splitext(file)
            if not base:
                continue
            
            encoded_text = quote(base)
            url = f"https://translate.google.com/?sl=auto&tl=en&text={encoded_text}&op=translate"
            driver.get(url)
            
            try:
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "HwtZe")))
                output_element = driver.find_element(By.CLASS_NAME, "HwtZe")
                translated = output_element.text.strip()
                if translated:
                    new_name = translated + ext
                    old_path = os.path.join(directory, file)
                    new_path = os.path.join(directory, new_name)
                    os.rename(old_path, new_path)
                    print(f"Renamed '{file}' to '{new_name}'")
                else:
                    print(f"Translation failed for '{file}'")
            except Exception as e:
                print(f"Error processing '{file}': {e}")
        
        driver.quit()
        print("Processing complete.")
    
    elif command == "quit":
        break
    
    else:
        print("Unknown command.")