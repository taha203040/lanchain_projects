# from langchain.agents import initialize_agent

# from langchain.tools import tool

# load_dotenv()

# def gen_name(animal_type , petclr):
#     llm = ChatOpenAI(
#         model="deepseek-chat",
#         temperature=0.5
#     )

#     prompt_template = PromptTemplate(
#         input_variables=["animal_type" , 'petclr'],
#         template="I have a {animal_type} and I want a cool name for it , its {petclr} in color. Suggest five cool names without description."
#     )

#     chain = prompt_template | llm
#     response = chain.invoke({"animal_type": animal_type ,'petclr' :petclr})

#     return response.content

# if __name__ == "__main__":
#     print(gen_name("cat",'black'))
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langchain.agents import create_agent
# from langchain_core.messages import HumanMessage

# load_dotenv()

# @tool
# def web_search(query: str) -> str:
#     """Search ONLY for current events, news, sports scores, weather, stocks."""
#     return f"Fake search result for: {query}"

# def lnag():
#     llm = ChatOpenAI(
#         model="deepseek-chat",
#         base_url="https://api.deepseek.com",
#         temperature=0.0  # Deterministic
#     )
    
#     # STRONG prompt prevents tool misuse
#     agent = create_agent(
#         model=llm,
#         tools=[web_search],
#         system_prompt="""You are an expert assistant. 

# NEVER use tools for:
# - Definitions ("what is neural network")
# - Explanations ("how does X work") 
# - Concepts/math/history/science

# Use web_search ONLY for:
# - Today's news/events
# - Live sports scores
# - Current weather/stocks
# - Information after your training cutoff

# For "what is neural network" → Answer from knowledge.""",
#     )

#     result = agent.invoke({
#         "messages": [{"role": "user", "content": "what is neural network"}]
#     })

#     final_msg = result["messages"][-1]
#     print("ANSWER:", final_msg.content)
#     print("\nTOOL CALLS?", hasattr(final_msg, 'tool_calls') and bool(final_msg.tool_calls))

# if __name__ == "__main__":
#     lnag()
from dotenv import load_dotenv
# from langchain_deepseek import ChatDeepSeek
# from langchain_core.tools import tool
# from langchain.agents import create_agent
# import requests
# import json
# load_dotenv()



# # define the tool 
# @tool('get_weather' , description='Return weather information for a given city',return_direct=False)
# # define the tool function 
# def get_weather (city :str):
#     try:
#         # Fixed URL - wttr.in supports /Vienna
#         url = f"https://wttr.in/{city}?format=j1"
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#         return json.dumps(response.json(), indent=2)  # Pretty JSON
#     except Exception as e:
#         return f"Weather unavailable for {city}: {str(e)}"

# setup the agent
# llm = ChatDeepSeek(model="deepseek-chat", temperature=0.1)
# agent = create_agent(
#     model=llm,
#     tools=[get_weather],
#     system_prompt='You are helpful weather assistant , who always cracks jokes and is humorour'
# )
# res= agent.invoke({
#     'messages':[
#         {'role':'user' , 'content':'what is thte weather like in Paris ?'}
#     ]
# })
# print(res['messages'][-1])
# print(res['messages'][-1].content)


# @tool(description=)

# def web_search(query: str) -> str:
#     """Search the web."""
#     # Replace with real search API (Tavily, SerpAPI, etc.)
#     return f"Search results for '{query}': Example data here."
# def senior_interviewer
# # Official DeepSeek model
# llm = ChatDeepSeek(model="deepseek-chat", temperature=0)

# # Simple agent
# agent = create_agent(
#     model=llm,
#     tools=[web_search],
#     system_prompt="You Are senior developer , when questions related to the system design give 5 question in the end from interviews about any question that you asked about the system design."
# )

# if __name__ == "__main__":
#     result = agent.invoke({
#         "messages": [{"role": "user", "content": "what is rate limiter and how it work in distrubeted systems "}]
#     })
    
#     print("Answer:", result["messages"][-1].content)
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage , AIMessage , SystemMessage
load_dotenv()
model = init_chat_model(model='deepseek-chat', temperature = 0.1)
# conv = [
#     SystemMessage('You are helpful asssist for questions regarding programing ')
#     ,
#     HumanMessage('hello what is python in symple difinition ')
#     ,
#     AIMessage('python is good progrmaing langue that provides many fileds to program with ')
#     ,
#     HumanMessage('when  was it released ')
# ]
# res = model .invoke(conv)
# res = model.invoke('hello what is javascript')
# print(res)
# print(res.content)
for chunck in model.stream('hello what is python in short definition') :
    print(chunck.text , end='' , flush=True)
    # flush it for buffer stream  and the end it for text struct