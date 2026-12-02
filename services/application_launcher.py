"""
Application launcher service - handles opening apps and websites
"""
import subprocess
import sys
import webbrowser
from config import log

class ApplicationLauncher:
    
    @staticmethod
    def launch_steam_game(app_id: str):
        """Launch a game via Steam"""
        try:
            if sys.platform == 'win32':
                url = f"steam://rungameid/{app_id}"
                subprocess.Popen(url, shell=True)
                log(f"Launched Steam game with app_id: {app_id}")
                return True
            else:
                log(f"Steam launch not supported on this platform")
                print("❌ Steam запуск не поддерживается на этой системе")
                return False
        except Exception as e:
            log(f"Error launching Steam game: {e}")
            print(f"❌ Ошибка при запуске игры: {e}")
            return False
    
    @staticmethod
    def open_website(url: str):
        """Open a website in default browser"""
        try:
            webbrowser.open(url)
            log(f"Opened website: {url}")
            return True
        except Exception as e:
            log(f"Error opening website: {e}")
            print(f"❌ Ошибка при открытии веб-сайта: {e}")
            return False
    
    @staticmethod
    def launch_application(app_name: str):
        """Launch an application by name/path"""
        try:
            if sys.platform == 'win32':
                subprocess.Popen(app_name)
            else:
                subprocess.Popen([app_name])
            log(f"Launched application: {app_name}")
            return True
        except Exception as e:
            log(f"Error launching application: {e}")
            print(f"❌ Ошибка при запуске приложения: {e}")
            return False
    
    @staticmethod
    def execute_action(action_type: str, **kwargs):
        """
        Execute an action based on type
        
        Args:
            action_type: 'steam', 'web', or 'app'
            **kwargs: parameters specific to action type
        """
        if action_type == 'steam':
            return ApplicationLauncher.launch_steam_game(kwargs.get('app_id'))
        elif action_type == 'web':
            return ApplicationLauncher.open_website(kwargs.get('url'))
        elif action_type == 'app':
            return ApplicationLauncher.launch_application(kwargs.get('path'))
        else:
            log(f"Unknown action type: {action_type}")
            return False
