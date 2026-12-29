from pathlib import Path

def main() -> None:

    # Get User's Target Directory
    
    Userinput = input("Please enter the path to your directory: \n")
    target_path = Path(Userinput)

    try:

        content = target_path.exists()
        print("Directory found! \n")

        for item in target_path.iterdir():

            print(item.name)
    
    except FileNotFoundError:

        print("Directory does not exist")

    

if __name__ == "__main__":
    main()

