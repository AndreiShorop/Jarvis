import sys
import unittest
from unittest.mock import MagicMock, patch

import main


class UnknownValueError(Exception):
    pass


class RequestError(Exception):
    pass


class WaitTimeoutError(Exception):
    pass


class VoiceTests(unittest.TestCase):
    def setUp(self):
        self.sr = MagicMock()
        self.sr.UnknownValueError = UnknownValueError
        self.sr.RequestError = RequestError
        self.sr.WaitTimeoutError = WaitTimeoutError
        self.recognizer = self.sr.Recognizer.return_value
        self.processor = MagicMock()
        self.processor.commands = {"exit": {"keywords": ["выход"]}}

    def run_voice(self):
        with patch.dict(sys.modules, {"speech_recognition": self.sr}):
            return main.run_voice(self.processor)

    def test_voice_recovers_from_silence_and_unrecognized_speech(self):
        self.recognizer.listen.side_effect = [WaitTimeoutError(), "audio1", "audio2", "audio3"]
        self.recognizer.recognize_google.side_effect = [
            UnknownValueError(), "открой ютуб", "выход"
        ]

        self.assertEqual(self.run_voice(), 0)
        self.assertEqual(
            self.processor.process.call_args_list,
            [unittest.mock.call("открой ютуб"), unittest.mock.call("выход")],
        )
        self.recognizer.recognize_google.assert_called_with("audio3", language="ru-RU")

    def test_request_error_exits_without_processing(self):
        self.recognizer.recognize_google.side_effect = RequestError("offline")
        with patch("builtins.print") as output:
            self.assertEqual(self.run_voice(), 1)
        self.processor.process.assert_not_called()
        self.assertIn("offline", str(output.call_args_list))

    def test_microphone_failure_is_reported(self):
        self.sr.Microphone.side_effect = OSError("no microphone")
        with patch("builtins.print") as output:
            self.assertEqual(self.run_voice(), 1)
        self.assertIn("no microphone", str(output.call_args_list))

    def test_dc_offset_is_removed_from_stream(self):
        import audioop
        import struct

        offset = 5000
        chunk = struct.pack("<4h", offset + 100, offset - 100, offset + 100, offset - 100)
        stream = MagicMock()
        stream.read.return_value = chunk
        blocked = main.DCBlockedStream(stream, 2)

        result = blocked.read(4)

        self.assertLess(abs(audioop.avg(result, 2)), 10)
        self.assertGreater(audioop.rms(result, 2), 50)
        blocked.close()
        stream.close.assert_called_once()

    def test_text_mode_uses_configured_exit(self):
        self.processor.commands["exit"]["keywords"] = ["завершить"]
        with patch("builtins.input", side_effect=["помощь", "завершить"]):
            self.assertEqual(main.run_text(self.processor), 0)
        self.assertEqual(self.processor.process.call_count, 2)


if __name__ == "__main__":
    unittest.main()
