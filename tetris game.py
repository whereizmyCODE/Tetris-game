import pygame
import random
import sys
from typing import List, Tuple, Dict, Any

# Initialize pygame with error handling
try:
    pygame.init()
except pygame.error as e:
    print(f"Error initializing pygame: {e}")
    sys.exit(1)

# Constants
WIDTH, HEIGHT = 600, 700  # Increased height for score display
GRID_SIZE = 30
GRID_WIDTH, GRID_HEIGHT = WIDTH // GRID_SIZE, (HEIGHT - 100) // GRID_SIZE  # Reserve space for UI
FPS = 5
SCORE_AREA_HEIGHT = 100

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# Tetris shapes with proper definitions
SHAPES = [
    [[1, 1, 1, 1]],                    # I-shape
    [[1, 1, 1], [1, 0, 0]],            # L-shape
    [[1, 1, 1], [0, 0, 1]],            # J-shape
    [[1, 1, 1], [0, 1, 0]],            # T-shape
    [[1, 1], [1, 1]],                  # O-shape
    [[1, 1, 0], [0, 1, 1]],            # Z-shape
    [[0, 1, 1], [1, 1, 0]]             # S-shape
]

# Shape colors mapping
SHAPE_COLORS = [CYAN, ORANGE, BLUE, MAGENTA, YELLOW, RED, GREEN]

