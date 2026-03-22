import random
from pathlib import Path

def create_random_files(directory: str, num_files: int = 10, file_length: int = 8):
    dir_path = Path(directory)

    dir_path.mkdir(parents=True, exist_ok=True)
    letters_and_digits = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    created_files = []
    for _ in range(num_files):
        random_name = ''.join(random.choice(letters_and_digits) for _ in range(file_length))
        file_path = dir_path / f"{random_name}.txt"
        file_path.touch()
        created_files.append(file_path)
    for file in created_files:
        print(file.absolute())
if __name__ == "__main__":
    target_directory = "/home/user/random_files"
    create_random_files(target_directory)