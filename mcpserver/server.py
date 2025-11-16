# mcpserver/server.py
import asyncio
import json
import websockets
from .tools import get_weather

async def handle_message(websocket):
    async for message in websocket:
        try:
            request = json.loads(message)
            method = request.get("method")
            params = request.get("params", {})

            if method == "get_weather":
                result = get_weather(params.get("city", ""))
                response = {"result": result}
            else:
                response = {"error": f"Unknown method: {method}"}

            await websocket.send(json.dumps(response))
        except Exception as e:
            await websocket.send(json.dumps({"error": str(e)}))

async def start_server(host="localhost", port=8000):
    async with websockets.serve(handle_message, host, port):
        print(f"MCP server running at ws://{host}:{port}", flush=True)
        await asyncio.Future()  # run forever
