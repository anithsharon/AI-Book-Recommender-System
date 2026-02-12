import os

def print_tree(base_path, prefix=""):
    for root, dirs, files in os.walk(base_path):
        # Modify dirs in-place to skip unwanted folders
        dirs[:] = [d for d in dirs if d not in ('node_modules', '.git', '.next')]

        # Skip paths containing '/server/' in any part
        if '/server/' in root.replace('\\', '/'):
            continue

        # Print the root folder as part of the tree structure
        print(f"{prefix}{os.path.basename(root)}/")

        # Print the files in the current folder
        for file in files:
            print(f"{prefix}  ├── {file}")

# Example usage
project_folder = '/mnt/c/Users/John Abish/MarketPlace/New_Build'
print_tree(project_folder)
