from dotenv import load_dotenv
from langchain.agents import create_agent 
from langchain.agents.middleware import ModelRequest , ModelResponse , dynamic_prompt
from dataclasses import dataclass
load_dotenv()



# define clas with match cases 
@dataclass

class Context :
    user_role :str 

@dynamic_prompt
def usr_rl_prmt(req : ModelRequest)-> str :
    usr_rl = req.runtime.context.user_role
    base_prompt = ' You are a helpful assistant with very concise '
    match usr_rl:
       case 'expert':
        return (
            f"{base_prompt} "
            "Provide a highly detailed, technically rigorous explanation. "
            "Use precise terminology, cover internal mechanisms, trade-offs, "
            "edge cases, and real-world implications. Avoid simplifications."
        )

       case 'beginner':
        return (
            f"{base_prompt} "
            "Explain the concept in a clear and simple way. "
            "Avoid jargon, define essential terms briefly, "
            "and focus on intuition and core ideas before details."
        )

       case 'child':
        return (
            f"{base_prompt} "
            "Explain the concept as if you are talking to a 5-year-old child. "
            "Use very simple words, short sentences, concrete examples, "
            "and friendly analogies. Do not use technical terms."
        )

       case _:
        return base_prompt


agent = create_agent(middleware=[usr_rl_prmt] , model='deepseek-chat',context_schema=Context)
res = agent.invoke({'messages' :[{'role':'user' , 'content' :'explain pointers'}]} , context=Context(user_role='child'))
# print(res)
# print(res['messages'][-1])
print(res['messages'][-1].content)
