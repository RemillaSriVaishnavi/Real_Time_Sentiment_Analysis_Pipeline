import base64
import json
import logging

from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize the sentiment model globally (recommended for Cloud Functions)
analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(text: str) -> dict:
    """
    Analyze sentiment of the given text using NLTK VADER.
    Returns sentiment label and score.
    """

    if not text or not isinstance(text, str):
        raise ValueError("Input text must be a non-empty string.")

    scores = analyzer.polarity_scores(text)
    compound_score = scores["compound"]

    if compound_score >= 0.05:
        label = "POSITIVE"
    elif compound_score <= -0.05:
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"

    return {
        "text": text,
        "sentiment_label": label,
        "sentiment_score": compound_score
    }


def process_pubsub_message(event, context):
    """
    Cloud Function entry point.
    Processes Pub/Sub messages and performs sentiment analysis.
    """

    try:

        if "data" not in event:
            logger.error("No data found in Pub/Sub message.")
            return

        message_data = base64.b64decode(event["data"]).decode("utf-8")

        message_json = json.loads(message_data)

        text = message_json.get("text")

        if not text:
            logger.warning("Missing 'text' field in Pub/Sub message.")
            return

        result = analyze_sentiment(text)

        logger.info(
            json.dumps(
                {
                    "original_text": result["text"],
                    "sentiment_label": result["sentiment_label"],
                    "sentiment_score": result["sentiment_score"],
                }
            )
        )

    except json.JSONDecodeError:
        logger.error("Invalid JSON payload received.")

    except ValueError as e:
        logger.error(str(e))

    except Exception as e:
        logger.exception(f"Unexpected error: {str(e)}")