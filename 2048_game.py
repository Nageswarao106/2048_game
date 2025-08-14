import tkinter as tk
from tkinter import messagebox
import random

class Game2048:
    def __init__(self, master):
        self.master = master
        self.master.title("2048 Game")
        self.master.geometry("500x600")
        self.master.resizable(False, False)
        self.master.configure(bg='#faf8ef')
        
        # Make window focusable for keyboard events
        self.master.focus_set()
        self.master.bind("<Key>", self.handle_key)
        
        self.grid_size = 4
        self.grid = [[0] * self.grid_size for _ in range(self.grid_size)]
        self.score = 0
        self.best_score = 0
        
        # Color scheme for tiles
        self.colors = {
            0: ('#cdc1b4', '#776e65'),
            2: ('#eee4da', '#776e65'),
            4: ('#ede0c8', '#776e65'),
            8: ('#f2b179', '#f9f6f2'),
            16: ('#f59563', '#f9f6f2'),
            32: ('#f67c5f', '#f9f6f2'),
            64: ('#f65e3b', '#f9f6f2'),
            128: ('#edcf72', '#f9f6f2'),
            256: ('#edcc61', '#f9f6f2'),
            512: ('#edc850', '#f9f6f2'),
            1024: ('#edc53f', '#f9f6f2'),
            2048: ('#edc22e', '#f9f6f2')
        }
        
        self.setup_ui()
        self.start_game()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(self.master, text="2048", font=("Arial", 40, "bold"), 
                              bg='#faf8ef', fg='#776e65')
        title_label.pack(pady=10)
        
        # Score frame
        score_frame = tk.Frame(self.master, bg='#faf8ef')
        score_frame.pack(pady=10)
        
        self.score_label = tk.Label(score_frame, text=f"Score: {self.score}", 
                                   font=("Arial", 16, "bold"), bg='#bbada0', 
                                   fg='white', padx=20, pady=10)
        self.score_label.pack(side=tk.LEFT, padx=10)
        
        self.best_label = tk.Label(score_frame, text=f"Best: {self.best_score}", 
                                  font=("Arial", 16, "bold"), bg='#bbada0', 
                                  fg='white', padx=20, pady=10)
        self.best_label.pack(side=tk.LEFT, padx=10)
        
        # Game grid frame
        self.grid_frame = tk.Frame(self.master, bg='#bbada0', padx=10, pady=10)
        self.grid_frame.pack(pady=20)
        
        # Create tile labels
        self.tiles = []
        for i in range(self.grid_size):
            row = []
            for j in range(self.grid_size):
                tile = tk.Label(self.grid_frame, text="", font=("Arial", 24, "bold"), 
                               width=4, height=2, bg='#cdc1b4', fg='#776e65')
                tile.grid(row=i, column=j, padx=5, pady=5)
                row.append(tile)
            self.tiles.append(row)
        
        # Control buttons
        button_frame = tk.Frame(self.master, bg='#faf8ef')
        button_frame.pack(pady=20)
        
        new_game_btn = tk.Button(button_frame, text="New Game", font=("Arial", 14, "bold"),
                                bg='#8f7a66', fg='white', padx=20, pady=10,
                                command=self.start_game)
        new_game_btn.pack(side=tk.LEFT, padx=10)
        
        # Instructions
        instructions = tk.Label(self.master, text="Use arrow keys to move tiles", 
                               font=("Arial", 12), bg='#faf8ef', fg='#776e65')
        instructions.pack(pady=10)
    
    def start_game(self):
        """Initialize a new game"""
        self.grid = [[0] * self.grid_size for _ in range(self.grid_size)]
        self.score = 0
        self.add_random_tile()
        self.add_random_tile()
        self.update_display()
    
    def add_random_tile(self):
        """Add a random tile (2 or 4) to an empty cell"""
        empty_cells = [(i, j) for i in range(self.grid_size) 
                      for j in range(self.grid_size) if self.grid[i][j] == 0]
        
        if empty_cells:
            i, j = random.choice(empty_cells)
            self.grid[i][j] = 2 if random.random() < 0.9 else 4
    
    def update_display(self):
        """Update the visual display of the game"""
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                value = self.grid[i][j]
                if value == 0:
                    self.tiles[i][j].configure(text="", bg='#cdc1b4', fg='#776e65')
                else:
                    bg_color, fg_color = self.colors.get(value, ('#3c3a32', '#f9f6f2'))
                    self.tiles[i][j].configure(text=str(value), bg=bg_color, fg=fg_color)
        
        # Update score
        self.score_label.configure(text=f"Score: {self.score}")
        if self.score > self.best_score:
            self.best_score = self.score
            self.best_label.configure(text=f"Best: {self.best_score}")
    
    def handle_key(self, event):
        """Handle keyboard input"""
        key = event.keysym
        if key in ['Up', 'Down', 'Left', 'Right']:
            moved = self.move(key)
            if moved:
                self.add_random_tile()
                self.update_display()
                
                if self.check_win():
                    messagebox.showinfo("Congratulations!", "You reached 2048! You win!")
                elif self.check_game_over():
                    messagebox.showinfo("Game Over", f"No more moves! Final score: {self.score}")
    
    def move(self, direction):
        """Move tiles in the specified direction"""
        original_grid = [row[:] for row in self.grid]
        
        if direction == 'Left':
            self.move_left()
        elif direction == 'Right':
            self.move_right()
        elif direction == 'Up':
            self.move_up()
        elif direction == 'Down':
            self.move_down()
        
        # Return True if grid changed
        return original_grid != self.grid
    
    def move_left(self):
        """Move and merge tiles to the left"""
        for i in range(self.grid_size):
            # Move tiles left
            row = [cell for cell in self.grid[i] if cell != 0]
            
            # Merge tiles
            merged_row = []
            j = 0
            while j < len(row):
                if j < len(row) - 1 and row[j] == row[j + 1]:
                    # Merge tiles
                    merged_value = row[j] * 2
                    merged_row.append(merged_value)
                    self.score += merged_value
                    j += 2
                else:
                    merged_row.append(row[j])
                    j += 1
            
            # Fill with zeros
            merged_row.extend([0] * (self.grid_size - len(merged_row)))
            self.grid[i] = merged_row
    
    def move_right(self):
        """Move and merge tiles to the right"""
        for i in range(self.grid_size):
            self.grid[i] = self.grid[i][::-1]
        self.move_left()
        for i in range(self.grid_size):
            self.grid[i] = self.grid[i][::-1]
    
    def move_up(self):
        """Move and merge tiles up"""
        self.transpose()
        self.move_left()
        self.transpose()
    
    def move_down(self):
        """Move and merge tiles down"""
        self.transpose()
        self.move_right()
        self.transpose()
    
    def transpose(self):
        """Transpose the grid (swap rows and columns)"""
        self.grid = [[self.grid[j][i] for j in range(self.grid_size)] 
                    for i in range(self.grid_size)]
    
    def check_win(self):
        """Check if player has reached 2048"""
        for row in self.grid:
            if 2048 in row:
                return True
        return False
    
    def check_game_over(self):
        """Check if no more moves are possible"""
        # Check for empty cells
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.grid[i][j] == 0:
                    return False
        
        # Check for possible merges
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                current = self.grid[i][j]
                # Check right neighbor
                if j < self.grid_size - 1 and current == self.grid[i][j + 1]:
                    return False
                # Check bottom neighbor
                if i < self.grid_size - 1 and current == self.grid[i + 1][j]:
                    return False
        
        return True

def main():
    """Main function to run the game"""
    root = tk.Tk()
    game = Game2048(root)
    root.mainloop()

if __name__ == "__main__":
    main()