import asyncio
import websockets
import json

async def test():
    async with websockets.connect("ws://localhost:8000") as ws:
        await ws.send(json.dumps({"method": "get_weather", "params": {"city": "New York"}}))
        reply = await ws.recv()
        print(reply)

asyncio.run(test())
