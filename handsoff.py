import asyncio
import os
from agents import Agent, Runner, TResponseInputItem, handoff, RunContextWrapper
from agents.extensions.models.litellm_model import LitellmModel
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# Model info
MODEL = "gemini/gemini-2.5-flash"
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file!")
class user_context(BaseModel):
    user_input : list[str]
    agent_reason:list[str]
    iteration : int
    

class EscalationData(BaseModel):
    reason: str

async def on_handoff(ctx: RunContextWrapper[user_context], input_data: EscalationData):
    if ctx.context is None:
        print("not found")
        return
    user = ctx.context
    user.agent_reason.append(input_data.reason)
    user.iteration +=1
    
    print(f"Escalation reason stored: {input_data.reason}")
    print(f"this is user input ==>>?>>>>>>{user.user_input}")
    print(f"this is iteration ===>>> {user.iteration}")

Escalation_agent = Agent(
    name="Escalation Agent",
    model=LitellmModel(model=MODEL, api_key=gemini_api_key),
)

handoff_obj = handoff(
    agent=Escalation_agent,
    on_handoff=on_handoff,
    input_type=EscalationData,
)

main_agent = Agent[user_context](
    name="Main Agent",
    instructions=(
        "If the query is simple, answer directly. "
        "If the user needs escalation, write `HANDOFF TO: Escalation Agent` "
        "and explain the reason clearly."
    ),
    model=LitellmModel(model=MODEL, api_key=gemini_api_key),
    handoffs=[handoff_obj],
)


async def main():
    user_input = 'i need help from human , it is serious'
    convo_items: list[TResponseInputItem] = []
    convo_items.append({"content": user_input, "role": "user"})
    
    context = user_context(user_input=[user_input], agent_reason=[],iteration=0)
    print(f"this is user_contex_output ===>>> {context.user_input}")
    print(f"this is iteration ===>>> {context.iteration}")
    
    result = await Runner.run(main_agent, convo_items, context=context)

    print("Final Output:", result.final_output)
    print("Updated Context:", context)

    convo_items = result.to_input_list()
asyncio.run(main())








# ___________________________-----x__________________________x___________--


# import os
# import asyncio
# from agents import Agent, Runner, RunContextWrapper, function_tool , TResponseInputItem
# from agents.extensions.models.litellm_model import LitellmModel
# from dataclasses import dataclass
# from dotenv import load_dotenv

# # ✅ Define context data structure
# load_dotenv()

# # Model info
# MODEL = "gemini/gemini-1.5-flash"
# gemini_api_key = os.getenv("GEMINI_API_KEY")

# if not gemini_api_key:
#     raise ValueError("❌ GEMINI_API_KEY not found in .env file!")
# @dataclass
# class UserInfo:
#     name: str
#     favorite_color: list[str]

# # ✅ Define a tool that uses context

# @function_tool
# async def get_name(wrapper: RunContextWrapper[UserInfo]) -> str:
#     return wrapper.context.name

# @function_tool
# async def change_name(wrapper: RunContextWrapper[UserInfo] , name: str) -> str:
#     change_name_of_user = wrapper.context.name = name
#     return change_name_of_user

# @function_tool
# async def greet_user(wrapper: RunContextWrapper[UserInfo]) -> str:
#     user = wrapper.context
#     return f"Hello {user.name}! Your favorite color is {user.favorite_color}."

# @function_tool
# async def get_favourite_colors(wrapper: RunContextWrapper[UserInfo]) -> list[str]:
#     print("Getting favourite_colors")
#     return wrapper.context.favorite_color

# @function_tool
# async def change_color(wrapper: RunContextWrapper[UserInfo], colors: list[str]) -> None:
#     print("Adding colors to favourite_color")
#     wrapper.context.favorite_color.extend(colors)





# # async def main():
#     # user_info = UserInfo(name="Ali", favorite_color=["blue"])  # context

# agent = Agent[UserInfo](
#     name="greeting_bot ,Color_telling bot, color_modifying bot",
#     instructions=" if user ask for his name then give his name and if user ask to modify his name so do it as wellif the user ask you to greet me then call the (gree_user) fuction  and if user ask you to modify the fovourite colors then first get the colors by call (get_favourite_color) function and then modify it via call (change_color) fuction",
#     model=LitellmModel(model=MODEL,api_key=gemini_api_key),
#     tools=[greet_user,get_name,change_name,get_favourite_colors,change_color],
# )
# user_info = UserInfo(name="Ali", favorite_color=["blue"])
# print("You are now chatting with the shopping assistant. Type 'exit' to end the conversation.")
# convo_items: list[TResponseInputItem] = []

# while True:
#     print(f"your name is {user_info.name}")
#     user_input = input("You: ")

#     if user_input == "exit":
#         print("Goodbye!")
#         break
    
#     convo_items.append({"content": user_input, "role": "user"})
#     result = await Runner.run(agent,convo_items, context=user_info)
    

#     print(f"Shopping Assistant: {result.final_output}")
    
#     convo_items = result.to_input_list()
     











