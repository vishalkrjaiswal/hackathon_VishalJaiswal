from src.loader import DataLoader
from src.context import ContextBuilder
from src.retrieval import RetrievalEngine

loader = DataLoader("dataset")
loader.load()

context_builder = ContextBuilder(loader)
retriever = RetrievalEngine()

context = context_builder.build_context("msg_023")

print("=" * 60)
print("Current Message")
print("=" * 60)
print(context["message"]["message_text"])

print("\nHistory Messages:", len(context["history"]))

evidence = retriever.retrieve(context)

print("\nEvidence IDs:")
print(evidence)