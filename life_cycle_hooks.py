
#           EXAMPLE1: ----------> RUNHOOKSBASE <-----------------



# import asyncio
# import os
# from agents import Agent, Runner, RunContextWrapper,Tool
# from agents.lifecycle import RunHooksBase , RunHooks
# from typing import Any
# from agents.extensions.models.litellm_model import LitellmModel
# from dotenv import load_dotenv

# load_dotenv()

# # Model info
# MODEL = "gemini/gemini-2.5-flash"
# gemini_api_key = os.getenv("GEMINI_API_KEY")

# if not gemini_api_key:
#     raise ValueError("❌ GEMINI_API_KEY not found in .env file!")


#                 # --------------x-------------x-------------------x----------------
# class MyRunHooks(RunHooksBase):
#     async def on_agent_start(self, context: RunContextWrapper, agent):
#         print(f"🟢 Agent started: {agent.name}")
    
#     async def on_agent_end(self, context: RunContextWrapper, agent, output: Any):
#         print(f"✅ Agent finished: {agent.name}")
#         print(f"📝 Final output: {output}")

#     async def on_tool_start(self, context: RunContextWrapper, agent, tool: Tool):
#         print(f"🛠️ Tool starting: {tool.name}")
    
#     async def on_tool_end(self, context: RunContextWrapper, agent, tool: Tool, result: str):
#         print(f"🔧 Tool ended: {tool.name}, Result: {result}")

#     async def on_handoff(self, context: RunContextWrapper, from_agent, to_agent):
#         print(f"🔄 Agent handoff: {from_agent.name} ➡ {to_agent.name}")

#                 # --------------x-------------x-------------------x----------------
                
                
# from agents import function_tool

# @function_tool
# def weather_tool(contex:RunContextWrapper,country:str):
#     print("the weather tool is used:")
#     return f"the weather of {country} is good"


#                 # --------------x-------------x-------------------x----------------
# weather_agent = Agent(
#     name='weather_bot',
#     instructions='you are a agent who tells the weather by calling the tools',
#     output_type=str,
#     tools=[weather_tool],
#     model=LitellmModel(model=MODEL, api_key=gemini_api_key),
# )

# about_weather = Agent(
#     name='tell about weather',
#     instructions='you have to work when user ask for weather report ,you are just a normal and local agent you have to handsoff the weather_agent output and then you have to make a normal report by your own like (the weather of {country} is good etc..)',
#     handoffs=[weather_agent],
#     output_type=str,
#     model=LitellmModel(model=MODEL, api_key=gemini_api_key),
# )

# main_agent = Agent(
#     name='main_agnet',
#     instructions='you have to decide which agent should run on the basis of user query',
#     handoffs=[weather_agent,about_weather],
#     model=LitellmModel(model=MODEL, api_key=gemini_api_key),
# )

# async def main():
#     result = await Runner.run(
#         main_agent,
#         input="can you use the tool and tell me about the weather of pakistan?",  # try a prompt that triggers tool
#         hooks=MyRunHooks()              # ⬅ Add your RunHooks here
#     )
#     print("🎉 Final Result:", result.final_output)


# asyncio.run(main())



#           EXAMPLE2: ----------> AGENTHOOKSBASE <-----------------




# from agents import Agent, Runner, RunContextWrapper, Tool
# from agents.lifecycle import AgentHooksBase
# from agents.extensions.models.litellm_model import LitellmModel
# import os
# from dotenv import load_dotenv

# load_dotenv()
# API_KEY = os.getenv("GEMINI_API_KEY")
# MODEL = "gemini/gemini-2.5-flash"

# # ✅ Custom Hooks only for a single Agent
# class MyAgentHooks(AgentHooksBase):
#     async def on_start(self, context: RunContextWrapper, agent: Agent):
#         print(f"🚀 Agent '{agent.name}' has started thinking.")

#     async def on_end(self, context: RunContextWrapper, agent: Agent, output):
#         print(f"🏁 Agent '{agent.name}' finished with: {output}")

#     async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool: Tool):
#         print(f"🛠️ '{agent.name}' is using tool: {tool.name}")

#     async def on_tool_end(self, context: RunContextWrapper, agent: Agent, tool: Tool, result: str):
#         print(f"🔧 Tool '{tool.name}' finished with result: {result}")

#     async def on_handoff(self, context: RunContextWrapper, agent: Agent, source: Agent):
#         print(f"🔄 Handoff from '{source.name}' ➡ to '{agent.name}'")

# # Dummy tool
# from agents import function_tool

# @function_tool
# def example_tool(ctx: RunContextWrapper):
#     return "📦 Tool executed!"

# # 🎯 Define the agent and attach the agent-specific hooks
# my_agent = Agent(
#     name="Special Agent",
#     instructions="Use the tool if needed. Otherwise, answer directly.",
#     model=LitellmModel(model=MODEL, api_key=API_KEY),
#     tools=[example_tool],
#     hooks=MyAgentHooks(),  # 🧩 This hook only affects this agent
# )

# # 🧪 Run it
# import asyncio

