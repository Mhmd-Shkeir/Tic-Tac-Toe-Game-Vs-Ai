import tkinter as tk
import random

# Game constants
REGULAR_WIN_SCORE = 3      # Points needed to win regular matches
COLOR_BG = "#2c3e50"
COLOR_FRAME = "#34495e"
COLOR_BLUE = "#4584b6"
COLOR_YELLOW = "#ffde57"
COLOR_GRAY = "#343434"
COLOR_LIGHT_GRAY = "#646464"
COLOR_GREEN = "#2ecc71"
COLOR_HUMAN_HOVER = "#1abc9c"
COLOR_HUMAN = "#16a085"
COLOR_AI_HOVER = "#e74c3c"
COLOR_AI = "#c0392b"
COLOR_NORMAL_HOVER = "#f39c12"
COLOR_NORMAL = "#e67e22"

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.game_mode = None
        self.ai_difficulty = "Normal"
        self.score_X = 0
        self.score_O = 0
        self.winning_tiles = []
        self.setup_main_menu()

    def setup_main_menu(self):
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)
        self.root.config(bg=COLOR_BG)
        
        frame = tk.Frame(self.root, bg=COLOR_FRAME, padx=40, pady=30)
        title = tk.Label(frame, text="Tic Tac Toe", 
                        font=("Helvetica", 30, "bold"), 
                        bg=COLOR_FRAME, fg="white")
        title.grid(row=0, column=0, columnspan=2, pady=30)

        # Game mode buttons
        play_human_button = tk.Button(frame, text="Human vs Human", 
                                    font=("Helvetica", 16),
                                    bg=COLOR_HUMAN, fg="white", 
                                    relief="flat", width=20, height=2,
                                    command=self.play_with_human)
        play_human_button.grid(row=1, column=0, pady=10)
        play_human_button.bind("<Enter>", lambda e: play_human_button.config(bg=COLOR_HUMAN_HOVER))
        play_human_button.bind("<Leave>", lambda e: play_human_button.config(bg=COLOR_HUMAN))

        play_ai_button = tk.Button(frame, text="Human vs AI", 
                                 font=("Helvetica", 16),
                                 bg=COLOR_AI, fg="white", 
                                 relief="flat", width=20, height=2,
                                 command=self.play_with_ai)
        play_ai_button.grid(row=2, column=0, pady=10)
        play_ai_button.bind("<Enter>", lambda e: play_ai_button.config(bg=COLOR_AI_HOVER))
        play_ai_button.bind("<Leave>", lambda e: play_ai_button.config(bg=COLOR_AI))

        frame.pack(padx=50, pady=50)
        self.center_window(self.root)

    def play_with_human(self):
        self.game_mode = "Human"
        self.start_new_game()

    def play_with_ai(self):
        difficulty_window = tk.Toplevel(self.root)
        difficulty_window.title("Select AI Difficulty")
        difficulty_window.resizable(False, False)
        difficulty_window.config(bg=COLOR_BG)
        
        frame = tk.Frame(difficulty_window, bg=COLOR_FRAME, padx=40, pady=30)
        frame.pack(padx=50, pady=50)

        title = tk.Label(frame, text="Select AI Difficulty", 
                        font=("Helvetica", 20, "bold"), 
                        bg=COLOR_FRAME, fg="white")
        title.grid(row=0, column=0, pady=20)

        # Difficulty buttons (now with Insane level)
        difficulties = [
            ("Easy", COLOR_HUMAN, COLOR_HUMAN_HOVER),
            ("Normal", COLOR_NORMAL, COLOR_NORMAL_HOVER),
            ("Hard", COLOR_AI, COLOR_AI_HOVER),
            ("Insane", "#8e44ad", "#9b59b6")  # Purple colors for Insane
        ]

        for i, (diff, color, hover) in enumerate(difficulties, 1):
            btn = tk.Button(frame, text=diff, 
                           font=("Helvetica", 16),
                           bg=color, fg="white", 
                           relief="flat", width=20, height=2,
                           command=lambda d=diff: self.set_difficulty(d, difficulty_window))
            btn.grid(row=i, column=0, pady=5)
            btn.bind("<Enter>", lambda e, b=btn, h=hover: b.config(bg=h))
            btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))

        self.center_window(difficulty_window)
        difficulty_window.transient(self.root)
        difficulty_window.grab_set()

    def set_difficulty(self, diff, window):
        self.game_mode = "AI"
        self.ai_difficulty = diff
        window.destroy()
        self.start_new_game()

    def start_new_game(self):
        self.score_X = 0
        self.score_O = 0
        self.start_game()

    def start_game(self):
        self.winning_tiles = []
        self.root.withdraw()
        
        game_window = tk.Toplevel(self.root)
        game_window.title("Tic Tac Toe")
        game_window.resizable(False, False)
        game_window.protocol("WM_DELETE_WINDOW", lambda: self.close_window(game_window))

        # Game variables
        board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        playerX = "X"
        playerO = "O"
        curr_player = playerX
        turns = 0
        game_over = False
        pending_callbacks = []

        # Game functions
        def set_tile(row, column):
            nonlocal curr_player, turns, game_over
            
            if game_over or board[row][column]["text"] != "":
                return

            board[row][column]["text"] = curr_player
            turns += 1
            curr_player = playerO if curr_player == playerX else playerX
            label["text"] = curr_player + "'s turn"
            check_winner()

            if self.game_mode == "AI" and curr_player == playerO and not game_over:
                ai_move()

        def check_winner():
            nonlocal game_over
            winner = None
            self.winning_tiles = []
            
            # Check rows
            for row in range(3):
                if (board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"] != ""):
                    winner = board[row][0]["text"]
                    self.winning_tiles.extend([(row, 0), (row, 1), (row, 2)])

            # Check columns
            for column in range(3):
                if (board[0][column]["text"] == board[1][column]["text"] == board[2][column]["text"] != ""):
                    winner = board[0][column]["text"]
                    self.winning_tiles.extend([(0, column), (1, column), (2, column)])

            # Check diagonals
            if (board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"] != ""):
                winner = board[0][0]["text"]
                self.winning_tiles.extend([(0, 0), (1, 1), (2, 2)])
            elif (board[0][2]["text"] == board[1][1]["text"] == board[2][0]["text"] != ""):
                winner = board[0][2]["text"]
                self.winning_tiles.extend([(0, 2), (1, 1), (2, 0)])

            if winner:
                declare_winner(winner)
            elif turns == 9:
                game_over = True
                label.config(text="Tie!", foreground=COLOR_YELLOW)
                handle_game_end()

        def declare_winner(winner):
            nonlocal game_over
            game_over = True
            
            # Highlight winning tiles
            for (row, col) in self.winning_tiles:
                board[row][col].config(background=COLOR_GREEN)
                
            label.config(text=f"{winner} wins!", foreground=COLOR_YELLOW)

            if winner == "X":
                self.score_X += 1
            else:
                self.score_O += 1

            update_scoreboard()

            if self.score_X >= REGULAR_WIN_SCORE or self.score_O >= REGULAR_WIN_SCORE:
                show_final_result()
            else:
                schedule_callback(1500, reset_board)

        def handle_game_end():
            schedule_callback(1500, reset_board)

        def reset_board():
            nonlocal turns, game_over, curr_player
            turns = 0
            game_over = False
            curr_player = playerX
            label.config(text=curr_player + "'s turn", foreground="white")
            
            # Reset tiles
            for row in range(3):
                for column in range(3):
                    board[row][column].config(
                        text="", 
                        foreground=COLOR_BLUE, 
                        background=COLOR_GRAY
                    )

        def reset_game():
            self.score_X = 0
            self.score_O = 0
            reset_board()
            update_scoreboard()

        def back_to_menu():
            game_window.destroy()
            self.root.deiconify()

        def ai_move():
            label.config(text="AI is thinking...", foreground=COLOR_LIGHT_GRAY)
            empty_tiles = [(row, col) for row in range(3) for col in range(3) if board[row][col]["text"] == ""]
            
            if not empty_tiles:
                return

            if self.ai_difficulty == "Easy":
                # Random moves
                row, col = random.choice(empty_tiles)
                schedule_callback(700, lambda: set_tile(row, col))
            elif self.ai_difficulty == "Normal":
                # Rule-based: win if possible, block if needed, else random
                current_board = [[board[row][col]["text"] for col in range(3)] for row in range(3)]
                best_move = None
                
                # Check for winning move
                for (row, col) in empty_tiles:
                    current_board[row][col] = playerO
                    if get_winner_from_board(current_board) == playerO:
                        best_move = (row, col)
                        break
                    current_board[row][col] = ""
                
                # Check for blocking move
                if best_move is None:
                    for (row, col) in empty_tiles:
                        current_board[row][col] = playerX
                        if get_winner_from_board(current_board) == playerX:
                            best_move = (row, col)
                            break
                        current_board[row][col] = ""
                
                # Random if no immediate win/block
                if best_move is None:
                    best_move = random.choice(empty_tiles)
                row, col = best_move
                schedule_callback(500, lambda: set_tile(row, col))
            elif self.ai_difficulty == "Hard":
                # Minimax without pruning
                current_board = [[board[row][col]["text"] for col in range(3)] for row in range(3)]
                best_score = -float('inf')
                best_move = empty_tiles[0]
                for (row, col) in empty_tiles:
                    new_board = [r.copy() for r in current_board]
                    new_board[row][col] = playerO
                    score = minimax(new_board, False)
                    if score > best_score:
                        best_score = score
                        best_move = (row, col)
                row, col = best_move
                schedule_callback(300, lambda: set_tile(row, col))
            else:  # Insane - uses Alpha-Beta pruning (instant)
                current_board = [[board[row][col]["text"] for col in range(3)] for row in range(3)]
                best_score = -float('inf')
                best_move = empty_tiles[0]
                alpha = -float('inf')
                beta = float('inf')
                for (row, col) in empty_tiles:
                    new_board = [r.copy() for r in current_board]
                    new_board[row][col] = playerO
                    score = alphabeta(new_board, False, alpha, beta)
                    if score > best_score:
                        best_score = score
                        best_move = (row, col)
                    alpha = max(alpha, best_score)
                    if beta <= alpha:
                        break  # Alpha-Beta pruning
                row, col = best_move
                set_tile(row, col)  # Instant move for Insane mode

        def minimax(board, is_maximizing):
            winner = get_winner_from_board(board)
            if winner == playerO:
                return 1
            elif winner == playerX:
                return -1
            if is_board_full(board):
                return 0

            if is_maximizing:
                best_score = -float('inf')
                for row in range(3):
                    for col in range(3):
                        if board[row][col] == "":
                            new_board = [r.copy() for r in board]
                            new_board[row][col] = playerO
                            score = minimax(new_board, False)
                            best_score = max(score, best_score)
                return best_score
            else:
                best_score = float('inf')
                for row in range(3):
                    for col in range(3):
                        if board[row][col] == "":
                            new_board = [r.copy() for r in board]
                            new_board[row][col] = playerX
                            score = minimax(new_board, True)
                            best_score = min(score, best_score)
                return best_score

        def alphabeta(board, is_maximizing, alpha, beta):
            winner = get_winner_from_board(board)
            if winner == playerO:
                return 1
            elif winner == playerX:
                return -1
            if is_board_full(board):
                return 0

            if is_maximizing:
                best_score = -float('inf')
                for row in range(3):
                    for col in range(3):
                        if board[row][col] == "":
                            new_board = [r.copy() for r in board]
                            new_board[row][col] = playerO
                            score = alphabeta(new_board, False, alpha, beta)
                            best_score = max(score, best_score)
                            alpha = max(alpha, best_score)
                            if beta <= alpha:
                                break  # Beta cutoff
                return best_score
            else:
                best_score = float('inf')
                for row in range(3):
                    for col in range(3):
                        if board[row][col] == "":
                            new_board = [r.copy() for r in board]
                            new_board[row][col] = playerX
                            score = alphabeta(new_board, True, alpha, beta)
                            best_score = min(score, best_score)
                            beta = min(beta, best_score)
                            if beta <= alpha:
                                break  # Alpha cutoff
                return best_score

        def get_winner_from_board(board):
            # Check rows
            for row in board:
                if row[0] == row[1] == row[2] != "":
                    return row[0]
            # Check columns
            for col in range(3):
                if board[0][col] == board[1][col] == board[2][col] != "":
                    return board[0][col]
            # Check diagonals
            if board[0][0] == board[1][1] == board[2][2] != "":
                return board[0][0]
            if board[0][2] == board[1][1] == board[2][0] != "":
                return board[0][2]
            return None

        def is_board_full(board):
            for row in board:
                if "" in row:
                    return False
            return True

        def update_scoreboard():
            score_label.config(text=f"Score - X: {self.score_X} | O: {self.score_O}")

        def schedule_callback(delay, callback):
            def safe_callback():
                if game_window.winfo_exists():
                    callback()
            cb_id = game_window.after(delay, safe_callback)
            pending_callbacks.append(cb_id)

        def show_final_result():
            result_window = tk.Toplevel(game_window)
            result_window.title("Match Result")
            result_window.resizable(False, False)
            result_window.config(bg=COLOR_BG)
            
            frame = tk.Frame(result_window, bg=COLOR_FRAME, padx=40, pady=30)
            winner = "X" if self.score_X >= REGULAR_WIN_SCORE else "O"
            tk.Label(frame, text=f"{winner} wins the match!", 
                    font=("Helvetica", 20), bg=COLOR_FRAME, fg="white").pack(pady=20)
            
            tk.Button(frame, text="Rematch", 
                     font=("Helvetica", 16),
                     bg=COLOR_HUMAN, fg="white", 
                     command=lambda: [result_window.destroy(), reset_game()]).pack(pady=10)
            
            tk.Button(frame, text="Main Menu", 
                     font=("Helvetica", 16),
                     bg=COLOR_AI, fg="white", 
                     command=lambda: [result_window.destroy(), back_to_menu()]).pack(pady=10)
            
            frame.pack()
            self.center_window(result_window)

        # Game GUI Setup
        frame = tk.Frame(game_window, bg=COLOR_GRAY)
        label_row = 0

        label = tk.Label(frame, text=curr_player + "'s turn", 
                        font=("Consolas", 20), 
                        bg=COLOR_GRAY, fg="white")
        label.grid(row=label_row, column=0, columnspan=3, sticky="we")

        for row in range(3):
            for column in range(3):
                board[row][column] = tk.Button(frame, text="", 
                                             font=("Consolas", 50, "bold"),
                                             background=COLOR_GRAY, 
                                             foreground=COLOR_BLUE, 
                                             width=4, height=1,
                                             command=lambda row=row, column=column: set_tile(row, column))
                board[row][column].grid(row=row+label_row+1, column=column)

        score_label = tk.Label(frame, text="", 
                             font=("Consolas", 16), 
                             bg=COLOR_GRAY, fg="white")
        score_label.grid(row=4+label_row, column=0, columnspan=3, sticky="we")
        update_scoreboard()

        restart_button = tk.Button(frame, text="Restart Game", 
                                 font=("Consolas", 16),
                                 background=COLOR_GRAY, 
                                 foreground="white", 
                                 command=reset_game)
        restart_button.grid(row=5+label_row, column=0, columnspan=3, sticky="we")

        back_button = tk.Button(frame, text="Back to Menu", 
                              font=("Consolas", 14),
                              background=COLOR_GRAY, 
                              foreground="white", 
                              command=back_to_menu)
        back_button.grid(row=6+label_row, column=0, columnspan=3, sticky="we")

        frame.pack()
        self.center_window(game_window)

    def close_window(self, target_window):
        try:
            if target_window.winfo_exists():
                target_window.destroy()
        except tk.TclError:
            pass
        
        if not self.root.winfo_children():
            self.root.deiconify()

    def center_window(self, window):
        window.update()
        width = window.winfo_width()
        height = window.winfo_height()
        x = (window.winfo_screenwidth() // 2) - (width // 2)
        y = (window.winfo_screenheight() // 2) - (height // 2)
        window.geometry(f"{width}x{height}+{x}+{y}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()