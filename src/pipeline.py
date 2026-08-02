import pandas as pd

from src.context import ContextBuilder
from src.features import FeatureExtractor
from src.personalization import PersonalizationEngine
from src.retrieval import RetrievalEngine
from src.rules import RuleEngine
from src.media import MediaProcessor
from src.llm import LLMRouter


class NotificationPipeline:

    def __init__(self, loader):

        self.loader = loader

        self.context_builder = ContextBuilder(loader)

        self.features = FeatureExtractor()

        self.personalization = PersonalizationEngine()

        self.retrieval = RetrievalEngine()

        self.rules = RuleEngine()

        self.media = MediaProcessor()

        self.llm = LLMRouter()

    def process_all(self):

        outputs = []

        for _, row in self.loader.messages.iterrows():

            context = self.context_builder.build_context(
                row["message_id"]
            )

            media_text = self.media.process(
                context
            )

            if media_text:

                context["message"]["message_text"] = (
                    str(context["message"]["message_text"])
                    + "\n"
                    + media_text
                )

            features = self.features.extract(
                context
            )

            profile = self.personalization.build_profile(
                context
            )

            evidence = self.retrieval.retrieve(
                context
            )

            rule = self.rules.route(
                context,
                features,
                profile
            )

            if rule["confidence"] >= 0.90:

                result = rule

            else:

                result = self.llm.route(
                    context,
                    features,
                    profile,
                    evidence
                )

            outputs.append({

                "message_id":
                row["message_id"],

                "action":
                result["action"],

                "message_type":
                result["message_type"],

                "reason":
                result["reason"],

                "confidence":
                result["confidence"],

                "evidence_message_ids":
                ";".join(evidence)
                if evidence else "none"

            })

            print("="*60)
            print(row["message_id"])
            print(result)
            print("="*60)

        df = pd.DataFrame(outputs)

        df.to_csv(
            "output.csv",
            index=False
        )

        print("\noutput.csv generated")

        return df