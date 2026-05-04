import websockets
import asyncio

from auxiliary.helpers.assertions.basic_assertions import BasicAssertions
from auxiliary.helpers.constants.connection_info import Timeout


class WS:
    def __init__(self):
        self.conn = None

    async def connect(self, url):
        self.conn = await websockets.connect(url)
        print("STATE:", self.conn.state)

    async def send(self, msg):
        print(f'Send msg: {msg}')
        await self.conn.send(msg)

    async def recv(self):
        return await self.conn.recv()

    async def close(self):
        print('Close is closed')
        await self.conn.close()

    async def wait_for_data(self, n=1, timeout=Timeout.SHORT):
        messages = []
        for i in range(n):
            try:
                msg = await asyncio.wait_for(self.recv(), timeout=timeout)
                print(f'Got message: {msg}')
                messages.append(msg)
            except asyncio.TimeoutError:
                if i == 0:
                    BasicAssertions.fail_method(f"Don't get any message for {timeout} seconds")
                break
        return messages

    async def wait_for_silence(self, timeout=Timeout.SHORT):
        messages = []
        while True:
            try:
                msg = await asyncio.wait_for(self.recv(), timeout=timeout)
                messages.append(msg)
            except asyncio.TimeoutError:
                return messages
