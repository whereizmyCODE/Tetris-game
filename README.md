# Tetris Game
A fully functional Tetris game built with Python and Pygame, featuring improved code quality, error handling, and modern gameplay mechanics.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Pygame](https://img.shields.io/badge/Pygame-2.0+-green.svg)](https://www.pygame.org/)
[![Code Style](https://img.shields.io/badge/Code%20Style-PEP%208-blue.svg)](https://www.python.org/dev/peps/pep-0008/)


![Tetris Game](https://via.placeholder.com/600x400/000000/FFFFFF?text=Tetris+Game+Preview)

## Features

### Core Gameplay
- Classic Tetris mechanics with 7 different piece types
- Piece rotation with proper collision detection
- Line clearing with exponential scoring system
- Game over detection and restart functionality
- Real-time score and lines cleared display

### Improvements Made
- **Fixed rotation bug** - Proper matrix rotation algorithm
- **Enhanced collision detection** - Improved boundary checking
- **Game over handling** - Proper game state management
- **Score display** - Real-time UI with score and lines cleared
- **Input validation** - Robust keyboard input handling
- **Error handling** - Comprehensive try-catch blocks throughout
- **Code quality** - Type hints, docstrings, and clean architecture

### Visual Enhancements
- Grid lines for better piece visibility
- Color-coded pieces with consistent mapping
- Score area with game statistics
- Game over screen with restart instructions


## Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/whereizmyCODE/Tetris-game.git
   cd Tetris-game
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the game**
   ```bash
   python "tetris game.py"
   ```

## How to Play

### Controls
| Key | Action |
|-----|--------|
| `←` `→` `↓` | Move piece left/right/down |
| `↑` | Rotate piece |
| `R` | Restart game (when game over) |
| `ESC` | Quit game |

### Game Rules
- Fill complete horizontal lines to clear them and score points
- Score increases exponentially with multiple line clears (Tetris = 4x multiplier!)
- Game ends when pieces reach the top of the playing field
- Press `R` to restart after game over

## Project Structure

```
tetris-game/
├── tetris game.py      # Main game file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Technical Details

- **Language**: Python 3.7+
- **Graphics**: Pygame 2.0+
- **Architecture**: Object-oriented design with proper separation of concerns
- **Error Handling**: Comprehensive exception handling throughout
- **Type Safety**: Type hints for better code maintainability


## Development

### Code Quality Features
- Comprehensive error handling with try-catch blocks
- Proper input validation and type checking
- Type hints for better code clarity
- Detailed docstrings for all methods
- PEP 8 compliant code style
- Clean, maintainable architecture

### Key Improvements Over Original
- Fixed critical rotation bug that caused type errors
- Added robust collision detection with boundary validation
- Implemented proper game state management
- Enhanced user interface with real-time score display
- Added comprehensive input validation
- Improved code documentation and type safety


## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Acknowledgments

- Inspired by the classic Tetris game
- Built with [Pygame](https://www.pygame.org/) graphics library
- Thanks to the Python community for excellent documentation and tools

---

**Star this repository if you found it helpful!**
