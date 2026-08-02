import os
import easyocr
from faster_whisper import WhisperModel


class MediaProcessor:

    def __init__(self):

        print("Loading OCR Model...")
        self.reader = easyocr.Reader(
            ["en"],
            gpu=False
        )

        print("Loading Whisper Model...")
        self.whisper = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    # ==========================================================
    # Main Entry
    # ==========================================================

    def process(self, context):

        message = context["message"]

        media_type = message.get("media_type")

        if media_type != media_type:  # NaN
            return ""

        media_type = str(media_type).lower()

        if media_type == "image":
            return self.process_image(context)

        elif media_type == "voice":
            return self.process_voice(context)

        return ""

    # ==========================================================
    # IMAGE OCR
    # ==========================================================

    def process_image(self, context):

        image = context["image"]

        if image is None:
            return ""

        if "file_path" not in image.index:
            print("images.csv missing file_path column")
            return ""

        image_path = os.path.join(
            "dataset",
            image["file_path"]
        )

        if not os.path.exists(image_path):

            print(f"Image not found: {image_path}")
            return ""

        try:

            result = self.reader.readtext(
                image_path,
                detail=0
            )

            text = " ".join(result).strip()

            print("=" * 60)
            print("OCR")
            print(image_path)
            print(text)
            print("=" * 60)

            return text

        except Exception as e:

            print("OCR Error:", e)
            return ""

    # ==========================================================
    # VOICE TRANSCRIPTION
    # ==========================================================

    def process_voice(self, context):

        voice = context["voice"]

        if voice is None:
            return ""

        if "file_path" not in voice.index:
            print("voice_notes.csv missing file_path column")
            return ""

        voice_path = os.path.join(
            "dataset",
            voice["file_path"]
        )

        if not os.path.exists(voice_path):

            print(f"Voice file not found: {voice_path}")
            return ""

        try:

            segments, info = self.whisper.transcribe(
                voice_path,
                beam_size=5
            )

            transcript = []

            for segment in segments:
                transcript.append(segment.text)

            text = " ".join(transcript).strip()

            print("=" * 60)
            print("VOICE")
            print(voice_path)
            print(text)
            print("=" * 60)

            return text

        except Exception as e:

            print("Whisper Error:", e)
            return ""