import websockets


class WS:
    def __init__(self):
        self.conn = None

    async def connect(self, url):
        self.conn = await websockets.connect(url)
        print("STATE:", self.conn.state)

    async def send(self, msg):
        await self.conn.send(msg)

    async def recv(self):
        return await self.conn.recv()

    async def close(self):
        await self.conn.close()