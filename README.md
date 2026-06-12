# Real-time Sentiment Analysis Inference Pipeline on Google Cloud Platform

## Project Overview

This project implements a **real-time sentiment analysis inference pipeline** using **Google Cloud Platform (GCP)** serverless services.

The application receives text messages through **Google Cloud Pub/Sub**, automatically triggers a **Google Cloud Function**, performs sentiment analysis using the **NLTK VADER** pre-trained model, and logs the inference results to **Google Cloud Logging**.

The architecture follows an **event-driven serverless design**, making it scalable, cost-effective, and suitable for production workloads.

## Features

* Event-driven architecture using Google Cloud Pub/Sub
* Google Cloud Function triggered automatically on new messages
* Lightweight NLTK VADER sentiment analysis model
* Automatic Cloud Logging integration
* Robust exception handling
* Environment variable configuration
* Unit testing using Python unittest
* PEP 8 compliant code
* Easily deployable and extensible


## Technology Stack
* Python 3.9
* Google Cloud Functions
* Google Cloud Pub/Sub
* Google Cloud Logging
* Google Cloud SDK (gcloud CLI)
* NLTK VADER
* unittest


## Project Structure

```
real-time-sentiment-analysis/

│
├── sentiment_analyzer/
│   ├── main.py
│   └── requirements.txt
│
├── tests/
│   └── test_sentiment.py
│
├── publisher.py
├── publisher_requirements.txt
├── sample_texts.json
├── README.md
```

## Architecture Diagram

```
                 sample_texts.json
                          │
                          │
                    publisher.py
                          │
                          │
                 Google Cloud Pub/Sub
                    Topic: sentiment-input
                          │
                          │
          Google Cloud Function Trigger
              process_pubsub_message()
                          │
                          │
                analyze_sentiment()
                          │
                          │
                  NLTK VADER Model
                          │
                          │
              Sentiment Label & Score
                          │
                          │
               Google Cloud Logging
```

## Prerequisites

* Google Cloud Account
* Billing Enabled
* Google Cloud SDK Installed
* Python 3.9 or newer
* Git
* VS Code (optional)


## GCP Project Setup

Create a new project
```
real-time-sentiment-analysis
```

Set the project

```
gcloud config set project PROJECT_ID
```

## Enable Required APIs

```
gcloud services enable pubsub.googleapis.com

gcloud services enable cloudfunctions.googleapis.com

gcloud services enable cloudbuild.googleapis.com

gcloud services enable logging.googleapis.com
```

### Create Pub/Sub Topic
```
gcloud pubsub topics create sentiment-input
```

### Create Pub/Sub Subscription
```
gcloud pubsub subscriptions create sentiment-input-subscription \
--topic=sentiment-input \
--ack-deadline=10 \
--message-retention-duration=604800s
```

## Install Cloud Function Dependencies

Navigate to
```
sentiment_analyzer/
```
Install
```
pip install -r requirements.txt
```

## Deploy Cloud Function
```
gcloud functions deploy sentiment-analyzer-function \
--runtime python39 \
--trigger-topic sentiment-input \
--entry-point process_pubsub_message \
--memory 256MB \
--region us-central1 \
--set-env-vars GCP_PROJECT_ID=YOUR_PROJECT_ID
```

## Publisher Setup
Install dependencies
```
pip install -r publisher_requirements.txt
```

## Configure Environment Variables
Git Bash
```
export GCP_PROJECT_ID=YOUR_PROJECT_ID
export PUB_SUB_TOPIC_ID=sentiment-input
```

## Run Publisher
```
python publisher.py
```

Expected Output
```
Published message ID: 1234567890
Published message ID: 1234567891
Published message ID: 1234567892
```

## Cloud Function Flow
1. Publisher reads sample_texts.json
2. Messages are published to Pub/Sub
3. Pub/Sub triggers Cloud Function
4. Cloud Function decodes the message
5. analyze_sentiment() performs inference
6. Sentiment label and score are generated
7. Results are written to Google Cloud Logging

## Running Unit Tests
Execute
```
python -m unittest tests/test_sentiment.py
```

Expected
```
.....

----------------------------------------------------------------------
Ran 5 tests

OK
```

## Test Cases

* Positive sentiment
* Negative sentiment
* Neutral sentiment
* Empty string validation
* Non-string input validation

## Example Input

```
{
    "id": "1",
    "text": "This product is absolutely amazing! Highly recommend."
}
```

## Example Output

```
{
    "text": "This product is absolutely amazing! Highly recommend.",
    "sentiment_label": "POSITIVE",
    "sentiment_score": 0.91
}
```

## Error Handling
The application handles
* Missing Pub/Sub payload
* Invalid JSON
* Missing text field
* Empty input
* Invalid input type
* Unexpected runtime exceptions

All errors are logged using Google Cloud Logging.


## Logging
Each successful inference logs

* Original Text
* Sentiment Label
* Sentiment Score

Example
```
{
    "original_text": "Excellent customer service.",
    "sentiment_label": "POSITIVE",
    "sentiment_score": 0.82
}
```

## Security Best Practices

* No hardcoded credentials
* Environment variables used for configuration
* Lightweight model for reduced cold starts
* Proper exception handling
* Managed serverless infrastructure


## Verification Steps
Verify Topic
```
gcloud pubsub topics list
```

Verify Subscription
```
gcloud pubsub subscriptions list
```

Verify Function
```
gcloud functions list
```

Run Publisher
```
python publisher.py
```

Open
Google Cloud Console

→ Logging
→ Logs Explorer

Verify sentiment analysis logs.
