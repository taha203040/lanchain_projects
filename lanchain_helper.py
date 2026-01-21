from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

def gen_name(animal_type , petclr):
    llm = ChatOpenAI(
        model="deepseek-chat",
        temperature=0.5
    )

    prompt_template = PromptTemplate(
        input_variables=["animal_type" , 'petclr'],
        template="I have a {animal_type} and I want a cool name for it , its {petclr} in color. Suggest five cool names without description."
    )

    chain = prompt_template | llm
    response = chain.invoke({"animal_type": animal_type ,'petclr' :petclr})

    return response.content

if __name__ == "__main__":
    print(gen_name("cat",'black'))
