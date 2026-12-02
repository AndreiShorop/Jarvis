"""Entry point for the Jarvis assistant."""

import argparse
import audioop

from config import AMBIENT_NOISE_DURATION, LANGUAGE, LISTEN_TIMEOUT
from core.command_processor import CommandProcessor


def process_command(processor: CommandProcessor, text: str) -> bool:
    """Process a command and return whether the assistant should continue."""
    processor.process(text)
    exit_keywords = processor.commands.get("exit", {}).get("keywords", [])
    return not any(keyword in text.lower() for keyword in exit_keywords)


def run_text(processor: CommandProcessor) -> int:
    print("Введи команду или 'помощь'; для выхода введи 'выход'.")
    while True:
        try:
            text = input("Ты: ").strip()
        except EOFError:
            return 0
        if text and not process_command(processor, text):
            return 0


PREFERRED_INPUTS = ("pulse", "pipewire")


class DCBlockedStream:
    """Removes the constant offset some microphones produce.

    SpeechRecognition measures loudness including the offset, which inflates the
    energy threshold so that real speech never exceeds it.
    """

    def __init__(self, stream, sample_width: int):
        self._stream = stream
        self._width = sample_width

    def read(self, size, *args, **kwargs):
        data = self._stream.read(size, *args, **kwargs)
        return audioop.bias(data, self._width, -audioop.avg(data, self._width))

    def __getattr__(self, name):
        return getattr(self._stream, name)


def find_microphone_index(sr, requested=None):
    """Pick a sound-server input; the raw ALSA 'default' device can hang on Linux."""
    names = sr.Microphone.list_microphone_names()
    if requested is not None:
        return requested
    for preferred in PREFERRED_INPUTS:
        for index, name in enumerate(names):
            if name == preferred:
                return index
    return None


def run_voice(processor: CommandProcessor, device_index=None) -> int:
    try:
        import speech_recognition as sr
    except ModuleNotFoundError as error:
        if error.name != "speech_recognition":
            raise
        print("Установи зависимости: python -m pip install -r requirements.txt")
        return 1

    recognizer = sr.Recognizer()
    try:
        microphone = sr.Microphone(device_index=find_microphone_index(sr, device_index))
    except AttributeError as error:
        print(f"Не удалось подключить микрофон: {error}")
        return 1
    except OSError as error:
        print(f"Не удалось открыть микрофон: {error}")
        return 1

    try:
        with microphone as source:
            source.stream = DCBlockedStream(source.stream, source.SAMPLE_WIDTH)
            print("Настраиваю микрофон...")
            recognizer.adjust_for_ambient_noise(source, duration=AMBIENT_NOISE_DURATION)
            print("Скажи команду или 'выход' для завершения.")
            while True:
                try:
                    audio = recognizer.listen(
                        source, timeout=LISTEN_TIMEOUT, phrase_time_limit=5
                    )
                except sr.WaitTimeoutError:
                    continue
                try:
                    text = recognizer.recognize_google(audio, language=LANGUAGE)
                except sr.UnknownValueError:
                    print("Не расслышал, повтори.")
                    continue
                except sr.RequestError as error:
                    print(f"Ошибка сервиса распознавания речи: {error}")
                    return 1
                print(f"Ты: {text}")
                if not process_command(processor, text):
                    return 0
    except OSError as error:
        print(f"Ошибка микрофона: {error}")
        return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Jarvis assistant")
    parser.add_argument("--text", action="store_true", help="вводить команды с клавиатуры")
    parser.add_argument("--device", type=int, help="индекс микрофона (см. --list-devices)")
    parser.add_argument("--list-devices", action="store_true", help="показать микрофоны")
    args = parser.parse_args()

    if args.list_devices:
        import speech_recognition as sr

        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print(index, name)
        return 0

    print("🤖 Добро пожаловать в Jarvis Assistant!")
    processor = CommandProcessor()
    try:
        if args.text:
            return run_text(processor)
        return run_voice(processor, args.device)
    except KeyboardInterrupt:
        print("\n👋 До свидания!")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
