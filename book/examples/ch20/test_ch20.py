import unittest
from ch20 import Task

class ChapterTests(unittest.TestCase):
    def test_approval_for_current_version(self):
        task = Task("review simulated telemetry")
        task.approve(task.digest(), task.version, True)
        self.assertEqual(task.state, "approved")

    def test_unauthorized_reviewer_rejected(self):
        task = Task("proposal")
        with self.assertRaises(PermissionError):
            task.approve(task.digest(), task.version, False)

    def test_revision_invalidates_old_digest(self):
        task = Task("proposal A")
        old_digest, old_version = task.digest(), task.version
        task.revise("proposal B")
        with self.assertRaises(ValueError):
            task.approve(old_digest, old_version, True)

    def test_double_approval_rejected(self):
        task = Task("proposal")
        task.approve(task.digest(), task.version, True)
        with self.assertRaises(ValueError):
            task.approve(task.digest(), task.version, True)

    def test_version_changes_even_when_text_repeats(self):
        task = Task("same")
        old_digest, old_version = task.digest(), task.version
        task.revise("same")
        self.assertNotEqual(task.version, old_version)
        self.assertNotEqual(task.digest(), old_digest)

    def test_stale_version_rejected(self):
        task = Task("proposal")
        with self.assertRaises(ValueError):
            task.approve(task.digest(), task.version + 1, True)

    def test_empty_proposal_rejected(self):
        with self.assertRaises(ValueError):
            Task(" ")

    def test_approval_requires_exact_true(self):
        task = Task("proposal")
        with self.assertRaises(PermissionError):
            task.approve(task.digest(), task.version, 1)
