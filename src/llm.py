import json
import os

import numpy as np
import pandas as pd
from dotenv import load_dotenv
from google import genai

from src.prompt import SYSTEM_PROMPT

load_dotenv()


class LLMRouter:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise Exception("GEMINI_API_KEY not found")

        self.client = genai.Client(api_key=api_key)

        self.allowed_actions = [
            "notify",
            "digest",
            "mute"
        ]

        self.allowed_types = [
            "personal",
            "urgent",
            "event",
            "payment",
            "business_update",
            "promotion",
            "greeting",
            "forward",
            "spam",
            "scam",
            "unknown"
        ]

    # ----------------------------------------------------
    # Convert Pandas / NumPy objects into JSON-safe values
    # ----------------------------------------------------

    def to_json_safe(self, obj):

        if obj is None:
            return None

        # Pandas Series
        if isinstance(obj, pd.Series):
            return {
                str(k): self.to_json_safe(v)
                for k, v in obj.to_dict().items()
            }

        # Pandas DataFrame
        if isinstance(obj, pd.DataFrame):
            return obj.to_dict(orient="records")

        # Dictionary
        if isinstance(obj, dict):
            return {
                str(k): self.to_json_safe(v)
                for k, v in obj.items()
            }

        # List
        if isinstance(obj, list):
            return [
                self.to_json_safe(x)
                for x in obj
            ]

        # NumPy bool
        if isinstance(obj, np.bool_):
            return bool(obj)

        # NumPy integers
        if isinstance(obj, np.integer):
            return int(obj)

        # NumPy floats
        if isinstance(obj, np.floating):
            return float(obj)

        # NumPy array
        if isinstance(obj, np.ndarray):
            return obj.tolist()

        # NaN
        if pd.isna(obj):
            return None

        return obj

    # ----------------------------------------------------

    def route(
        self,
        context,
        features,
        profile,
        evidence
    ):

        prompt = self.build_prompt(
            context,
            features,
            profile,
            evidence
        )

        try:

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            text = response.text.strip()

            if text.startswith("```"):
                text = (
                    text
                    .replace("```json", "")
                    .replace("```", "")
                    .strip()
                )

            result = json.loads(text)

            return self.validate(result)

        except Exception as e:

            print("Gemini Error:", e)

            return {
                "action": "digest",
                "message_type": "unknown",
                "reason": "LLM failed",
                "confidence": 0.50
            }

    # ----------------------------------------------------

    def build_prompt(
        self,
        context,
        features,
        profile,
        evidence
    ):

        features = self.to_json_safe(features)
        profile = self.to_json_safe(profile)
        business = self.to_json_safe(context["business"])
        group = self.to_json_safe(context["group"])
        evidence = self.to_json_safe(evidence)

        message_text = str(
            context["message"].get("message_text", "")
        )

        conversation_type = str(
            context["message"]["conversation_type"]
        )

        return f"""
{SYSTEM_PROMPT}

============================

Current Message

{message_text}

============================

Conversation Type

{conversation_type}

============================

Extracted Features

{json.dumps(features, indent=2)}

============================

User Profile

{json.dumps(profile, indent=2)}

============================

Historical Evidence

{json.dumps(evidence, indent=2)}

============================

Business

{json.dumps(business, indent=2)}

============================

Group

{json.dumps(group, indent=2)}

============================

Return ONLY valid JSON in this format:

{{
  "action": "notify",
  "message_type": "payment",
  "reason": "short reason",
  "confidence": 0.95
}}
"""

    # ----------------------------------------------------

    def validate(self, result):

        action = result.get("action", "digest")

        if action not in self.allowed_actions:
            action = "digest"

        msg_type = result.get(
            "message_type",
            "unknown"
        )

        if msg_type not in self.allowed_types:
            msg_type = "unknown"

        confidence = result.get(
            "confidence",
            0.50
        )

        try:
            confidence = float(confidence)
        except Exception:
            confidence = 0.50

        confidence = max(
            0,
            min(1, confidence)
        )

        return {
            "action": action,
            "message_type": msg_type,
            "reason": result.get(
                "reason",
                "No reason"
            ),
            "confidence": confidence
        }