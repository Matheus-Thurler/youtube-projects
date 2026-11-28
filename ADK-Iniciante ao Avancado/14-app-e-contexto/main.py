import asyncio

from app_agent.agent import app
from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner

load_dotenv("app_agent/.env")  # config do modelo local


async def main():
    runner = InMemoryRunner(app=app)
    await runner.run_debug("Hello there!")


if __name__ == "__main__":
    asyncio.run(main())
