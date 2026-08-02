from src.loader import DataLoader
from src.context import ContextBuilder
from src.media import MediaProcessor

loader = DataLoader("dataset")
loader.load()

builder = ContextBuilder(loader)
processor = MediaProcessor()

for _, row in loader.messages.iterrows():

    if row["media_type"] == row["media_type"]:

        context = builder.build_context(row["message_id"])

        print("="*50)

        print(row["message_id"])

        print(row["media_type"])

        print(processor.process(context))