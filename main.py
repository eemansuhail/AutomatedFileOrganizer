"""
Automated File Organizer

Author: Eeman Suhail
Started: 25 December, 2026

Description: A Python script that automatically scans a user-specified
directory, categorizes files based on their extensions,
and moves them into corresponding folders.

"""

from pathlib import Path

# path
#C:\Users\eeman\Desktop\Coding Projects\AutomatedFileOrganizer\test-files

# categories 
EXTENSIONS = {

    "Images": [".jpg", ".png", ".jpeg", ".gif", ".webp"],
    "Documents": [".docx", ".pdf", ".txt", ".md", "doc", "odt",
                    ".pptx", ".ppt", ".tmp"],
    "Archives": [".zip", ".rar", ".7z", ".gz"],
    "Spreadsheets": [".xlsx", "xls", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".aac", "m4a", ".wav", ".flac"],
    "Disc": [".iso"],
    "Applications": [".exe", ".msi", ".app"],
    "SourceCode": [".py", ".java", ".c", ".cs", ".cpp", ".js"],
    "Others": []
    
}  

def make_dir(category: str, base_path: Path) -> str:

    folder_name = category # setting folder name 
    new_folder = base_path / folder_name # creating new folder `originalpath\newfolder`

    new_folder.mkdir(exist_ok = True)

    return Path("test-files/Documents")


def categorize_files(extension: str) -> str:

    for category, file_types in EXTENSIONS.items():

        if extension in file_types:

            return category

    return "Others"


def main() -> None:

    # Get User's Target Directory
    
    userinput = input("Please enter the path to your directory: \n")
    target_path = Path(userinput)

    try: # if the directory exists...

        content = target_path.exists()
        print("Directory found! \n")

        file_count = 0

        # list the file names + file count
        for i in target_path.iterdir():

            file_count = file_count + 1
            print(i.name)

        print("\nNumber of files: ", file_count)

        # if the file count is 0, display related message
        if file_count == 0:

            print("Directory is empty!")  

        category_list = []

        # categorize files according to folder contents
        for file_path in target_path.iterdir():

            if file_path.is_file():

                # recieving corresponding categories 
                category = categorize_files(file_path.suffix.lower()) 

                category_list.append(category) # adding categories to the list

                print(f"{file_path.name} -> {category}")

        category_list = set(category_list)
        category_list = list(category_list)

    
        userinput = str(input("Would you like to create a new folder to categorize the files? (y/n)"))

        # create corresponding folders
        if userinput == "y" or userinput == "yes":

                for category in category_list:

                    make_dir(category, target_path)


    except FileNotFoundError:

        print("Directory does not exist")

if __name__ == "__main__":
    main()

