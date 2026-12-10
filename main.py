import tkinter as tk

root = tk.Tk()

root.title("Chess Game Viewer")
root.geometry("850x600")
root.minsize(650, 400)

menu = tk.Menu(root)

file_menu = tk.Menu(menu, tearoff=0)
file_menu.add_command(label="Open PGN")
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

menu.add_cascade(label="File", menu=file_menu)

root.config(menu=menu)


root.mainloop()