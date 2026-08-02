# Smart Notification Router AI

An AI-powered personalized notification routing system that intelligently decides whether a message should be **Notify**, **Digest**, or **Mute** based on user behavior, business trust, historical interactions, media content, and AI reasoning.

Built for a WhatsApp-style notification routing hackathon.

---

## Problem Statement

Modern messaging platforms generate too many notifications, causing notification fatigue.

This project solves the problem by answering:

> "Should this message notify the user immediately, appear in a digest, or be muted?"

The decision is personalized for every user using:

* User behavior
* Business trust
* Group activity
* Historical interactions
* Media understanding
* AI reasoning

---

## Features

### Core Features

* Personalized notification routing
* User-specific behavior modeling
* Historical message retrieval (RAG)
* Rule-based decision engine
* AI-powered reasoning
* Explainable outputs

---

### Multimodal AI

#### Image Processing

* OCR using EasyOCR
* Extracts text from images

#### Voice Processing

* Speech-to-text using Faster Whisper
* Converts voice notes into text

---

### Personalization

* Quiet hours support
* Notification fatigue detection
* Promotion preferences
* Trusted business identification
* Group engagement analysis

---

### Business Intelligence

* Verified business detection
* Domain verification
* Scam detection
* Report history analysis

---

## AI Architecture

```text
Message
    │
    ▼
Context Builder
    │
    ▼
Feature Engineering
    │
    ▼
Retrieval Engine (RAG)
    │
    ▼
Personalization Engine
    │
    ▼
Rule Engine
    │
    ▼
LLM Reasoning (Gemini/OpenAI)
    │
    ▼
Confidence Fusion
    │
    ▼
Notify / Digest / Mute
```

---

## Project Structure

```text
hackthon/
│
├── dataset/
│
├── src/
│
│   ├── core/
│   │      loader.py
│   │      context.py
│   │
│   ├── features/
│   │      features.py
│   │
│   ├── retrieval/
│   │      retrieval.py
│   │
│   ├── personalization/
│   │      personalization.py
│   │
│   ├── routing/
│   │      rules.py
│   │      confidence.py
│   │
│   ├── media/
│   │      media.py
│   │
│   ├── ai/
│   │      prompt.py
│   │      llm.py
│   │
│   ├── utils/
│   │      helpers.py
│   │      logger.py
│   │
│   └── pipeline.py
│
├── main.py
├── evaluate.py
├── requirements.txt
├── README.md
└── output.csv
```

---

## Datasets Used

### Messages

Contains incoming messages.

### Users

User preferences and engagement.

### Groups

Group metadata.

### Group Members

User participation in groups.

### Businesses

Verified business accounts.

### Business History

User-business interactions.

### Message Events

Open, dismiss, reply behavior.

### Images

Image metadata.

### Voice Notes

Voice note metadata.

---

## Feature Engineering

The system generates 35+ features:

### Message Features

* message_length
* contains_url
* contains_phone
* contains_email
* contains_currency

### Business Features

* verified_business
* business_reports
* domain_match

### User Features

* opened_rate
* reply_rate
* dismiss_rate

### Group Features

* group_muted
* group_activity

### Risk Features

* scam_score
* forwarded_many_times

---

## Retrieval-Augmented Generation (RAG)

The system retrieves similar historical messages using:

* TF-IDF similarity
* Same business
* Same sender
* Same group
* User interaction history

This helps the system make context-aware decisions.

---

## Decision Categories

| Action | Meaning           |
| ------ | ----------------- |
| Notify | Important message |
| Digest | Show later        |
| Mute   | Ignore            |

---

## Example Output

```json
{
  "message_id": "msg_023",
  "action": "notify",
  "confidence": 0.96,
  "reason": "Verified payment reminder from trusted business"
}
```

---

## Technology Stack

### Backend

* Python

### Data Processing

* Pandas
* NumPy

### Machine Learning

* Scikit-learn

### OCR

* EasyOCR

### Speech-to-Text

* Faster Whisper

### AI Models

* Gemini API
* OpenAI API

### Retrieval

* TF-IDF
* Sentence Transformers (Optional)

---

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Project

```bash
python main.py
```

---

## Test Retrieval

```bash
python test_retrieval.py
```

---

## Evaluate System

```bash
python evaluate.py
```

---

## Future Improvements

* Semantic Retrieval
* Fine-tuned Models
* Real-time Processing
* Better Scam Detection
* Reinforcement Learning

---

## Innovation

Unlike traditional notification systems, this project combines:

* Retrieval-Augmented Generation
* Personalization
* Multimodal AI
* Rule-based Intelligence
* LLM Reasoning
* Confidence Fusion

to create a human-like notification assistant.

---


Members:

* Vishal Kumar Jaiswal

