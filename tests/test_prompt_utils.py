import unittest

from prompt_utils import render_template, validate_experiment, compare_responses


class TestPromptUtils(unittest.TestCase):
    def test_render_template_replaces_placeholder(self):
        result = render_template("Explain {topic} simply.", topic="QR decomposition")
        self.assertEqual(result, "Explain QR decomposition simply.")

    def test_render_template_rejects_missing_value(self):
        with self.assertRaises(ValueError):
            render_template("Explain {topic} to {audience}.", topic="AI")

    def test_validate_experiment_accepts_complete_record(self):
        record = {
            "technique": "zero-shot",
            "input": "Explain AI",
            "prompt": "Explain AI simply",
            "response": "AI is...",
        }
        self.assertTrue(validate_experiment(record))

    def test_validate_experiment_rejects_incomplete_record(self):
        self.assertFalse(validate_experiment({"technique": "zero-shot"}))

    def test_compare_responses_counts_words(self):
        result = compare_responses("Too short", "This is a longer answer")
        self.assertEqual(result["before_word_count"], 2)
        self.assertEqual(result["after_word_count"], 5)
        self.assertEqual(result["word_count_change"], 3)
        self.assertTrue(result["both_present"])


if __name__ == "__main__":
    unittest.main()
