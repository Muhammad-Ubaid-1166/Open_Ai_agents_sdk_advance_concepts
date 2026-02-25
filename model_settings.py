# import os 
# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled , RunContextWrapper
# from pydantic import BaseModel
# from dotenv import load_dotenv

# load_dotenv()

# gemini_api_key = os.getenv("GEMINI_API_KEY")


# set_tracing_disabled(disabled=True)

# # 1. Which LLM Service?
# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# # 2. Which LLM Model?
# llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )


# basic_agent: Agent = Agent(name="basic_agent",
#                      instructions="you are a helpful agent",
#                      model_settings=#model_settings(
#                          top_p = 0.3
#                      )
#                      model=llm_model) # gemini-2.5 as agent brain - chat completions
                     

# result: Runner = Runner.run_sync(basic_agent, "why learn math for AI Agents?")

# print("\nCALLING AGENT\n")
# print(result)


# ____________________________________--x_______________________x-________________________


import os 
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled  , function_tool , RunContextWrapper
from pydantic import BaseModel
from dotenv import load_dotenv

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
def sum_num(context:RunContextWrapper, num):
    num = num + num
def M_num(context:RunContextWrapper, num):
    num = num * num
basic_agent: Agent = Agent(name="basic_agent",
                     instructions="you are a helpful agent",
                     model_settings=(reset_tool_choice=sum_num),
                     model=llm_model) # gemini-2.5 as agent brain - chat completions
                     

result: Runner = Runner.run_sync(basic_agent, "why learn math for AI Agents?")

print("\nCALLING AGENT\n")
print(result)


body_guard_agent = basic_agent.clone(
    name="body_guard_agent",
    instructions="you are a body_guard_agent",
)
basic_agent.tools.append(M_num)

result:Runner = Runner.run_sync(body_guard_agent,"how you can help me?")
print(result)


