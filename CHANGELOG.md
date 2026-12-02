# Changelog

All notable changes to this project will be documented in this file.

## [0.1.0] - 2024-11-26

### Added
- **Initial MVP Release - Text-based Interface**
  - Simple command-line interface for testing
  - Command processor with keyword matching
  - Application launcher service (web, app, Steam)
  - Configurable commands in `config/applications.json`
  - Support for multiple keywords per command
  - Help system showing all available commands
  - Debug logging system
  - Basic error handling and user feedback

### Features
- **Applications Support**:
  - Launch Steam games (Windows only)
  - Open websites in default browser
  - Launch applications by name/path
  
- **Commands**:
  - Help command - shows all available commands and applications
  - Exit command - gracefully exit the assistant

- **Configuration**:
  - JSON-based configuration for applications
  - Easy to add new commands without code changes
  - Multilingual keyword support

### Project Structure
- `main.py` - Entry point with text interface
- `config.py` - Configuration and settings
- `core/command_processor.py` - Command matching and execution
- `services/application_launcher.py` - Application launching logic
- `config/applications.json` - Application and command definitions

## [0.2.0] - Planned

### Planned Features
- Speech recognition (Google API or local Whisper)
- Microphone input handling (PyAudio)
- Wake word detection ("Jarvis")
- Text-to-speech responses
- Command history

## [0.3.0] - Planned

### Planned Features
- AI integration (Ollama for local LLM)
- Natural language understanding
- Context awareness
- Multi-turn conversations

## [0.4.0] - Planned

### Planned Features
- Graphical User Interface (PySide6)
- System tray icon
- Settings panel
- Customizable hotkeys
- Windows startup integration

## [1.0.0] - Planned

### Planned Features
- Production-ready release
- PyInstaller EXE build
- Complete documentation
- User manual
