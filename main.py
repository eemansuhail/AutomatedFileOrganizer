from pathlib import Path

def main() -> None:

    # Get User's Target Directory
    
    Userinput = input("Please enter the path to your directory: \n")
    target_path = Path(Userinput)

    try:

        content = target_path.exists()
        print("Directory found! \n")

        file_count = 0

        for i in target_path.iterdir():

            file_count = file_count + 1
            print(i.name)

            
        print("\nNumber of files: ", file_count)

        if file_count == 0:

            print("Directory is empty!")

        
    
    except FileNotFoundError:

        print("Directory does not exist")

    

if __name__ == "__main__":
    main()

