import os
import numpy as np

def load_X():
    parts = []
    i = 1
    while True:
        part_path = f'model/X.txt.part{i}.npy'
        if os.path.exists(part_path):
            parts.append(np.load(part_path))
            i += 1
        else:
            break
            
    if not parts:
        i = 1
        while True:
            part_path = f'X.txt.part{i}.npy'
            if os.path.exists(part_path):
                parts.append(np.load(part_path))
                i += 1
            else:
                break
                
    if parts:
        return np.concatenate(parts, axis=0)
        
    if os.path.exists('model/X.txt.npy'):
        return np.load('model/X.txt.npy')
    elif os.path.exists('X.txt.npy'):
        return np.load('X.txt.npy')
        
    raise FileNotFoundError("Could not find model/X.txt.part*.npy or model/X.txt.npy")

def save_X(X, num_parts=3):
    chunk_size = int(np.ceil(len(X) / num_parts))
    base_dir = 'model' if os.path.exists('model') else '.'
    for i in range(num_parts):
        start = i * chunk_size
        end = min((i + 1) * chunk_size, len(X))
        part_X = X[start:end]
        np.save(os.path.join(base_dir, f'X.txt.part{i+1}.npy'), part_X)
    print(f"Saved X split into {num_parts} parts in {base_dir}/")

def reconstruct_file(filepath):
    if os.path.exists(filepath):
        return
        
    parts = []
    i = 1
    while True:
        part_path = f"{filepath}.part{i}"
        if os.path.exists(part_path):
            parts.append(part_path)
            i += 1
        else:
            break
            
    if parts:
        print(f"Reconstructing {filepath} from {len(parts)} parts...")
        parent = os.path.dirname(filepath)
        if parent and not os.path.exists(parent):
            os.makedirs(parent)
        with open(filepath, 'wb') as outfile:
            for part in parts:
                with open(part, 'rb') as infile:
                    outfile.write(infile.read())
    else:
        print(f"Warning: {filepath} does not exist and no parts ({filepath}.part*) were found.")

def split_file(filepath, num_parts=2):
    if not os.path.exists(filepath):
        print(f"Error: {filepath} does not exist to split.")
        return
    file_size = os.path.getsize(filepath)
    chunk_size = int(np.ceil(file_size / num_parts))
    print(f"Splitting {filepath} (size: {file_size} bytes) into {num_parts} parts (chunk size: {chunk_size} bytes)...")
    with open(filepath, 'rb') as infile:
        for i in range(num_parts):
            part_path = f"{filepath}.part{i+1}"
            chunk = infile.read(chunk_size)
            if not chunk:
                break
            with open(part_path, 'wb') as outfile:
                outfile.write(chunk)
