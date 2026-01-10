
import os
import asyncio
from dotenv import load_dotenv
from livekit import api, rtc

API_KEY = os.getenv("LIVEKIT_API_KEY")
API_SECRET = os.getenv("LIVEKIT_API_SECRET")
URL = os.getenv("LIVEKIT_URL")

assert API_KEY, "LIVEKIT_API_KEY missing"
assert API_SECRET, "LIVEKIT_API_SECRET missing"
assert URL, "LIVEKIT_URL missing"


load_dotenv()

async def main():
    token = api.AccessToken(
        os.environ["LIVEKIT_API_KEY"],
        os.environ["LIVEKIT_API_SECRET"],
        identity="test-agent",
    )
    token.add_grant(
        api.VideoGrants(
            room_join=True,
            room="test-room",
            can_publish=True,
            can_subscribe=True,
        )
    )

    room = rtc.Room()
    await room.connect(os.environ["LIVEKIT_URL"], token.to_jwt())

    print("✅ Agent connected to LiveKit")
    print("🟢 Waiting in room: test-room")

    while True:
        await asyncio.sleep(1)

asyncio.run(main())

