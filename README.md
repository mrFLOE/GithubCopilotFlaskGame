# Flask Application Game

This is a Flask-based web application that provides three interactive games for users to play:

1. **Rock-Paper-Scissors**
2. **Memory Challenge**
3. **Word Scramble**

## Features

- **Rock-Paper-Scissors**: Play against the computer and keep track of your wins, losses, and draws.
- **Memory Challenge**: Test your memory by recalling a displayed word.
- **Word Scramble**: Unscramble the letters to guess the correct word.
- Session-based scoring to track progress for each game.

## Prerequisites

- Python 3.7+
- Flask library

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd FlaskApplicationGame
   ```
3. Install the required dependencies:
   ```bash
   pip install flask
   ```

## Usage

1. Run the application:
   ```bash
   python app.py
   ```
2. Open your web browser and go to:
   ```
   http://127.0.0.1:5000/
   ```
3. Play the games by navigating to the respective routes:
   - `/rps` for Rock-Paper-Scissors
   - `/memory` for Memory Challenge
   - `/scramble` for Word Scramble

## File Structure

- `app.py`: Main application file containing the Flask routes and game logic.
- `templates/`: HTML templates for rendering the web pages.
  - `home.html`: Homepage template.
  - `rps.html`: Rock-Paper-Scissors game template.
  - `memory.html`: Memory Challenge game template.
  - `scramble.html`: Word Scramble game template.

## License

This project is licensed under the MIT License.