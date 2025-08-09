import tkinter as tk

root = tk.Tk()
root.title("EDBB")
root.minsize(300,150)

# Create Label
tk.Label(root, text="1. Select the Default Keybindings folder for ED").pack()
tk.Label(root, text="2. Select the folder to store backup bind files").pack()
tk.Label(root, text="3. Once buttons are green, minimize to tray").pack()
tk.Label(root, text="4. Right click tray icon for further functionality").pack()


# Create Buttons
defaultfolder = tk.Button(root, text="Default Folder").pack()
backupfolder = tk.Button(root, text="Backup Folder").pack()

root.mainloop()