import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.coaching.voice_pipeline import VoicePipeline


class _FakeLLM:
    def give_feedback(self, event, issue):
        return f"cue:{event}:{issue}"


class _FakeTTS:
    def speak(self, text, lang="en"):
        return b"mp3-bytes"


class TestVoicePipeline(unittest.TestCase):
    def test_squat_too_high_triggers_cue(self):
        vp = VoicePipeline(_FakeLLM(), _FakeTTS())
        out = vp.process_event(
            "ongoing_form_check",
            "Squats",
            {"depth_status": "TOO HIGH", "back_angle": 170},
        )
        self.assertIsNotNone(out)
        self.assertIn("not deep enough", out[1])

    def test_good_form_returns_none(self):
        vp = VoicePipeline(_FakeLLM(), _FakeTTS())
        out = vp.process_event(
            "ongoing_form_check",
            "Squats",
            {"depth_status": "GOOD DEPTH", "back_angle": 170},
        )
        self.assertIsNone(out)

    def test_workout_started_always_speaks(self):
        vp = VoicePipeline(_FakeLLM(), _FakeTTS())
        out = vp.process_event("workout_started", "Squats", {})
        self.assertIsNotNone(out)
        self.assertEqual(out[0], b"mp3-bytes")


if __name__ == "__main__":
    unittest.main()
