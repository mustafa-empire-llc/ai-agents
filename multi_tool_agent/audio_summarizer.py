import asyncio
import whisper
from dotenv import load_dotenv

from google.adk.agents import Agent

# Load environment variables
load_dotenv()


def transcribe_file(file: str) -> str:
    """Transcribes an audio or video file and returns its content.

    Args:
        file (str): The path to the audio/video file to transcribe (received as attachment from ADK UI).

    Returns:
        str: The transcribed text from the audio/video file.
    """
    model = whisper.load_model("turbo")
    result = model.transcribe(file)
    return result["text"]


async def get_agent_async():
    root_agent = Agent(
        name="audio_summarizer_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that transcribes and summarizes audio/video files."
        ),
        instruction=(
            "When the user provides an audio or video file:\n"
            "1. Use the transcribe_file tool to transcribe the audio/video file.\n"
            "2. After receiving the transcription, analyze the content.\n"
            "3. Create a concise summary of the transcription highlighting the main points.\n"
            "4. Return the summary to the user in a clear and organized manner.\n"
            "Always provide a summary, not just the raw transcription."
        ),
        tools=[transcribe_file],
    )
    return root_agent


async def main():
    return await get_agent_async()


root_agent = asyncio.run(main())