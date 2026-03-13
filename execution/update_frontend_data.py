import os
import glob
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP_DIR = os.path.join(BASE_DIR, '.tmp')
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

os.makedirs(FRONTEND_DIR, exist_ok=True)

def main():
    # Find latest JSON in .tmp/
    list_of_files = glob.glob(os.path.join(TMP_DIR, 'reddit_top_engagement_*.json'))
    if not list_of_files:
        print("No JSON files found in .tmp/")
        # Create an empty data file anyway so the frontend doesn't crash completely
        with open(os.path.join(FRONTEND_DIR, 'data.js'), 'w', encoding='utf-8') as f:
            f.write("const REDDIT_DATA = {};\n")
        return
        
    latest_file = max(list_of_files, key=os.path.getctime)
    print(f"Reading data from {latest_file}...")
    
    with open(latest_file, 'r', encoding='utf-8') as f:
        data = f.read()
        
    # Create the JS variable content
    js_content = f"const REDDIT_DATA = {data};\n"
    
    output_path = os.path.join(FRONTEND_DIR, 'data.js')
    
    # Write to frontend folder
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(js_content)
        
    print(f"Frontend data successfully updated at {output_path}")

if __name__ == "__main__":
    main()
