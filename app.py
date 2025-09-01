import tkinter as tk
import random
from tkinter import messagebox

class CandyCrushClone:
    # --- Constants for Configuration ---
    GRID_WIDTH = 8
    GRID_HEIGHT = 8
    CELL_SIZE = 60  # Initial cell size, can be adjusted by window resizing
    CANDY_TYPES = 5
    
    # A vibrant and friendly color palette
    COLORS = {
        0: "#FF5733",  # Red-Orange (Circle)
        1: "#33C4FF",  # Light Blue (Square)
        2: "#33FF57",  # Bright Green (Diamond)
        3: "#F1C40F",  # Yellow (Triangle Up)
        4: "#9B59B6"   # Purple (Triangle Down)
    }

    ANIMATION_SPEED = 15 # Delay in ms for animations (lower is faster)
    SWAP_STEPS = 10      # Number of steps for the swap animation

    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Candy Crush")
        self.root.configure(bg="#2C3E50") # Dark blue-gray background

        # --- Game State Variables ---
        self.board = []
        self.canvas_items = []
        self.selected_candy = None
        self.is_animating = False
        self.score = 0
        self.moves_left = 30

        # --- UI Setup ---
        self.setup_ui()

        # --- Start the Game ---
        self.start_game()
        
        # Bind the window resize event
        self.canvas.bind("<Configure>", self.on_resize)


    def setup_ui(self):
        # --- Top Info Frame ---
        self.info_frame = tk.Frame(self.root, bg="#34495E", pady=10)
        self.info_frame.pack(fill=tk.X)

        self.score_label = tk.Label(
            self.info_frame, text="Score: 0", font=("Helvetica", 16, "bold"), 
            fg="#ECF0F1", bg="#34495E"
        )
        self.score_label.pack(side=tk.LEFT, padx=20)

        self.moves_label = tk.Label(
            self.info_frame, text=f"Moves: {self.moves_left}", font=("Helvetica", 16, "bold"),
            fg="#ECF0F1", bg="#34495E"
        )
        self.moves_label.pack(side=tk.RIGHT, padx=20)
        
        self.restart_button = tk.Button(
            self.info_frame, text="Restart", font=("Helvetica", 12),
            bg="#E74C3C", fg="white", activebackground="#C0392B", relief=tk.FLAT,
            command=self.start_game
        )
        self.restart_button.pack(side=tk.TOP, pady=(0, 5))


        # --- Game Canvas ---
        self.canvas = tk.Canvas(
            self.root, 
            width=self.GRID_WIDTH * self.CELL_SIZE, 
            height=self.GRID_HEIGHT * self.CELL_SIZE,
            bg="#BDC3C7", # Light gray background for the board
            highlightthickness=0
        )
        self.canvas.pack(padx=10, pady=10, expand=True)

    def on_resize(self, event):
        """Handle window resizing to make the game board responsive."""
        # Calculate new cell size based on the smaller dimension of the canvas
        new_width = event.width
        new_height = event.height
        
        self.CELL_SIZE = min(new_width // self.GRID_WIDTH, new_height // self.GRID_HEIGHT)
        
        # Redraw the entire board with the new cell size
        self.draw_board()

    def start_game(self):
        """Initializes or restarts the game."""
        self.is_animating = False
        self.selected_candy = None
        self.score = 0
        self.moves_left = 30
        self.update_info_labels()
        self.initialize_board()
        self.draw_board()

    def initialize_board(self):
        """Creates the initial game board without any pre-existing matches."""
        self.board = [[random.randint(0, self.CANDY_TYPES - 1) for _ in range(self.GRID_WIDTH)] for _ in range(self.GRID_HEIGHT)]
        
        # Ensure no matches exist on the starting board
        while self.find_matches():
            self.process_matches(self.find_matches(), is_initial_check=True)

    def draw_board(self):
        """Draws the entire board on the canvas."""
        self.canvas.delete("all")
        self.canvas_items = [[None for _ in range(self.GRID_WIDTH)] for _ in range(self.GRID_HEIGHT)]
        for r in range(self.GRID_HEIGHT):
            for c in range(self.GRID_WIDTH):
                candy_type = self.board[r][c]
                self.draw_candy(r, c, candy_type)

    def draw_candy(self, r, c, candy_type):
        """Draws a single candy shape on the canvas."""
        if candy_type is None:
            return
        
        padding = self.CELL_SIZE * 0.15
        x1 = c * self.CELL_SIZE + padding
        y1 = r * self.CELL_SIZE + padding
        x2 = (c + 1) * self.CELL_SIZE - padding
        y2 = (r + 1) * self.CELL_SIZE - padding
        
        color = self.COLORS[candy_type]
        outline_color = "#2c3e50" # Darker outline for definition
        
        if candy_type == 0: # Circle
            item = self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline=outline_color, width=3)
        elif candy_type == 1: # Square
            item = self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline=outline_color, width=3)
        elif candy_type == 2: # Diamond
            points = [x1 + (x2-x1)/2, y1, x2, y1 + (y2-y1)/2, x1 + (x2-x1)/2, y2, x1, y1 + (y2-y1)/2]
            item = self.canvas.create_polygon(points, fill=color, outline=outline_color, width=3)
        elif candy_type == 3: # Triangle Up
            points = [x1, y2, x2, y2, x1 + (x2-x1)/2, y1]
            item = self.canvas.create_polygon(points, fill=color, outline=outline_color, width=3)
        elif candy_type == 4: # Triangle Down
            points = [x1, y1, x2, y1, x1 + (x2-x1)/2, y2]
            item = self.canvas.create_polygon(points, fill=color, outline=outline_color, width=3)

        self.canvas.tag_bind(item, "<Button-1>", lambda e, row=r, col=c: self.on_candy_click(row, col))
        self.canvas_items[r][c] = item

    def on_candy_click(self, r, c):
        """Handles the logic when a candy is clicked."""
        if self.is_animating:
            return

        if self.selected_candy is None:
            # First candy selected
            self.selected_candy = (r, c)
            self.highlight_candy(r, c, True)
        else:
            # Second candy selected
            sr, sc = self.selected_candy
            self.highlight_candy(sr, sc, False)

            # Check if the second candy is adjacent to the first
            if abs(r - sr) + abs(c - sc) == 1:
                self.handle_swap(sr, sc, r, c)
            # If the same candy is clicked twice, deselect it
            elif r == sr and c == sc:
                self.selected_candy = None
            # If a non-adjacent candy is clicked, select it instead
            else:
                self.selected_candy = (r, c)
                self.highlight_candy(r, c, True)

    def highlight_candy(self, r, c, select):
        """Adds or removes a highlight from a candy."""
        item = self.canvas_items[r][c]
        if select:
            # Create a highlight rectangle behind the candy
            x1 = c * self.CELL_SIZE
            y1 = r * self.CELL_SIZE
            x2 = (c + 1) * self.CELL_SIZE
            y2 = (r + 1) * self.CELL_SIZE
            self.highlight_rect = self.canvas.create_rectangle(
                x1, y1, x2, y2, outline="#F1C40F", width=4, tags="highlight"
            )
            self.canvas.tag_lower(self.highlight_rect, item)
        else:
            self.canvas.delete("highlight")
            self.selected_candy = None


    def handle_swap(self, r1, c1, r2, c2):
        """Initiates the swap animation and logic."""
        self.is_animating = True
        self.selected_candy = None
        self.canvas.delete("highlight")

        # Swap in the data board first
        self.board[r1][c1], self.board[r2][c2] = self.board[r2][c2], self.board[r1][c1]
        
        # Animate the visual swap
        self.animate_swap(r1, c1, r2, c2, is_swap_back=False)

    def animate_swap(self, r1, c1, r2, c2, is_swap_back):
        """Performs the visual animation of two candies swapping."""
        item1 = self.canvas_items[r1][c1]
        item2 = self.canvas_items[r2][c2]
        
        dx = (c2 - c1) * self.CELL_SIZE / self.SWAP_STEPS
        dy = (r2 - r1) * self.CELL_SIZE / self.SWAP_STEPS
        
        def move_step(step):
            if step < self.SWAP_STEPS:
                self.canvas.move(item1, dx, dy)
                self.canvas.move(item2, -dx, -dy)
                self.root.after(self.ANIMATION_SPEED, move_step, step + 1)
            else:
                # After animation, update canvas_items list
                self.canvas_items[r1][c1], self.canvas_items[r2][c2] = self.canvas_items[r2][c2], self.canvas_items[r1][c1]
                
                # --- CORRECTED RE-BINDING ---
                # Re-bind the original items to their NEW coordinates.
                # item1 is now at (r2, c2)
                # item2 is now at (r1, c1)
                self.canvas.tag_bind(item1, "<Button-1>", lambda e, row=r2, col=c2: self.on_candy_click(row, col))
                self.canvas.tag_bind(item2, "<Button-1>", lambda e, row=r1, col=c1: self.on_candy_click(row, col))
                
                if not is_swap_back:
                    matches = self.find_matches()
                    if matches:
                        if self.moves_left > 0:
                            self.moves_left -= 1
                        self.update_info_labels()
                        self.process_matches(matches)
                    else:
                        # Invalid move, swap back
                        self.board[r1][c1], self.board[r2][c2] = self.board[r2][c2], self.board[r1][c1]
                        # Note: We call the outer animate_swap, not recursively inside move_step
                        self.animate_swap(r1, c1, r2, c2, is_swap_back=True)
                else:
                    self.is_animating = False # Swap back animation finished
                    if self.check_game_over():
                        self.show_game_over()
                        
        move_step(0)
    def find_matches(self):
        """Finds all sets of 3 or more matching candies."""
        matches = set()
        # Horizontal matches
        for r in range(self.GRID_HEIGHT):
            for c in range(self.GRID_WIDTH - 2):
                if self.board[r][c] is not None and self.board[r][c] == self.board[r][c+1] == self.board[r][c+2]:
                    match_len = 3
                    while c + match_len < self.GRID_WIDTH and self.board[r][c] == self.board[r][c+match_len]:
                        match_len += 1
                    for i in range(match_len):
                        matches.add((r, c + i))

        # Vertical matches
        for c in range(self.GRID_WIDTH):
            for r in range(self.GRID_HEIGHT - 2):
                if self.board[r][c] is not None and self.board[r][c] == self.board[r+1][c] == self.board[r+2][c]:
                    match_len = 3
                    while r + match_len < self.GRID_HEIGHT and self.board[r][c] == self.board[r+match_len][c]:
                        match_len += 1
                    for i in range(match_len):
                        matches.add((r + i, c))
        return list(matches)

    def process_matches(self, matches, is_initial_check=False):
        """Removes matched candies, makes others fall, and refills the board."""
        if not is_initial_check:
            # This is for normal gameplay with animations
            self.score += len(matches) * 10
            self.update_info_labels()
            self.animate_removal(matches, lambda: self.handle_gravity_and_refill(is_initial_check))
        else:
            # This is for the initial board setup, where we only change the data
            # without any animation, because nothing is drawn yet.
            for r, c in matches:
                self.board[r][c] = None
            # Directly call the next step in the data logic
            self.handle_gravity_and_refill(is_initial_check)

    def animate_removal(self, matches, on_complete):
        """Animate the shrinking of matched candies."""
        items_to_remove = [self.canvas_items[r][c] for r,c in matches]

        def shrink_step(scale):
            if scale > 0.1:
                for item in items_to_remove:
                    if item in self.canvas.find_all():
                        coords = self.canvas.coords(item)
                        if len(coords) < 2: continue
                        
                        center_x = (coords[0] + coords[2]) / 2 if len(coords) == 4 else sum(coords[::2]) / (len(coords)/2)
                        center_y = (coords[1] + coords[3]) / 2 if len(coords) == 4 else sum(coords[1::2]) / (len(coords)/2)
                        
                        self.canvas.scale(item, center_x, center_y, 0.8, 0.8)
                self.root.after(self.ANIMATION_SPEED, shrink_step, scale * 0.8)
            else:
                for item in items_to_remove:
                    self.canvas.delete(item)
                on_complete()

        shrink_step(1.0)
        
        for r, c in matches:
            self.board[r][c] = None

    def handle_gravity_and_refill(self, is_initial_check=False):
        """Apply gravity to candies and refill empty spots."""
        if is_initial_check:
            # --- DATA ONLY: For initial board setup ---
            # Perform gravity on the data board without animations
            for c in range(self.GRID_WIDTH):
                empty_row = self.GRID_HEIGHT - 1
                for r in range(self.GRID_HEIGHT - 1, -1, -1):
                    if self.board[r][c] is not None:
                        if r != empty_row:
                            self.board[empty_row][c] = self.board[r][c]
                            self.board[r][c] = None
                        empty_row -= 1

            # Refill the board with new candies (data only)
            for r in range(self.GRID_HEIGHT):
                for c in range(self.GRID_WIDTH):
                    if self.board[r][c] is None:
                        self.board[r][c] = random.randint(0, self.CANDY_TYPES - 1)
            
            # After this, control returns to the while loop in initialize_board
            # to check if the new candies created another match.
            return

        # --- VISUALS + DATA: For normal gameplay ---
        # --- Gravity ---
        cols_to_update = {}
        for c in range(self.GRID_WIDTH):
            empty_row = self.GRID_HEIGHT - 1
            for r in range(self.GRID_HEIGHT - 1, -1, -1):
                if self.board[r][c] is not None:
                    if r != empty_row:
                        self.board[empty_row][c] = self.board[r][c]
                        self.board[r][c] = None
                        if c not in cols_to_update:
                            cols_to_update[c] = []
                        cols_to_update[c].append({'from_r': r, 'to_r': empty_row, 'item': self.canvas_items[r][c]})
                        self.canvas_items[empty_row][c] = self.canvas_items[r][c]
                        
                        # --- ADD THIS BLOCK TO RE-BIND THE FALLEN CANDY ---
                        item = self.canvas_items[empty_row][c]
                        self.canvas.tag_bind(item, "<Button-1>", lambda e, row=empty_row, col=c: self.on_candy_click(row, col))
                        # --- END OF ADDED BLOCK ---
                        
                        self.canvas_items[r][c] = None
                    empty_row -= 1

        # --- Refill ---
        new_candies_info = []
        for c in range(self.GRID_WIDTH):
            empty_count = 0
            for r in range(self.GRID_HEIGHT):
                if self.board[r][c] is None:
                    empty_count += 1
            for i in range(empty_count):
                new_type = random.randint(0, self.CANDY_TYPES - 1)
                r_pos = empty_count - 1 - i
                self.board[r_pos][c] = new_type
                new_candies_info.append({'r': r_pos, 'c': c, 'type': new_type, 'start_r': -1 - i})

        self.animate_fall(cols_to_update, new_candies_info, is_initial_check)
        
    def animate_fall(self, fall_info, new_candies_info, is_initial_check):
        """Animate existing candies falling and new candies appearing."""
        # Create new candy items off-screen
        for info in new_candies_info:
            r, c, candy_type, start_r = info['r'], info['c'], info['type'], info['start_r']
            padding = self.CELL_SIZE * 0.15
            x1 = c * self.CELL_SIZE + padding
            y1 = start_r * self.CELL_SIZE + padding
            x2 = (c + 1) * self.CELL_SIZE - padding
            y2 = (start_r + 1) * self.CELL_SIZE - padding
            # We draw them but will move them into place
            # This logic must be adjusted because draw_candy places items in canvas_items
            # So we create them manually here.
            item = self.create_candy_shape(x1, y1, x2, y2, candy_type)
            self.canvas.tag_bind(item, "<Button-1>", lambda e, row=r, col=c: self.on_candy_click(row, col))
            self.canvas_items[r][c] = item
            
            fall_dist = (r - start_r) * self.CELL_SIZE
            if c not in fall_info:
                fall_info[c] = []
            fall_info[c].append({'item': item, 'fall_dist': fall_dist})

        # Calculate fall distance for existing candies
        for c, candies in fall_info.items():
            for candy_info in candies:
                if 'fall_dist' not in candy_info:
                    candy_info['fall_dist'] = (candy_info['to_r'] - candy_info['from_r']) * self.CELL_SIZE

        # Unified animation loop
        total_steps = 20
        def move_fall_step(step):
            if step < total_steps:
                for c, candies in fall_info.items():
                    for info in candies:
                        dy = info['fall_dist'] / total_steps
                        if info['item'] in self.canvas.find_all():
                           self.canvas.move(info['item'], 0, dy)
                self.root.after(self.ANIMATION_SPEED, move_fall_step, step + 1)
            else:
                # After fall animation, check for new matches (cascade)
                new_matches = self.find_matches()
                if new_matches:
                    self.process_matches(new_matches, is_initial_check)
                else:
                    if is_initial_check: # We are done with initial setup
                         pass
                    else:
                        self.is_animating = False
                        if self.check_game_over():
                            self.show_game_over()
        
        move_fall_step(0)

    def create_candy_shape(self, x1, y1, x2, y2, candy_type):
        """Helper to create a candy shape at specified coordinates."""
        color = self.COLORS[candy_type]
        outline_color = "#2c3e50"
        if candy_type == 0:
            return self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline=outline_color, width=3)
        elif candy_type == 1:
            return self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline=outline_color, width=3)
        elif candy_type == 2:
            points = [x1 + (x2-x1)/2, y1, x2, y1 + (y2-y1)/2, x1 + (x2-x1)/2, y2, x1, y1 + (y2-y1)/2]
            return self.canvas.create_polygon(points, fill=color, outline=outline_color, width=3)
        elif candy_type == 3:
            points = [x1, y2, x2, y2, x1 + (x2-x1)/2, y1]
            return self.canvas.create_polygon(points, fill=color, outline=outline_color, width=3)
        elif candy_type == 4:
            points = [x1, y1, x2, y1, x1 + (x2-x1)/2, y2]
            return self.canvas.create_polygon(points, fill=color, outline=outline_color, width=3)

    def update_info_labels(self):
        """Updates the score and moves labels."""
        self.score_label.config(text=f"Score: {self.score}")
        self.moves_label.config(text=f"Moves: {self.moves_left}")
    
    def check_game_over(self):
        """Checks if the game is over (no moves left)."""
        return self.moves_left <= 0 and not self.is_animating

    def show_game_over(self):
        """Displays the game over message."""
        messagebox.showinfo("Game Over", f"You ran out of moves!\n\nFinal Score: {self.score}")
        self.start_game()


if __name__ == "__main__":
    root = tk.Tk()
    game = CandyCrushClone(root)
    root.mainloop()