class TetrisGame:
    """Main Tetris game class with improved functionality and error handling."""
    
    def __init__(self):
        """Initialize the game with proper error handling."""
        try:
            self.grid = [[0] * GRID_WIDTH for _ in range(GRID_HEIGHT)]
            self.current_piece = self.new_piece()
            self.score = 0
            self.lines_cleared = 0
            self.game_over = False
            self.font = pygame.font.Font(None, 36)
            self.small_font = pygame.font.Font(None, 24)
        except Exception as e:
            print(f"Error initializing game: {e}")
            raise

    def new_piece(self) -> Dict[str, Any]:
        """Create a new random piece with proper validation."""
        try:
            shape_index = random.randint(0, len(SHAPES) - 1)
            shape = [row[:] for row in SHAPES[shape_index]]  # Deep copy
            color = SHAPE_COLORS[shape_index]
            piece = {
                'shape': shape, 
                'color': color, 
                'x': GRID_WIDTH // 2 - len(shape[0]) // 2, 
                'y': 0
            }
            return piece
        except Exception as e:
            print(f"Error creating new piece: {e}")
            # Fallback to simple piece
            return {'shape': [[1, 1], [1, 1]], 'color': WHITE, 'x': GRID_WIDTH // 2 - 1, 'y': 0}

    def rotate_piece(self) -> bool:
        """Rotate the current piece with proper collision checking."""
        try:
            if not self.current_piece:
                return False
                
            # Store original shape for rollback
            original_shape = [row[:] for row in self.current_piece['shape']]
            
            # Perform rotation: transpose and reverse each row
            rotated = []
            for i in range(len(self.current_piece['shape'][0])):
                rotated.append([self.current_piece['shape'][j][i] for j in range(len(self.current_piece['shape']) - 1, -1, -1)])
            
            self.current_piece['shape'] = rotated
            
            # Check for collision after rotation
            if self.check_collision():
                # Rollback if collision detected
                self.current_piece['shape'] = original_shape
                return False
            return True
        except Exception as e:
            print(f"Error rotating piece: {e}")
            return False

    def move_piece(self, dx: int, dy: int) -> bool:
        """Move the current piece with input validation."""
        try:
            if not self.current_piece or self.game_over:
                return False
                
            # Validate input
            if not isinstance(dx, int) or not isinstance(dy, int):
                return False
                
            # Store original position for rollback
            original_x, original_y = self.current_piece['x'], self.current_piece['y']
            
            # Apply movement
            self.current_piece['x'] += dx
            self.current_piece['y'] += dy
            
            # Check for collision
            if self.check_collision():
                # Rollback if collision detected
                self.current_piece['x'], self.current_piece['y'] = original_x, original_y
                return False
            return True
        except Exception as e:
            print(f"Error moving piece: {e}")
            return False

    def check_collision(self) -> bool:
        """Check for collisions with improved boundary checking."""
        try:
            if not self.current_piece:
                return True
                
            for y, row in enumerate(self.current_piece['shape']):
                for x, cell in enumerate(row):
                    if cell:
                        # Calculate absolute position
                        abs_x = self.current_piece['x'] + x
                        abs_y = self.current_piece['y'] + y
                        
                        # Check boundaries
                        if (abs_x < 0 or abs_x >= GRID_WIDTH or 
                            abs_y >= GRID_HEIGHT or
                            (abs_y >= 0 and self.grid[abs_y][abs_x])):
                            return True
            return False
        except Exception as e:
            print(f"Error checking collision: {e}")
            return True

    def place_piece(self) -> bool:
        """Place the current piece on the grid."""
        try:
            if not self.current_piece:
                return False
                
            for y, row in enumerate(self.current_piece['shape']):
                for x, cell in enumerate(row):
                    if cell:
                        abs_x = self.current_piece['x'] + x
                        abs_y = self.current_piece['y'] + y
                        if 0 <= abs_x < GRID_WIDTH and 0 <= abs_y < GRID_HEIGHT:
                            self.grid[abs_y][abs_x] = self.current_piece['color']
            return True
        except Exception as e:
            print(f"Error placing piece: {e}")
            return False

    def clear_lines(self) -> int:
        """Clear completed lines and return number of lines cleared."""
        try:
            lines_to_clear = []
            for i, row in enumerate(self.grid):
                if all(cell != 0 for cell in row):
                    lines_to_clear.append(i)
            
            # Remove lines from bottom to top to maintain indices
            for line in reversed(lines_to_clear):
                del self.grid[line]
                self.grid.insert(0, [0] * GRID_WIDTH)
            
            lines_cleared = len(lines_to_clear)
            self.lines_cleared += lines_cleared
            # Score calculation: more lines = exponentially higher score
            if lines_cleared > 0:
                self.score += lines_cleared * 100 * (2 ** (lines_cleared - 1))
            
            return lines_cleared
        except Exception as e:
            print(f"Error clearing lines: {e}")
            return 0

    def check_game_over(self) -> bool:
        """Check if the game is over."""
        try:
            return self.check_collision() and self.current_piece['y'] <= 0
        except Exception as e:
            print(f"Error checking game over: {e}")
            return True

    def update(self) -> bool:
        """Update game state with improved error handling."""
        try:
            if self.game_over:
                return False
                
            # Move piece down
            if not self.move_piece(0, 1):
                # Piece can't move down, place it
                self.place_piece()
                self.clear_lines()
                
                # Create new piece
                self.current_piece = self.new_piece()
                
                # Check for game over
                if self.check_game_over():
                    self.game_over = True
                    return False
                    
            return True
        except Exception as e:
            print(f"Error updating game: {e}")
            self.game_over = True
            return False

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the game with improved graphics and score display."""
        try:
            # Clear screen
            screen.fill(BLACK)
            
            # Draw grid background
            for y in range(GRID_HEIGHT):
                for x in range(GRID_WIDTH):
                    rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                    pygame.draw.rect(screen, DARK_GRAY, rect, 1)
            
            # Draw placed pieces
            for y, row in enumerate(self.grid):
                for x, color in enumerate(row):
                    if color:
                        rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                        pygame.draw.rect(screen, color, rect)
                        pygame.draw.rect(screen, WHITE, rect, 1)
            
            # Draw current piece
            if self.current_piece:
                for y, row in enumerate(self.current_piece['shape']):
                    for x, cell in enumerate(row):
                        if cell:
                            abs_x = (self.current_piece['x'] + x) * GRID_SIZE
                            abs_y = (self.current_piece['y'] + y) * GRID_SIZE
                            rect = pygame.Rect(abs_x, abs_y, GRID_SIZE, GRID_SIZE)
                            pygame.draw.rect(screen, self.current_piece['color'], rect)
                            pygame.draw.rect(screen, WHITE, rect, 2)
            
            # Draw score area
            self.draw_ui(screen)
            
        except Exception as e:
            print(f"Error drawing game: {e}")

    def draw_ui(self, screen: pygame.Surface) -> None:
        """Draw the user interface elements."""
        try:
            # Draw score area background
            score_rect = pygame.Rect(0, GRID_HEIGHT * GRID_SIZE, WIDTH, SCORE_AREA_HEIGHT)
            pygame.draw.rect(screen, DARK_GRAY, score_rect)
            pygame.draw.rect(screen, WHITE, score_rect, 2)
            
            # Draw score text
            score_text = self.font.render(f"Score: {self.score}", True, WHITE)
            lines_text = self.small_font.render(f"Lines: {self.lines_cleared}", True, WHITE)
            
            screen.blit(score_text, (10, GRID_HEIGHT * GRID_SIZE + 10))
            screen.blit(lines_text, (10, GRID_HEIGHT * GRID_SIZE + 50))
            
            # Draw game over message
            if self.game_over:
                game_over_text = self.font.render("GAME OVER - Press R to Restart", True, RED)
                text_rect = game_over_text.get_rect(center=(WIDTH // 2, GRID_HEIGHT * GRID_SIZE + 50))
                screen.blit(game_over_text, text_rect)
                
        except Exception as e:
            print(f"Error drawing UI: {e}")

    def restart(self) -> None:
        """Restart the game."""
        try:
            self.__init__()
        except Exception as e:
            print(f"Error restarting game: {e}")

def main():
    """Main game loop with comprehensive error handling."""
    try:
        # Initialize display
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Tetris Game - Improved Version')
        clock = pygame.time.Clock()
        
        # Initialize game
        game = TetrisGame()
        
        print("Tetris Game Started!")
        print("Controls:")
        print("  Arrow Keys: Move piece")
        print("  Up Arrow: Rotate piece")
        print("  R: Restart game (when game over)")
        print("  ESC: Quit game")
        
        running = True
        while running:
            try:
                # Handle events
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    elif event.type == pygame.KEYDOWN:
                        handle_key_press(event.key, game)
                
                # Update game state
                if not game.update():
                    # Game over or error occurred
                    if game.game_over:
                        print(f"Game Over! Final Score: {game.score}")
                
                # Draw everything
                game.draw(screen)
                pygame.display.flip()
                clock.tick(FPS)
                
            except pygame.error as e:
                print(f"Pygame error: {e}")
                break
            except Exception as e:
                print(f"Unexpected error in game loop: {e}")
                break
                
    except Exception as e:
        print(f"Critical error in main: {e}")
    finally:
        try:
            pygame.quit()
        except:
            pass
        print("Game closed.")

def handle_key_press(key: int, game: TetrisGame) -> None:
    """Handle keyboard input with validation."""
    try:
        if key == pygame.K_LEFT:
            game.move_piece(-1, 0)
        elif key == pygame.K_RIGHT:
            game.move_piece(1, 0)
        elif key == pygame.K_DOWN:
            game.move_piece(0, 1)
        elif key == pygame.K_UP:
            game.rotate_piece()
        elif key == pygame.K_r and game.game_over:
            print("Restarting game...")
            game.restart()
        elif key == pygame.K_ESCAPE:
            pygame.event.post(pygame.event.Event(pygame.QUIT))
    except Exception as e:
        print(f"Error handling key press: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)
