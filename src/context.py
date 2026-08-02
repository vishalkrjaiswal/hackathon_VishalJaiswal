import pandas as pd


class ContextBuilder:

    def __init__(self, loader):
        self.loader = loader

    def build_context(self, message_id):

        # =====================================================
        # Current Message
        # =====================================================

        message_rows = self.loader.messages[
            self.loader.messages["message_id"] == message_id
        ]

        if message_rows.empty:
            raise ValueError(f"Message {message_id} not found")

        message = message_rows.iloc[0]

        # =====================================================
        # Initialize
        # =====================================================

        user = None
        group = None
        group_member = None
        business = None
        business_history = None

        history = pd.DataFrame()
        events = pd.DataFrame()

        image = None
        voice = None

        # =====================================================
        # USER
        # =====================================================

        user_rows = self.loader.users[
            self.loader.users["user_id"] == message["user_id"]
        ]

        if not user_rows.empty:
            user = user_rows.iloc[0]

        # =====================================================
        # GROUP
        # =====================================================

        if pd.notna(message["group_id"]):

            group_rows = self.loader.groups[
                self.loader.groups["group_id"] == message["group_id"]
            ]

            if not group_rows.empty:
                group = group_rows.iloc[0]

            member_rows = self.loader.group_members[
                (self.loader.group_members["group_id"] == message["group_id"])
                &
                (self.loader.group_members["user_id"] == message["user_id"])
            ]

            if not member_rows.empty:
                group_member = member_rows.iloc[0]

        # =====================================================
        # BUSINESS
        # =====================================================

        if pd.notna(message["business_id"]):

            business_rows = self.loader.business_accounts[
                self.loader.business_accounts["business_id"] ==
                message["business_id"]
            ]

            if not business_rows.empty:
                business = business_rows.iloc[0]

            history_rows = self.loader.user_business_history[
                (
                    self.loader.user_business_history["user_id"]
                    == message["user_id"]
                )
                &
                (
                    self.loader.user_business_history["business_id"]
                    == message["business_id"]
                )
            ]

            if not history_rows.empty:
                business_history = history_rows.iloc[0]

        # =====================================================
        # MESSAGE HISTORY
        # =====================================================

        history = self.loader.message_history[
            self.loader.message_history["user_id"] ==
            message["user_id"]
        ].copy()

        if not history.empty:

            history = history[
                history["message_id"] != message["message_id"]
            ]

        # =====================================================
        # EVENTS
        # =====================================================

        if not history.empty:

            ids = history["message_id"].tolist()

            events = self.loader.message_events[
                self.loader.message_events["message_id"].isin(ids)
            ].copy()

        # =====================================================
        # IMAGE
        # =====================================================

        if (
            pd.notna(message["media_type"])
            and str(message["media_type"]).lower() == "image"
        ):

            img_rows = self.loader.images[
                self.loader.images["image_id"] ==
                message["media_id"]
            ]

            if not img_rows.empty:
                image = img_rows.iloc[0]

        # =====================================================
        # VOICE
        # =====================================================

        if (
            pd.notna(message["media_type"])
            and str(message["media_type"]).lower() == "voice"
        ):

            voice_rows = self.loader.voice_notes[
                self.loader.voice_notes["voice_note_id"] ==
                message["media_id"]
            ]

            if not voice_rows.empty:
                voice = voice_rows.iloc[0]

        # =====================================================
        # RETURN
        # =====================================================

        return {
            "message": message,
            "user": user,
            "group": group,
            "group_member": group_member,
            "business": business,
            "business_history": business_history,
            "history": history,
            "events": events,
            "image": image,
            "voice": voice,
        }