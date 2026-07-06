import asyncio; from backend.app.core.lifespan import lifespan; from fastapi import FastAPI
async def test():
    async with lifespan(FastAPI()):
        print('Success')
asyncio.run(test())
