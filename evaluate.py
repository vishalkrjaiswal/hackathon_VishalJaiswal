import pandas as pd


class Evaluator:

    def __init__(self, sample_path, prediction_path):

        self.sample = pd.read_csv(sample_path)

        self.prediction = pd.read_csv(prediction_path)

        self.merged = self.sample.merge(
            self.prediction,
            on="message_id",
            suffixes=("_true", "_pred")
        )

    # ------------------------------------

    def action_accuracy(self):

        return (
            self.merged["action_true"]
            ==
            self.merged["action_pred"]
        ).mean()

    # ------------------------------------

    def type_accuracy(self):

        return (
            self.merged["message_type_true"]
            ==
            self.merged["message_type_pred"]
        ).mean()

    # ------------------------------------

    def confidence_average(self):

        return self.prediction["confidence"].mean()

    # ------------------------------------

    def action_distribution(self):

        return self.prediction["action"].value_counts()

    # ------------------------------------

    def print_report(self):

        print("=" * 60)
        print("AI Notification Router Evaluation")
        print("=" * 60)

        print()

        print(
            "Action Accuracy:",
            f"{self.action_accuracy()*100:.2f}%"
        )

        print(
            "Message Type Accuracy:",
            f"{self.type_accuracy()*100:.2f}%"
        )

        print(
            "Average Confidence:",
            f"{self.confidence_average():.2f}"
        )

        print()

        print("Prediction Distribution")

        print(
            self.action_distribution()
        )

        print()

        print("=" * 60)