import asyncio
import os

from backboard import BackboardClient
from dotenv import load_dotenv


async def main() -> None:
    load_dotenv()

    api_key = os.getenv("BACKBOARD_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Missing BACKBOARD_API_KEY. Set it in your environment or in a .env file."
        )

    client = BackboardClient(api_key=api_key)

    # Step 1: Create an Assistant
    assistant = await client.create_assistant(
        name="My First Assistant",
        system_prompt="You are a helpful assistant that responds concisely.",
    )
    print(f"Created assistant: {assistant.assistant_id}")

    # Step 2: Create a Thread
    thread = await client.create_thread(assistant.assistant_id)
    print(f"Created thread: {thread.thread_id}")

    # Step 3: Send a Message (Non-Streaming)
    response = await client.add_message(
        thread_id=thread.thread_id,
        content="say Hello World",
        stream=False,
    )
    print(f"Assistant: {response.content}")


if __name__ == "__main__":
    asyncio.run(main())
