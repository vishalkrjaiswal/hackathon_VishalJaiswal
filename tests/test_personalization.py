from src.loader import DataLoader
from src.context import ContextBuilder
from src.personalization import PersonalizationEngine

loader = DataLoader("dataset")
loader.load()

builder = ContextBuilder(loader)

engine = PersonalizationEngine()

context = builder.build_context("msg_023")

profile = engine.extract(context)

print(profile)