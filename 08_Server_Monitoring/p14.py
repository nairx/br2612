import os 
def get_directory_size(path):
    total_size=0
    for root,dirs,files in os.walk(path):
        for file in files:
            file_path = os.path.join(root,file)
            total_size += os.path.getsize(file_path)
    return total_size

directory_sizes = []
def find_large_directories(path):
    for root,dirs,files in os.walk(path):
        for directory in dirs:
            dir_path = os.path.join(root,directory)
            size = get_directory_size(dir_path)
            directory_sizes.append((dir_path,size))
        dirs.clear()

find_large_directories("C:\\")

for path,size in directory_sizes:
    size_gb = size/(1024**3)
    if float(size_gb) > 0.1:
        print(f"{path} - {size_gb:.2f} GB")