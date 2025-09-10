import hashlib
import os
import json
import time

HASH_FILE = 'file_hashes.json'

def calculate_hash(file_path, hash_algo='sha256'):
    hash_func = hashlib.new(hash_algo)
    with open(file_path, 'rb') as f:
        while chunk := f.read(8192):
            hash_func.update(chunk)
    return hash_func.hexdigest()

def load_hashes():
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_hashes(hashes):
    with open(HASH_FILE, 'w') as f:
        json.dump(hashes, f, indent=4)

def monitor_files(file_paths, interval=10):
    hashes = load_hashes()

    while True:
        for file_path in file_paths:
            if not os.path.exists(file_path):
                print(f"File not found: {file_path}")
                continue

            current_hash = calculate_hash(file_path)
            old_hash = hashes.get(file_path)

            if old_hash is None:
                print(f"Tracking new file: {file_path}")
                hashes[file_path] = current_hash
            elif old_hash != current_hash:
                print(f"File changed: {file_path}")
                hashes[file_path] = current_hash
            else:
                print(f"No change: {file_path}")

        save_hashes(hashes)
        time.sleep(interval)

if __name__ == "__main__":
    # List files to monitor here
    files_to_monitor = [
        'example.txt',
        'another_file.txt'
    ]
    monitor_files(files_to_monitor, interval=30)
