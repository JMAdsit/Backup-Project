import tkinter as tk
from tkinter import messagebox
from tkinter.filedialog import askdirectory
from functools import partial

def find_directory(entry):
    path = askdirectory(title='Select Folder')
    if len(path) != 0:
        entry.delete(0, 'end')
        entry.insert(0, path)

def backup_folder():
    return

root = tk.Tk()
root.title("Automated Back-up")
root.geometry("400x300")

label_source = tk.Label(root, text="Source directory:")
label_source.pack(pady=10)
source_directory = tk.Entry(root, width=50)
source_directory.pack(pady=5)
button_find_source = tk.Button(root, text="Find Directory", command=partial(find_directory, source_directory))
button_find_source.pack(pady=10)

label_target = tk.Label(root, text="Source directory:")
label_target.pack(pady=10)
target_directory = tk.Entry(root, width=50)
target_directory.pack(pady=5)
button_find_target = tk.Button(root, text="Find Directory", command=partial(find_directory, target_directory))
button_find_target.pack(pady=10)

button_backup = tk.Button(root, text="Back-up Folder", command = backup_folder)

root.mainloop()