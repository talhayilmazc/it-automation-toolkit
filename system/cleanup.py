import os
import shutil

def clear_temp():
    temp_path = os.getenv("TEMP")
    if temp_path:
        shutil.rmtree(temp_path, ignore_errors=True)
        os.makedirs(temp_path, exist_ok=True)
        print("Temporary files cleaned.")
