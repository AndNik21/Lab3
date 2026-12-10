import tkinter as tk
from pathlib import Path
import chess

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

cellSize = 60
boardSize = cellSize * 8

board = chess.Board()

canvas = tk.Canvas(root, width=boardSize, height=boardSize)
canvas.pack(side=tk.LEFT, padx=20, pady=20)

def draw_board():
    for row in range(8):
        for col in range(8):
            x = col * cellSize
            y = row * cellSize

            if (row + col) % 2 == 0:
                color = "#f0d9b5"
            else:
                color = "#b58863"

            canvas.create_rectangle(
                x, y,
                x + cellSize, y + cellSize,
                fill=color,
                outline=""
            )


path = Path(__file__).resolve().parent / "pieces"

colors = ["w", "b"]
pieces = ["B", "K", "Q", "R", "P", "N"]

images = {}

for c in colors:
	for p in pieces:
		name = c+p
		images[name] = tk.PhotoImage(file=str(path / f"{name}.png"))

def draw_pieces():
    for square, piece in board.piece_map().items():
        col = chess.square_file(square)
        row = 7 - chess.square_rank(square)

        x = col * cellSize + cellSize / 2
        y = row * cellSize + cellSize / 2

        color = "w" if piece.color else "b"
        name = color + piece.symbol().upper()

        canvas.create_image(x, y, image=images[name])

draw_board()
draw_pieces()

root.mainloop()