# Project Notes

This document contains technical concepts, research, useful references, and observations gathered throughout the development of this project. It will be updated as the project progresses.

## VSCODE Notes

- To allow user input while running code, run the file within the terminal instead of outside. 

- Use `set()` to hold such as:
`make_dir = set()`

**list**: ordered set of collection that allows duplicates
**set**: unordered collection of unique elements

To remove duplicates from a list, convert to set then back to list again. 

`.add` to add item to a set
`in` to check whether item exists
`not in` checks whether an item does not exist

#### Creating New Directory

`folder_name = category`
`new_folder = base_path / folder_name`
`new_folder.mkdir(exist_ok = True)`

## Pathlib

The iterating and searching through dictionary: 

```
for category, thing in dictionary.items():

        if thing in dictionary.items():

            return dictionary.items(category)

    return aDictionaryCategory

```

## Things to research

- `.gitignore`