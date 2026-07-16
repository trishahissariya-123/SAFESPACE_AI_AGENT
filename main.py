from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from  ai_agent import graph, SYSTEM_PROMPT, parse_response

from langchain_core.messages import AIMessage

app=FastAPI()

class Query(BaseModel):
    message: str

@app.post("/ask")
async def ask(query: Query):
    inputs={"messages": [("system", SYSTEM_PROMPT), ("user", query.message)]}
  
    result = graph.invoke(inputs)

    tool_called = "None"
    response = ""
    for message in result["messages"]:

        if isinstance(message, AIMessage):

            # Did this AI message request any tool?
            if message.tool_calls:
                tool_called = ", ".join(
                    tool["name"] for tool in message.tool_calls
                )

            if message.content:
                response = message.content
    

    return {
        "response": response,
        "tool_called": tool_called
    }
    

if __name__=="__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)



