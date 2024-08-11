import os

def get_git_repo_url(git_config_path):
    with open(git_config_path, 'r') as file:
        for line in file:
            if line.strip().startswith('url = '):
                return line.strip().split(' = ')[1]
    return None

def scan_directories(parent_directory, output_folder):
    contains_git = []
    no_git_found = []

    # Only look at immediate subdirectories
    for entry in os.listdir(parent_directory):
        dir_path = os.path.join(parent_directory, entry)
        if os.path.isdir(dir_path) and entry != 'node_modules':
            git_path = os.path.join(dir_path, '.git')
            github_path = os.path.join(dir_path, '.github')
            if os.path.isdir(git_path) or os.path.isdir(github_path):
                repo_url = None
                if os.path.isdir(git_path):
                    git_config_path = os.path.join(git_path, 'config')
                    if os.path.isfile(git_config_path):
                        repo_url = get_git_repo_url(git_config_path)
                contains_git.append((dir_path, repo_url))
            else:
                no_git_found.append(dir_path)

    # Ensure the output folder exists
    os.makedirs(output_folder, exist_ok=True)

    # Writing to git-found.txt
    with open(os.path.join(output_folder, 'git-found.txt'), 'w') as f:
        for path, url in contains_git:
            if url:
                f.write(f"{path} - {url}\n")
            else:
                f.write(f"{path} - No URL found\n")

    # Writing to no-git-found.txt
    with open(os.path.join(output_folder, 'no-git-found.txt'), 'w') as f:
        for path in no_git_found:
            f.write(f"{path}\n")

if __name__ == "__main__":
    parent_directory = input("Enter the path to the parent directory: ")
    if os.path.isdir(parent_directory):
        output_folder = os.path.join(os.getcwd(), "output")
        scan_directories(parent_directory, output_folder)
        print(f"Results have been saved in the '{output_folder}' folder.")
    else:
        print("The provided path is not a valid directory. Please try again.")