# async def main():
#     result = await Runner.run(my_agent, input="Try using the tool")
#     print("🎉 Final output:", result.final_output)

# asyncio.run(main())






#           EXAMPLE2: ----------> FINAL_EXAMPLE_OF_BOTH_WORKING_MODELS <-----------------


import asyncio
import os
from agents import Agent, Runner, RunContextWrapper, TResponseInputItem, Tool, function_tool, handoff
from agents.lifecycle import RunHooksBase, AgentHooksBase
from agents.extensions.models.litellm_model import LitellmModel
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

MODEL = "gemini/gemini-2.5-flash"
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file!")

# ------------------ Run Hooks ------------------
class BaseRunHooks(RunHooksBase):
    async def on_agent_start(self, context: RunContextWrapper, agent):
        print(f"🟢 Agent started: {agent.name}")

    async def on_agent_end(self, context: RunContextWrapper, agent, output):
        print(f"✅ Agent finished: {agent.name}")
        print(f"📝 Final output: {output}")

    async def on_tool_start(self, context: RunContextWrapper, agent, tool: Tool):
        print(f"🛠️ Tool starting: {tool.name}")

    async def on_tool_end(self, context: RunContextWrapper, agent, tool: Tool, result: str):
        print(f"🔧 Tool ended: {tool.name}, Result: {result}")

    async def on_handoff(self, context: RunContextWrapper, from_agent, to_agent):
        print(f"🔄 Agent handoff: {from_agent.name} ➡ {to_agent.name}")


class MyAgentHooks(AgentHooksBase):
    async def on_start(self, context: RunContextWrapper, agent: Agent):
        print(f"🚀 Agent '{agent.name}' has started thinking.")

    async def on_end(self, context: RunContextWrapper, agent: Agent, output):
        print(f"🏁 Agent '{agent.name}' finished with: {output}")

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool: Tool):
        print(f"🛠️ '{agent.name}' is using tool: {tool.name}")

    async def on_tool_end(self, context: RunContextWrapper, agent: Agent, tool: Tool, result: str):
        print(f"🔧 Tool '{tool.name}' finished with result: {result}")

    async def on_handoff(self, context: RunContextWrapper, agent: Agent, source: Agent):
        print(f"🔄 Handoff from '{source.name}' ➡ to '{agent.name}'")


# ------------------ User Context ------------------
class PassChecker(BaseModel):
    username: str
    password: int
    is_login: bool = False


# ------------------ Tools ------------------
@function_tool
def password_checker(ctx: RunContextWrapper[PassChecker]) -> str:
    user = ctx.context
    if user.username == "ali" and user.password == 123:
        user.is_login = True
        return "✅ Login successful"
    return "❌ Please login first"


@function_tool
def weather_agent(ctx: RunContextWrapper, city: str) -> str:
    return f"The weather of {city} is sunny and clear."


# ------------------ Normal Agent ------------------
normal_weather = Agent(
    name="normal_weather_agent",
    instructions="You are a normal weather agent. Use the weather tool to tell weather info.",
    tools=[weather_agent],
    model=LitellmModel(model=MODEL, api_key=gemini_api_key),
)

weather_calling_agent = normal_weather.as_tool(
    tool_name="normal_weather",
    tool_description="Tells simple weather info for a city."
)


# ------------------ Handoff Logic ------------------
def on_handoff_fun(ctx: RunContextWrapper[PassChecker]):
    if ctx.context.is_login:
        return None  # allow handoff
    return "❌ Please login first to use premium weather feature."

handoff_obj = handoff(
    agent=normal_weather,
    on_handoff=on_handoff_fun
)


# ------------------ Premium Agent ------------------
premium_weather = Agent(
    name="premium_weather_agent",
    instructions="You summarize weather in one line if user is logged in using password_checker.",
    tools=[password_checker],
    handoffs=[handoff_obj],
    hooks=MyAgentHooks(),
    model=LitellmModel(model=MODEL, api_key=gemini_api_key),
)

premium_weather_calling_agent = premium_weather.as_tool(
    tool_name="premium_weather",
    tool_description="Summarizes weather in one line, requires login."
)


# ------------------ Super Agent ------------------
super_main_agent = Agent(
    name="super_power_agent",
    instructions="You choose between normal or premium weather agent based on login info.",
    tools=[weather_calling_agent, premium_weather_calling_agent],
    model=LitellmModel(model=MODEL, api_key=gemini_api_key),
)


# ------------------ Runner ------------------
while True:
    async def result():
        # user_input = "just tell me the weather of karachi , also  summerize it."
        user_input = input(("enter your query here: "))
        convo_items: list[TResponseInputItem] = [{"content": user_input, "role": "user"}]
        user_context = PassChecker(username="df", password=34)
        result = await Runner.run(
            super_main_agent,
            convo_items,
            context=user_context,
            hooks=BaseRunHooks()
        )
        print("\nFinal Output:", result.final_output)


    if __name__ == "__main__":
        asyncio.run(result())

        # __________just apply hooks and run it ?????????????