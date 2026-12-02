"""
Command processor - matches user input to configured commands and applications
"""
from typing import Optional, Tuple
from config import CONFIG, log
from services.application_launcher import ApplicationLauncher

class CommandProcessor:
    
    def __init__(self):
        self.applications = CONFIG.get('applications', {})
        self.commands = CONFIG.get('commands', {})
    
    def process(self, user_input: str) -> bool:
        """
        Process user input and execute corresponding action
        
        Args:
            user_input: Text command from user
            
        Returns:
            True if command was processed, False otherwise
        """
        user_input = user_input.lower().strip()
        log(f"Processing input: '{user_input}'")
        
        # Check if it's a system command
        if self._process_command(user_input):
            return True
        
        # Check if it's an application launch
        if self._process_application(user_input):
            return True
        
        # Command not recognized
        print("❓ Я не знаю такую команду. Напиши 'помощь' для списка команд.")
        return False
    
    def _process_command(self, user_input: str) -> bool:
        """Check and process system commands"""
        for cmd_name, cmd_config in self.commands.items():
            keywords = cmd_config.get('keywords', [])
            if any(keyword in user_input for keyword in keywords):
                return self._execute_command(cmd_name)
        return False
    
    def _process_application(self, user_input: str) -> bool:
        """Check and process application launches"""
        for app_name, app_config in self.applications.items():
            keywords = app_config.get('keywords', [])
            if any(keyword in user_input for keyword in keywords):
                return self._execute_application(app_name, app_config)
        return False
    
    def _execute_command(self, cmd_name: str) -> bool:
        """Execute a system command"""
        if cmd_name == 'exit':
            print("👋 До свидания!")
            return True
        elif cmd_name == 'help':
            self._show_help()
            return True
        return False
    
    def _execute_application(self, app_name: str, app_config: dict) -> bool:
        """Execute an application launch"""
        action_type = app_config.get('action')
        description = app_config.get('description', app_name)
        
        log(f"Executing application: {app_name} ({action_type})")
        print(f"⏳ Запускаю {description}...")
        
        if action_type == 'steam':
            return ApplicationLauncher.execute_action(
                'steam',
                app_id=app_config.get('app_id')
            )
        elif action_type == 'web':
            return ApplicationLauncher.execute_action(
                'web',
                url=app_config.get('url')
            )
        elif action_type == 'app':
            return ApplicationLauncher.execute_action(
                'app',
                path=app_config.get('path')
            )
        
        return False
    
    def _show_help(self):
        """Display available commands and applications"""
        print("\n" + "="*50)
        print("📋 СПИСОК ДОСТУПНЫХ КОМАНД И ПРИЛОЖЕНИЙ")
        print("="*50)
        
        print("\n🎮 ПРИЛОЖЕНИЯ:")
        for app_name, app_config in self.applications.items():
            keywords = app_config.get('keywords', [])
            description = app_config.get('description', app_name)
            print(f"  • {description}")
            print(f"    Команды: {', '.join(keywords)}")
        
        print("\n⚙️ СИСТЕМНЫЕ КОМАНДЫ:")
        for cmd_name, cmd_config in self.commands.items():
            keywords = cmd_config.get('keywords', [])
            description = cmd_config.get('description', cmd_name)
            print(f"  • {description}")
            print(f"    Команды: {', '.join(keywords)}")
        
        print("\n" + "="*50 + "\n")
