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
    # print(directory_sizes)

for path,size in directory_sizes:
    size_gb = round(size/(1024**3))
    print(size_gb)
    if size_gb > 1:
        print(f"{path}-{size_gb:10.2f}\n")

find_large_directories("C:\\")

print(directory_sizes)