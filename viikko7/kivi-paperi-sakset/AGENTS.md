# Project Instructions

## Project setup
- This is a Python project managed with `uv`.
- Use `uv` for installing dependencies and running the application.
- Do not use pip.
- Avoid port 5000 because it may already be in use on macOS. Use port 5001.

## Existing game logic
- Reuse the existing Kivi-Paperi-Sakset game classes and factory.
- Do not reimplement the game logic in the web application.
- Keep the existing Template Method design.
- Keep the three game modes working.

## Web application
- Create a simple, clean web interface.
- The user must be able to select between all three game modes.
- Display the game state and results clearly.
- A game normally ends when a player reaches 5 wins.
- Keep the implementation simple and avoid unnecessary features.

## Testing
- Use Robot Framework for browser acceptance tests.
- Make the tests runnable with a clear command.
- Test all three game modes and the game-ending rules.
- Keep tests independent and readable.