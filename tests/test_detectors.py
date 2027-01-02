import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.base_exercise import BaseExercise
from detectors.biceps_curl import BicepsCurlDetector
from detectors.lunges import LungesDetector
from detectors.pushup import PushUpDetector
from detectors.shoulder_press import ShoulderPressDetector
from detectors.squat import SquatDetector


class _LM:
    def __init__(self, x, y, visibility=0.9):
        self.x = x
        self.y = y
        self.visibility = visibility


def _landmarks_from(points):
    lms = [_LM(0.0, 0.0, 0.0) for _ in range(33)]
    for idx, (x, y) in points.items():
        lms[idx] = _LM(x, y, 0.9)
    return lms


def _pt(cx, cy, r, deg):
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


def _squat_frame(knee_deg):
    hip, knee = (0.5, 0.4), (0.5, 0.6)
    ankle = _pt(knee[0], knee[1], 0.2, -90 + knee_deg)
    shoulder = (0.5, 0.15)
    return _landmarks_from(
        {
            11: shoulder, 12: shoulder,
            23: hip, 24: hip,
            25: knee, 26: knee,
            27: ankle, 28: ankle,
        }
    )


def _elbow_frame(elbow_deg):
    shoulder, elbow = (0.4, 0.4), (0.5, 0.55)
    base = math.degrees(math.atan2(shoulder[1] - elbow[1], shoulder[0] - elbow[0]))
    wrist = _pt(elbow[0], elbow[1], 0.15, base + elbow_deg)
    return _landmarks_from(
        {
            11: shoulder, 12: shoulder,
            13: elbow, 14: elbow,
            15: wrist, 16: wrist,
            23: (0.5, 0.3), 24: (0.5, 0.3),
            25: (0.5, 0.5), 26: (0.5, 0.5),
            27: (0.5, 0.75), 28: (0.5, 0.75),
        }
    )


class _AngleProbe(BaseExercise):
    def process(self, landmarks):
        return {}

    def reset(self):
        self.reps = 0
        self.stage = None


class TestDetectors(unittest.TestCase):
    def test_angle_math(self):
        probe = _AngleProbe()
        self.assertAlmostEqual(probe.calculate_angle((1, 0), (0, 0), (0, 1)), 90.0, places=5)
        self.assertAlmostEqual(probe.calculate_angle((1, 0), (0, 0), (-1, 0)), 180.0, places=5)
        self.assertEqual(probe.calculate_angle((0, 0), (0, 0), (1, 1)), 0.0)

    def test_squat_rep_and_visibility_gate(self):
        det = SquatDetector()
        det.process(_squat_frame(170))
        self.assertEqual(det.reps, 0)
        det.process(_squat_frame(95))
        self.assertEqual(det.stage, "down")
        det.process(_squat_frame(170))
        self.assertEqual(det.reps, 1)

        det.reset()
        self.assertEqual(det.reps, 0)
        self.assertIsNone(det.stage)

        for ang in (170, 95, 170):
            frame = _squat_frame(ang)
            frame[25].visibility = 0.5
            frame[26].visibility = 0.5
            det.process(frame)
        self.assertEqual(det.reps, 0)

    def test_pushup_rep_counting(self):
        det = PushUpDetector()
        for ang in (170, 80, 170):
            det.process(_elbow_frame(ang))
        self.assertEqual(det.reps, 1)

    def test_biceps_curl_rep_counting(self):
        det = BicepsCurlDetector()
        for ang in (170, 40, 170):
            det.process(_elbow_frame(ang))
        self.assertEqual(det.reps, 1)

    def test_shoulder_press_rep_counting(self):
        det = ShoulderPressDetector()
        for ang in (80, 170, 80):
            det.process(_elbow_frame(ang))
        self.assertEqual(det.reps, 1)

    def test_lunges_rep_counting(self):
        det = LungesDetector()
        for ang in (170, 95, 170):
            det.process(_squat_frame(ang))
        self.assertEqual(det.reps, 1)


if __name__ == "__main__":
    unittest.main()
