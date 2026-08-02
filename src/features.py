import re


class FeatureExtractor:

    def extract(self, context):

        message = context["message"]
        business = context["business"]
        group_member = context["group_member"]
        user = context["user"]

        text = str(
            message.get("message_text", "")
        ).lower()

        features = {}

        # ---------------- Conversation ----------------

        features["conversation_type"] = str(
            message["conversation_type"]
        )

        # ---------------- Forward ----------------

        features["forwarded_many_times"] = bool(
            int(message["forwarded_count"]) >= 5
        )

        # ---------------- Business ----------------

        features["verified_business"] = bool(
            business is not None
            and int(business["verified"]) == 1
        )

        features["business_reports"] = int(
            business["user_reports_30d"]
        ) if business is not None else 0

        # ---------------- Group ----------------

        features["group_muted"] = bool(
            group_member is not None
            and bool(group_member["group_muted_by_user"])
        )

        # ---------------- User ----------------

        features["dismissals"] = int(
            user["notifications_dismissed_30d"]
        ) if user is not None else 0

        features["user_reports"] = int(
            user["messages_reported_30d"]
        ) if user is not None else 0

        # ---------------- Regex ----------------

        features["contains_url"] = bool(
            re.search(r"https?://|www\.", text)
        )

        features["contains_email"] = bool(
            re.search(r"\S+@\S+", text)
        )

        features["contains_phone"] = bool(
            re.search(r"\d{10}", text)
        )

        # ---------------- Keywords ----------------

        keywords = {
            "payment": [
                "payment", "bill", "due", "upi",
                "invoice", "bank", "credited",
                "debited", "transaction"
            ],

            "promotion": [
                "offer", "sale", "discount",
                "coupon", "cashback"
            ],

            "urgent": [
                "urgent", "immediately",
                "asap", "important"
            ],

            "delivery": [
                "delivery", "shipment",
                "arrived", "courier"
            ],

            "event": [
                "meeting", "event",
                "seminar", "exam",
                "deadline", "interview"
            ],

            "otp": [
                "otp", "verification code"
            ],

            "refund": [
                "refund", "returned"
            ],

            "scam": [
                "lottery",
                "winner",
                "free money",
                "click here",
                "verify account",
                "password",
                "gift card"
            ]
        }

        for key, words in keywords.items():

            features[f"{key}_related"] = bool(
                any(word in text for word in words)
            )

        return features