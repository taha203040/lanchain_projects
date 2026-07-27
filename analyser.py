# define text and vector 
from langchain.agents import create_agent
from langchain_core.tools import create_retriever_tool
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
# from langchain.documents_lo
# define embeding 
load_dotenv()
embed = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

# type 
with open('http.txt','r' , encoding='utf-8') as f :
    content = f.read()

# define the vector store 
vector_store = FAISS.from_texts([content], embedding=embed)
res = vector_store.similarity_search('what is http in the internet world')
for i, doc in enumerate(res, start=1):
    print(f"--- Result {i} ---")
    print(doc.page_content)

# setup the retrivel 
retver = vector_store.as_retriever(k=3)
# create rtirver tool 
ret_tool = create_retriever_tool(retriever=retver , name='http_data', description='searching about the topic http based on the data that given')
# setup the agent
agent = create_agent(model='deepseek-chat', tools=[ret_tool] , system_prompt='You are a very helpful assistant . For any questions about http , first call http_data to retrieve relevant context from the provided data. After retrieving the information, analyze it and provide a clear, concise answer summarizing')
# # print data
# ress = agent.invoke({
#     'messages' : [{'role':'user', 'content' :'what is http in the internet world'}]
# })
# # print(res)
# print('content',ress['messages'][-1].content)
