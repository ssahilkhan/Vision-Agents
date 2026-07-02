import asyncio
from uuid import uuid4
from dotenv import load_dotenv

# Correct imports according to latest repo
from vision_agents.core import User, Agent
from vision_agents.plugins import cartesia, deepgram, getstream, gemini, vogent


load_dotenv()  # Loads credentials from .env file

async def start_agent():
    llm = gemini.LLM("gemini-2.0-flash")  # or use openai.LLM("gpt-4o-mini") if preferred

    agent = Agent(
        edge=getstream.Edge(),
        agent_user=User(name="My happy AI friend", id="agent"),
        instructions="You're a voice AI assistant. Keep responses short and conversational. Don't use special characters or formatting. Be friendly and helpful.",
        processors=[],  # You can add processors if needed
        llm=llm,
        tts=cartesia.TTS(),
        stt=deepgram.STT(),
        turn_detection=vogent.TurnDetection(),
        # For realtime: llm=openai.Realtime(), (then you can remove tts, stt, turn_detection)
    )

    # Create a call
    call = agent.edge.client.video.call("default", str(uuid4()))

    # Agent joins the call/room
    with await agent.join(call):
        await agent.edge.open_demo(call)  # Opens the demo UI in your browser
        await agent.simple_response("tell me something interesting in a short sentence")
        await agent.finish()  # Ends the agent when done

if __name__ == "__main__":
    asyncio.run(start_agent())
