from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

RULES = [
    ("refunds", ["refund", "money back"])
]

class Ticket(BaseModel):
    message: str = Field(min_length=1, max_length=2000)

def find_route(message):
    text = message.lower()
    for route, words in RULES:
        for word in words:
            if word in text:
                return route, f"found '{word}'"
    return "other", "no rule matched"

@app.post("/route")
def route_ticket(ticket: Ticket):
    route, reason = find_route(ticket.message)
    return {"route": route, "reason": reason}