 === Search File Tool (Python) ===

A simple Python script to search for files by name in the system.
It uses the **pathlib** library to handle paths and files.

---

## Features

* Search files by name
* Support searching in:

  * Current folder only
  * Recursively in all subfolders
* Display:

  * Full absolute path
  * File extension
  * File size (in bytes)
* Handles permission errors safely
* Works on **Windows, Linux, and macOS**

---

## Requirements

* Python **3.7** or higher
* No external libraries required

---

## Usage

1. Save the script as:

   ```
   search_file.py
   ```
2. Run from terminal (Linux/Mac) or PowerShell (Windows):

   ```bash
   python search_file.py
   ```
3. Follow the prompts:

   * Enter the filename (example: `report.pdf`)
   * Enter the directory to search in (default: current directory `"."`)
   * Choose whether to search in subfolders (`y/n`)

---

## Example

### Example 1: Search in current folder only

```
==================================================
Sf
==================================================
Enter the filename to search for: report.pdf
Enter the directory to search in (default is current directory):
search in sub folders(y/n) n
&&searching is load&&

result 1 there is file:
1. /home/user/report.pdf
   extension: .pdf
   size: 12400 bytes
```

---

### Example 2: Recursive search

```
==================================================
Sf
==================================================
Enter the filename to search for: notes
Enter the directory to search in (default is current directory): /home/user/Documents
search in sub folders(y/n) y
&&searching is load&&

result 2 there is file:
1. /home/user/Documents/notes.txt
   extension: .txt
   size: 520 bytes

2. /home/user/Documents/projects/notes.docx
   extension: .docx
   size: 18200 bytes
```
