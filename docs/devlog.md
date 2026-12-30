
# Development Log

Here I track development progress, updates, challenges and other stuff learnt throughout this project. 


## Table of Contents

- [Project Initialization](#project-initialization)
- [Update 1 - Directory Scanning](#update-1---directory-scanning)
- [Update 2 - Category Scanning & Folder Creation](#update-2---category-scanning--folder-creation)


## Project Initialization
**Date**: 25 December, 2026

### Objectives

- Establish the project structure.
- Initialize Git version control.
- Define project requirements.
- Set up technical documentation.

### Implementation

- N/A

### Problems and Solutions

- N/A

### Stuff Learned

- N/A

### Next Steps

- Research important python topics required to succeed in this project. 
- Implement starter code. 


## Update 1 - Directory Scanning
**Date**: 28 December, 2026

### Objectives

- added directory scanning using pathlib
- generally add more features and better code

### Implementation

- added directory verifying scanning
- prints directory after its verified

### Problems and Solutions

**Problems:**
- using read_text() to check if directory entered by the user exists and got permission errors returned.

**Solutions:**
- using exists() to check existence of directory, which worked. 

### Stuff Learned

- pathlib functions have different use cases

### Next Steps

- Implement more features, such as organizations and improve scanning.
- Improve user experience. 

## Update 2 - Category Scanning & Folder Creation

**Date**: 28-29 December, 2026

### Objectives

- Improve directory scanning and file detection.
- Categorize files based on their extensions.
- Automatically create folders for detected file categories.
- Resolve Git tracking issues involving local test files.
- Improve code documentation and readability.

### Implementation

- Added a file counter and empty directory detection.
- Created an extension dictionary and implemented file categorization.
- Standardized file extensions and assigned unknown types to `Others`.
- Implemented dynamic folder creation with user confirmation.
- Added a module docstring.


### Problems and Solutions

**Problems:**

- Duplicate categories and inconsistent file extension capitalization.
- Potential errors when creating existing directories.
- Test files remained tracked despite being added to `.gitignore`.

**Solutions:**

- Used sets to remove duplicates and `lower()` to standardize extensions.
- Used `mkdir(exist_ok=True)` to handle existing directories.
- Learned to untrack files using `git rm --cached`.

### Stuff Learned

- Dictionaries, lists, sets, and their operations.
- File extension extraction and directory creation using `pathlib`.
- Function parameters and return types.
- Git tracking and `.gitignore` behaviour. Did not work for some reason. Need to research this. 
- Making directories within functions. 

### Next Steps

- Refactor existing functions.
- Implement file movement and duplicate filename handling.
- Add function to move the contents of a path into the categorized folders. 

#### Future Tasks

- add while loops to keep the code running
- improve error handling
