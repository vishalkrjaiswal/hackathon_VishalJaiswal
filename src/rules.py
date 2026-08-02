class RuleEngine:

    def route(self, context, features, profile):

        # Verified Bank Payment
        if (
            features["verified_business"]
            and features["payment_related"]
        ):

            return {
                "action":"notify",
                "message_type":"payment",
                "reason":"Verified payment reminder",
                "confidence":0.98
            }

        # OTP
        if features["otp_related"]:

            return {
                "action":"notify",
                "message_type":"urgent",
                "reason":"OTP message",
                "confidence":0.97
            }

        # Meeting / Interview
        if features["event_related"]:

            return {
                "action":"notify",
                "message_type":"event",
                "reason":"Important event",
                "confidence":0.94
            }

        # Delivery
        if features["delivery_related"]:

            return {
                "action":"notify",
                "message_type":"business_update",
                "reason":"Delivery update",
                "confidence":0.93
            }

        # Promotion
        if features["promotion_related"]:

            if profile["likes_promotions"]:

                return {
                    "action":"digest",
                    "message_type":"promotion",
                    "reason":"Relevant promotion",
                    "confidence":0.90
                }

            return {
                "action":"mute",
                "message_type":"promotion",
                "reason":"Promotions disabled",
                "confidence":0.95
            }

        # Scam
        if features["scam_related"]:

            return {
                "action":"mute",
                "message_type":"scam",
                "reason":"Possible scam",
                "confidence":0.99
            }

        # Forward
        if features["forwarded_many_times"]:

            return {
                "action":"digest",
                "message_type":"forward",
                "reason":"Highly forwarded",
                "confidence":0.88
            }

        return {
            "action":"digest",
            "message_type":"personal",
            "reason":"General message",
            "confidence":0.60
        }