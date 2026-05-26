from fastapi import FastAPI
from agent import Agent14
app = FastAPI(title="Smart-Job-Matcher")
agent = Agent14()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
