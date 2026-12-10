import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

import chess
import chess.pgn

root = tk.Tk()

root.title("Chess Game Viewer")
root.geometry("850x600")
root.minsize(800, 540)

menu = tk.Menu(root)

file_menu = tk.Menu(menu, tearoff=0)

file_menu.add_command(
    label="Open PGN",
    command=lambda: open_pgn()
)

file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

menu.add_cascade(label="File", menu=file_menu)
settings_menu = tk.Menu(menu, tearoff=0)

settings_menu.add_command(
    label="Window size",
    command=lambda: change_window_size()
)

menu.add_cascade(label="Settings", menu=settings_menu)

root.config(menu=menu)

cellSize = 60
boardSize = cellSize * 8

board = chess.Board()
game = None
moves = []
current_move = 0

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

def updateBoard():
    canvas.delete("all")
    draw_board()
    draw_pieces()

def updateGameInfo():
    white_label.config(text="White: " + game.headers["White"])
    black_label.config(text="Black: " + game.headers["Black"])

    moves_list.delete(0, tk.END)

    temp_board = game.board()

    for move in moves:
        moves_list.insert(tk.END, temp_board.san(move))
        temp_board.push(move)



def open_pgn():
    global game, moves, board, current_move

    path = filedialog.askopenfilename(
        filetypes=[("PGN files", "*.pgn")]
    )

    if not path:
        return

    try:
        with open(path, encoding="utf-8-sig") as file:
            loaded_game = chess.pgn.read_game(file)

        if loaded_game is None or loaded_game.errors:
            raise ValueError("incorrect pgn file!")

        game = loaded_game
        moves = list(game.mainline_moves())
        board = game.board()
        current_move = 0

        updateBoard()
        updateGameInfo()

        print(moves)

    except Exception as e:
        messagebox.showerror("Couldn`t open the file!", str(e))

def highlightMove():
    moves_list.selection_clear(0, tk.END)

    if current_move > 0:
        moves_list.selection_set(current_move - 1)
        moves_list.see(current_move - 1)

def next_move():
    global current_move

    if current_move < len(moves):
        board.push(moves[current_move])
        current_move += 1
        updateBoard()
        highlightMove()

def previous_move():
    global current_move

    if current_move > 0:
        board.pop()
        current_move -= 1
        updateBoard()
        highlightMove()

def first_move():
    while current_move > 0:
        previous_move()


def last_move():
    while current_move < len(moves):
        next_move()



def change_window_size():
    window = tk.Toplevel(root)
    window.title("Window size")
    window.geometry("250x180")
    window.resizable(False, False)

    tk.Label(window, text="Width").pack()

    width_entry = tk.Entry(window)
    width_entry.insert(0, root.winfo_width())
    width_entry.pack()

    tk.Label(window, text="Height").pack()

    height_entry = tk.Entry(window)
    height_entry.insert(0, root.winfo_height())
    height_entry.pack()

    def apply():
        try:
            width = int(width_entry.get())
            height = int(height_entry.get())

            if width < 800 or height < 540:
                raise ValueError("Minsize: 800x540")

            root.geometry(f"{width}x{height}")
            window.destroy()

        except Exception as e:
            messagebox.showerror("Error!", str(e), parent=window)

    tk.Button(window, text="Apply", command=apply).pack(pady=10)


right_panel = tk.Frame(root)
right_panel.pack(side=tk.LEFT, padx=10, pady=20)

white_label = tk.Label(right_panel, text="White: -")
white_label.pack()

black_label = tk.Label(right_panel, text="Black: -")
black_label.pack()

moves_list = tk.Listbox(right_panel, width=30, height=18)
moves_list.pack(pady=10)

buttons = tk.Frame(right_panel)
buttons.pack()

buttons = tk.Frame(root)
buttons.pack(side=tk.LEFT)

tk.Button(buttons, text="|<", command=first_move).pack(side=tk.LEFT)
tk.Button(buttons, text="<", command=previous_move).pack(side=tk.LEFT)
tk.Button(buttons, text=">", command=next_move).pack(side=tk.LEFT)
tk.Button(buttons, text=">|", command=last_move).pack(side=tk.LEFT)

draw_board()
draw_pieces()

root.mainloop()