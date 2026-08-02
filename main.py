from src.loader import DataLoader
from src.pipeline import NotificationPipeline

loader = DataLoader("dataset")
loader.load()

pipeline = NotificationPipeline(loader)

output = pipeline.process_all()

output.to_csv(
    "output.csv",
    index=False
)

print("\n")
print(output.head())

print("\nDone!")
print("output.csv generated successfully.")

print(loader.voice_notes.columns.tolist())

