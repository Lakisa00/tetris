import tkinter as tk
import random

COLS = 10
ROWS = 20
CELL = 28
FALL_MS = 500
BACKGROUND = "#131b2e"
GRID = "#26334d"
SHAPES = [
    ("I", [(1,0), (1,1), (1,2), (1,3)], 4, "#22d3ee"),
    ("O", [(0,0), (1,0), (0,1), (1,1)], 4, "#facc15"),
    ("T", [(1,0), (0,1), (1,1), (1,2)], 3, "#c084fc"),
    ("S", [(1,0), (2,0), (0,1), (1,1)], 3, "#fb7185"),
    ("Z", [(0,0), (0,1), (1,1), (2,1)], 3, "#4ade80"),
    ("J", [(0,0), (0,1), (1,1), (2,1)], 3, "#60a5fa"),
    ("L", [(2,0), (0,1), (1,1), (2,1)], 3, "#fb923c")
]

class Game:
    def __init__(self, root):
        self.root = root
        root.title("Tetris")
        self.canvas = tk.Canvas(
            root, width= COLS*CELL, height=ROWS*CELL, bg=BACKGROUND, highlightthickness=0
        )
        self.canvas.pack(padx=12,pady=12)
        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        self.game_over = False
        self.spawn_piece()
        root.bind("<KeyPress>", self.on_key)
        self.draw()
        self.root.after(FALL_MS, self.tick)
        
    def draw(self):
        self.canvas.delete("all")
        for y in range(ROWS):
            for x in range(COLS):
                self.draw_cell(x,y, self.board[y][x] or BACKGROUND)
        if not self.game_over:
            for dx,dy in self.piece:
                self.draw_cell(self.x + dx, self.y+dy, self.color)
        else:
            self.canvas.create_text(
                COLS * CELL // 2, ROWS * CELL // 2,
                text="GAME OVER", fill="white", font=("Arial", 22, "bold"),
            )
        
    def draw_cell(self,x,y,color):
        self.canvas.create_rectangle(
            x*CELL, y*CELL, (x+1)*CELL, (y+1)*CELL,
            fill=color, outline=GRID
            
        )
    def can_place(self, piece, x, y):
        for dx, dy in piece:
            board_x, board_y = x+dx, y+dy
            if not (0<=board_x<COLS and 0<=board_y<ROWS):
                return False
            if self.board[board_y][board_x] is not None:
                return False
        return True  
    
    def move(self, dx, dy):
        if self.game_over:
            return False
        if not self.can_place(self.piece, self.x+dx, self.y+dy):
            return False
        self.x+=dx
        self.y+=dy
        self.draw()
        return True

    def on_key(self, event):
        key = event.keysym.lower()
        if key in ("left","a"):
            self.move(-1,0)
        elif key in ("right", "d"):
            self.move(1,0)
        elif key in ("down", "s"):
            self.step_down()
        elif key in ("up", "w"):
            self.rotate()
    
    def tick(self):
        if not self.game_over:
            self.step_down()        
        self.root.after(FALL_MS, self.tick)
    
    def spawn_piece(self):
        self.name, cells, self.size, self.color = random.choice(SHAPES)
        self.piece = cells.copy()
        self.x = (COLS-self.size)//2
        self.y = 0
        if not self.can_place(self.piece, self.x, self.y):
            self.game_over = True
            
    def step_down(self):
        if self.game_over:
            return
        if not self.move(0,1):
            self.lock_piece()
            self.clear_lines()
            self.spawn_piece()
            self.draw()
            
    def lock_piece(self):
        for dx, dy in self.piece:
            self.board[self.y + dy][self.x + dx] = self.color
            
    def rotate(self):
        if self.game_over or self.name == "O":
            return
        rotated = [(self.size-1-y,x) for x,y in self.piece]
        if self.can_place(rotated, self.x, self.y):
            self.piece = rotated
            self.draw()
            
    def clear_lines(self):
        remaining = [row for row in self.board if any(cell is None for cell in row)]
        cleared = ROWS - len(remaining)
        empty_rows = [[None for _ in range(COLS)] for _ in range(cleared)]
        self.board = empty_rows + remaining
        return cleared
    

if __name__ == "__main__":
    window = tk.Tk()
    Game(window)
    window.mainloop()