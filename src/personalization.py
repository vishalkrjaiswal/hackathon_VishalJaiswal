class PersonalizationEngine:

    def build_profile(self, context):

        history = context["history"]
        events = context["events"]
        business_history = context["business_history"]
        group_member = context["group_member"]

        profile = {}

        # Promotion preference
        profile["likes_promotions"] = False

        if business_history is not None:
            profile["likes_promotions"] = bool(
                business_history["allows_promotions"]
            )

        # Group mute
        profile["group_muted"] = bool(
            group_member is not None
            and bool(group_member["group_muted_by_user"])
        )

        # History size
        profile["history_size"] = int(len(history))

        # User behavior statistics
        if events is not None and not events.empty:

            profile["opened_rate"] = float(
                events["message_opened"].mean()
            )

            profile["reply_rate"] = float(
                events["message_replied"].mean()
            )

            profile["dismiss_rate"] = float(
                events["notification_dismissed"].mean()
            )

        else:

            profile["opened_rate"] = 0.0
            profile["reply_rate"] = 0.0
            profile["dismiss_rate"] = 0.0

        return profile