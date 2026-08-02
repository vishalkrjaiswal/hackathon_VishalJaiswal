from pathlib import Path
import pandas as pd


class DataLoader:
    def __init__(self, dataset_path):
        self.dataset_path = Path(dataset_path)

    def load(self):
        self.messages = pd.read_csv(self.dataset_path / "messages.csv")
        self.users = pd.read_csv(self.dataset_path / "users.csv")
        self.groups = pd.read_csv(self.dataset_path / "groups.csv")
        self.group_members = pd.read_csv(self.dataset_path / "group_members.csv")
        self.business_accounts = pd.read_csv(self.dataset_path / "business_accounts.csv")
        self.user_business_history = pd.read_csv(self.dataset_path / "user_business_history.csv")
        self.message_history = pd.read_csv(self.dataset_path / "message_history.csv")
        self.message_events = pd.read_csv(self.dataset_path / "message_events.csv")
        self.images = pd.read_csv(self.dataset_path / "images.csv")
        self.voice_notes = pd.read_csv(self.dataset_path / "voice_notes.csv")
        self.daily_summary = pd.read_csv(self.dataset_path / "daily_notification_summary.csv")

        print("✅ All datasets loaded successfully!")

    def summary(self):
        print("\n===== Dataset Summary =====")
        print(f"Messages: {len(self.messages)}")
        print(f"Users: {len(self.users)}")
        print(f"Groups: {len(self.groups)}")
        print(f"Businesses: {len(self.business_accounts)}")
        print(f"History: {len(self.message_history)}")


        self.voice_notes = pd.read_csv("dataset/voice_notes.csv")

        print("Voice Notes Columns:")
        print(self.voice_notes.columns.tolist())
        print(self.voice_notes.head())