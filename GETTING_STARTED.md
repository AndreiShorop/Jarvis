# Jarvis Assistant - Getting Started Guide

## 🚀 Быстрый старт

### Шаг 1: Запуск программы

```bash
cd /home/andrey112/VSCODE_Projects/Jarvis
python3 main.py
```

### Шаг 2: Вводите команды

```
🤖 Добро пожаловать в Jarvis Assistant!
   Введи команду или напиши 'помощь' для списка команд
   Введи 'выход' для завершения

Ты: помощь
```

## 📚 Доступные команды

### 1. Справка
```
Ты: помощь
```
Показывает список всех доступных команд и приложений.

### 2. Запуск приложений

#### YouTube
```
Ты: открой youtube
Assisteant: ⏳ Запускаю YouTube...
```

Или альтернативные команды:
- "ютуб"
- "тубе"

#### Dota 2 (Windows только)
```
Ты: запусти дота
Assisteant: ⏳ Запускаю Dota 2...
```

Или альтернативные команды:
- "дота"
- "dota"

#### Firefox
```
Ты: firefox
Assisteant: ⏳ Запускаю Firefox...
```

Или альтернативные команды:
- "браузер"
- "браузер firefox"

#### Visual Studio Code
```
Ты: vscode
Assisteant: ⏳ Запускаю Visual Studio Code...
```

Или альтернативные команды:
- "код"
- "visual studio code"

### 3. Выход
```
Ты: выход
Assisteant: 👋 До свидания!
```

Или альтернативные команды:
- "выключись"
- "exit"
- "quit"

Также можно использовать `Ctrl+C`.

## 🔧 Добавление новых команд

Отредактируй файл `config/applications.json`:

```json
{
  "applications": {
    "my_app": {
      "keywords": ["команда1", "команда2"],
      "action": "app",
      "path": "app.exe",
      "description": "Мое приложение"
    }
  }
}
```

**Примеры:**

### Запуск приложения
```json
{
  "my_app": {
    "keywords": ["открой мою программу", "my app"],
    "action": "app",
    "path": "C:/Program Files/MyApp/myapp.exe",
    "description": "Мое приложение"
  }
}
```

### Открыть веб-сайт
```json
{
  "github": {
    "keywords": ["открой гитхаб", "github"],
    "action": "web",
    "url": "https://github.com",
    "description": "GitHub"
  }
}
```

### Запустить игру на Steam
```json
{
  "counter_strike": {
    "keywords": ["cs", "counter strike"],
    "action": "steam",
    "app_id": "730",
    "description": "Counter-Strike 2"
  }
}
```

**Как найти Steam App ID?**
1. Откройте магазин Steam
2. Найдите нужную игру
3. URL будет выглядеть так: `https://store.steampowered.com/app/570/`
4. Число `570` и есть App ID

## 📖 Структура конфигурации

```json
{
  "applications": {
    "app_name": {
      "keywords": ["keyword1", "keyword2"],    // Массив ключевых слов
      "action": "app|web|steam",               // Тип действия
      "path": "...",                           // Для action='app'
      "url": "...",                            // Для action='web'
      "app_id": "...",                         // Для action='steam'
      "description": "..."                     // Описание приложения
    }
  },
  "commands": {
    "command_name": {
      "keywords": ["keyword1"],                // Ключевые слова
      "description": "..."                     // Описание команды
    }
  }
}
```

## 🧪 Тестирование

Запуск тестов:

```bash
python3 test.py
```

Вывод:
```
🧪 Запуск тестов командного процессора

Test: Should show help
Input: 'помощь'
...

Test: Should open YouTube
Input: 'открой youtube'
...
```

## 🐛 Отладка

Для включения debug-логирования отредактируй `config.py`:

```python
DEBUG = True  # Включить логирование
```

Пример вывода с debug:
```
[DEBUG] User input: открой youtube
[DEBUG] Processing input: 'открой youtube'
[DEBUG] Executing application: youtube (web)
⏳ Запускаю YouTube...
[DEBUG] Opened website: https://www.youtube.com
```

## 📱 Примеры использования в реальных сценариях

### Сценарий 1: Быстрый запуск игры
```
Ты: помощь
Assisteant: [Показывает список команд]

Ты: запусти дота
Assisteant: ⏳ Запускаю Dota 2...
[Steam запускает Dota 2]
```

### Сценарий 2: Работа с браузером
```
Ты: открой youtube
Assisteant: ⏳ Запускаю YouTube...
[Браузер открывает YouTube]

Ты: firefox
Assisteant: ⏳ Запускаю Firefox...
[Запускается Firefox]
```

### Сценарий 3: Запуск IDE
```
Ты: vscode
Assisteant: ⏳ Запускаю Visual Studio Code...
[Запускается VS Code]

Ты: код
Assisteant: ⏳ Запускаю Visual Studio Code...
[Запускается VS Code]
```

## ❓ Часто задаваемые вопросы

**Q: Почему Steam запуск не работает на Linux?**
A: Steam URI схема (`steam://rungameid/`) поддерживается только на Windows. На Linux нужно использовать другой способ запуска игр.

**Q: Как добавить свое приложение?**
A: Отредактируй `config/applications.json` и добавь новую запись с типом `app`, указав путь к исполняемому файлу.

**Q: Программа не запускается, что делать?**
A: Проверь:
1. Python 3.11+ установлен: `python3 --version`
2. Находишься в правильной директории: `cd /home/andrey112/VSCODE_Projects/Jarvis`
3. Включи debug логирование в `config.py` для подробной информации

**Q: Как изменить язык?**
A: В `config.py` измени значение `LANGUAGE = "ru-RU"` на другую локаль.

## 🎓 Образование

Этот проект хорош для изучения:
- Python 3 и ООП
- Работа с конфигурационными файлами (JSON)
- Запуск внешних процессов
- Работа с микрофоном и голосом (в следующих версиях)
- API Windows (Steam URI scheme)

## 📝 Версия

**Текущая версия:** 0.1.0 (MVP)
**Дата:** 26 ноября 2024
**Статус:** ✅ Работает и готов к расширению

## 🚀 Следующие версии

Версия 0.2.0 добавит:
- Распознавание речи через микрофон
- Работу в фоне

Версия 0.3.0 добавит:
- AI-интеграцию для понимания естественного языка
- Контекстное понимание команд

Версия 0.4.0 добавит:
- Графический интерфейс
- Системный трей
- Настройки приложения
