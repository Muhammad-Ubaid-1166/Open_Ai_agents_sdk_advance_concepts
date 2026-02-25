                # ________>main agent making process<____________

import os
import asyncio
from typing import Any, List
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool, set_tracing_disabled, AgentOutputSchema
from dotenv import load_dotenv
from pydantic import BaseModel, GetJsonSchemaHandler, Field
from pydantic_core import CoreSchema

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
set_tracing_disabled(disabled=True)

# 1. Which LLM Service?
external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# 2. Which LLM Model?
llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)
@function_tool
def weather_tool(city:str) ->str:
    return f"the weather of {city} is sunny"
class out_put(BaseModel):
    city:str
    weather:str
    
weather_agent: Agent = Agent(
    name="helpful_assistant",
    instructions="You are a helpful weather assistant. ",
    output_type=out_put,
    model=llm_model  # gemini-2.5-flash as agent brain - chat completions
)

# Run the agent synchronously and print the JSON output
result = Runner.run_sync(weather_agent, "tell me about the weather of karachi?")
print("\nCALLING AGENT\n")
print(result.final_output)  # This will be a JSON string like: {"messages": [{"role": "system", "content": "system_prompt"}, {"role": "user", "content": "user_prompt"}, ...]}


                # ---------------X-----------X-----------X--------------
                
                                # TRACING
                
# import asyncio
# import os 
# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, trace
# from dotenv import load_dotenv

# load_dotenv()

# gemini_api_key = os.getenv("GEMINI_API_KEY")


# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# # 2. Which LLM Model?
# llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )
# # async def main():
# #     agent = Agent(name="Joke generator", instructions="Tell funny jokes.",model=llm_model)

# #     with trace("Joke workflow"):  # Starts the trace
# #         first_result = await Runner.run(agent, input="Tell me a joke")
# #         second_result = await Runner.run(agent, input=f"Rate this joke: {first_result.final_output}")
# #         print(f"Joke: {first_result.final_output}")
# #         print(f"Rating: {second_result.final_output}")



# # asyncio.run(main())

#     # ----------------X-------------X-------------------X-------------------
    
#                         # STREAMING
# # import streamlit as st                        
# # import asyncio
# # from openai.types.responses import ResponseTextDeltaEvent
# # from agents import Agent, Runner

# # async def main():
# #     agent = Agent(
# #         name="Joker",
# #         instructions="You are a helpful assistant.",
# #         model=llm_model
# #     )
# #     result = Runner.run_streamed(agent, input="Please tell me 5 jokes.")
# #     async for event in result.stream_events():
# #         if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
# #             print(event.data.delta, end="", flush=True)


# # if __name__ == "__main__":
# #     asyncio.run(main()) 

    
# import asyncio
# import random
# from agents import Agent, ItemHelpers, Runner, function_tool

# @function_tool
# def how_many_jokes() -> int:
#     return random.randint(1, 10)


# async def main():
#     agent = Agent(
#         name="Joker",
#         instructions="First call the `how_many_jokes` tool, then tell that many jokes.",
#         model=llm_model,
#         tools=[how_many_jokes],
#     )

#     result = Runner.run_streamed(
#         agent,
#         input="Hello",
#     )
#     print("=== Run starting ===")

#     async for event in result.stream_events():
#         # We'll ignore the raw responses event deltas
#         if event.type == "raw_response_event":
#             continue
#         # When the agent updates, print that
#         elif event.type == "agent_updated_stream_event":
#             print(f"Agent updated: {event.new_agent.name}")
#             continue
#         # When items are generated, print them
#         elif event.type == "run_item_stream_event":
#             if event.item.type == "tool_call_item":
#                 print("-- Tool was called")
#             elif event.item.type == "tool_call_output_item":
#                 print(f"-- Tool output: {event.item.output}")
#             elif event.item.type == "message_output_item":
#                 print(f"-- Message output:\n {ItemHelpers.text_message_output(event.item)}")
#             else:
#                 pass  # Ignore other event types

#     print("=== Run complete ===")


# if __name__ == "__main__":
#     asyncio.run(main())