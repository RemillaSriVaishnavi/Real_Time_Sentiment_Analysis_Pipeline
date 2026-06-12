import os
import json
import time

from google.cloud import pubsub_v1


def publish_message(publisher, topic_path, message):
    """
    Publish a single message to a Pub/Sub topic.
    """

    data = json.dumps(message).encode("utf-8")

    future = publisher.publish(topic_path, data)

    print(f"Published message ID: {future.result()}")


def main():

    project_id = os.getenv("GCP_PROJECT_ID")
    topic_id = os.getenv("PUB_SUB_TOPIC_ID")

    if not project_id:
        print("Error: GCP_PROJECT_ID environment variable is not set.")
        return

    if not topic_id:
        print("Error: PUB_SUB_TOPIC_ID environment variable is not set.")
        return

    publisher = pubsub_v1.PublisherClient()

    topic_path = publisher.topic_path(project_id, topic_id)

    try:

        with open("sample_texts.json", "r", encoding="utf-8") as file:

            sample_texts = json.load(file)

        for message in sample_texts:

            publish_message(
                publisher,
                topic_path,
                message
            )

            time.sleep(1)

    except FileNotFoundError:

        print("sample_texts.json file not found.")

    except Exception as e:

        print(f"Publishing failed: {e}")


if __name__ == "__main__":
    main()