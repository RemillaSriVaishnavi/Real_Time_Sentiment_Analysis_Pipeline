import os
import sys
import unittest

# Add sentiment_analyzer directory to Python path
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "sentiment_analyzer"
        )
    )
)

from main import analyze_sentiment


class TestSentimentAnalyzer(unittest.TestCase):

    def test_positive_sentiment(self):

        result = analyze_sentiment(
            "I absolutely love this product. It is fantastic!"
        )

        self.assertEqual(
            result["sentiment_label"],
            "POSITIVE"
        )

        self.assertGreater(
            result["sentiment_score"],
            0.05
        )

    def test_negative_sentiment(self):

        result = analyze_sentiment(
            "This is terrible. I hate it and I am very disappointed."
        )

        self.assertEqual(
            result["sentiment_label"],
            "NEGATIVE"
        )

        self.assertLess(
            result["sentiment_score"],
            -0.05
        )

    def test_neutral_sentiment(self):

        result = analyze_sentiment(
            "The item arrived on time as expected."
        )

        self.assertEqual(
            result["sentiment_label"],
            "NEUTRAL"
        )

        self.assertAlmostEqual(
            result["sentiment_score"],
            0.0,
            delta=0.5
        )

    def test_empty_string(self):

        with self.assertRaises(ValueError):

            analyze_sentiment("")

    def test_non_string_input(self):

        with self.assertRaises(ValueError):

            analyze_sentiment(123)


if __name__ == "__main__":
    unittest.main()