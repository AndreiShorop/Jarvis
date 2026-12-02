#!/usr/bin/env python3
"""
Final comprehensive test of Jarvis Assistant
"""

import json
from pathlib import Path
from core.command_processor import CommandProcessor

def test_config_file():
    """Test that config file exists and is valid"""
    print("✓ Testing config file...")
    config_file = Path("config/applications.json")
    assert config_file.exists(), "Config file not found"
    
    with open(config_file) as f:
        config = json.load(f)
    
    assert "applications" in config
    assert "commands" in config
    assert len(config["applications"]) > 0
    print(f"  ✓ Config file valid ({len(config['applications'])} apps, {len(config['commands'])} commands)")

def test_command_processor():
    """Test command processor"""
    print("✓ Testing CommandProcessor...")
    processor = CommandProcessor()
    
    # Test help command
    result = processor.process("помощь")
    assert result == True
    print("  ✓ Help command works")
    
    # Test application launch (should not fail, just log)
    result = processor.process("youtube")
    assert result == True
    print("  ✓ Application command works")
    
    # Test unknown command
    result = processor.process("xyz123unknown")
    assert result == False
    print("  ✓ Unknown command handling works")

def test_imports():
    """Test that all modules can be imported"""
    print("✓ Testing imports...")
    
    try:
        from services.application_launcher import ApplicationLauncher
        print("  ✓ ApplicationLauncher imported")
    except ImportError as e:
        raise AssertionError(f"Failed to import ApplicationLauncher: {e}")
    
    try:
        from core.command_processor import CommandProcessor
        print("  ✓ CommandProcessor imported")
    except ImportError as e:
        raise AssertionError(f"Failed to import CommandProcessor: {e}")

def test_file_structure():
    """Test that all required files exist"""
    print("✓ Testing file structure...")
    
    required_files = [
        "main.py",
        "config.py",
        "config/applications.json",
        "core/__init__.py",
        "core/command_processor.py",
        "services/__init__.py",
        "services/application_launcher.py",
    ]
    
    for file_path in required_files:
        path = Path(file_path)
        assert path.exists(), f"Missing file: {file_path}"
        print(f"  ✓ {file_path}")

def main():
    print("\n" + "="*60)
    print("🧪 JARVIS ASSISTANT - FINAL COMPREHENSIVE TEST")
    print("="*60 + "\n")
    
    try:
        test_imports()
        print()
        
        test_file_structure()
        print()
        
        test_config_file()
        print()
        
        test_command_processor()
        print()
        
        print("="*60)
        print("✅ ALL TESTS PASSED!")
        print("="*60)
        print("\n🎉 Jarvis Assistant is ready to use!\n")
        print("Command to run:")
        print("  python3 main.py\n")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}\n")
        return 1
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
