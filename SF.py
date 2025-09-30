from pathlib import Path

def search_file(filename, search_path='.', search_subdirs=True):
    path = Path(search_path)
    results = []
    
    try:  
        base_filename = path(filename).stem if '.' in filename else filename

        if search_subdirs:
            all_files = path.rglob('*')
        else:
            all_files = path.glob('*')


        for file in all_files:
            if file.is_file() and file.stem.lower() == base_filename.lower():
                results.append(file)

        return results
    
    except PermissionError as e:
        print(f"Permission denied: {e}")
        return results
    except Exception as e:
        print(f"An error occurred: {e}")
        return results
    

def main():
    print("=" *50)
    print("Sf")
    print("=" *50)

    filename = input("Enter the filename to search for: ").strip()

    search_path = input("Enter the directory to search in (default is current directory): ").strip()
    if not search_path:
        search_path = '.'

    subdirs_choice = input("search in sub folders(y/n)").strip().lower()
    search_subdirs = subdirs_choice in ['yes', 'no', 'y', 'n']

    print("&&searching is load&&")


    results = search_file(filename, search_path, search_subdirs)

    if results:
        print(f"\n result {len(results)} there is file:")

        for i, file_path in enumerate(results, 1):
            print(f"{i}. {file_path.absolute()}")
            print(f"   extinion: {file_path.suffix}")
            print(f"  volume: {file_path.stat().st_size} byte")
            print()

    else:
        print("there is no file::")

    
if __name__ == "__main__":
    main()