"""
Test script for Jarvis Assistant
"""
from core.command_processor import CommandProcessor

def test_commands():
    """Test various commands"""
    processor = CommandProcessor()
    
    test_cases = [
        ("помощь", "Should show help"),
        ("открой youtube", "Should open YouTube"),
        ("запусти дота", "Should launch Dota 2"),
        ("vscode", "Should launch VS Code"),
        ("firefox", "Should launch Firefox"),
        ("неизвестная команда", "Should show error"),
        ("выход", "Should exit"),
    ]
    
    print("🧪 Запуск тестов командного процессора\n")
    
    for command, description in test_cases:
        print(f"Test: {description}")
        print(f"Input: '{command}'")
        processor.process(command)
        print()

if __name__ == "__main__":
    test_commands()
