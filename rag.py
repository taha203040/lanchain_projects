#simple rag
# from dotenv import load_dotenv
# # from langchain.embeddings import HuggingFaceEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings

# load_dotenv()

# # تهيئة نموذج التحويل إلى متجهات
# embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# # النصوص
# texts = [
#     'i like apples',
#     'i hate bannana ',
#     'i like grabs',
#     'i hate strabery',
# ]

# # إنشاء قاعدة FAISS
# vector_store = FAISS.from_texts(texts=texts, embedding=embed)

# # البحث عن النصوص الأكثر تشابهًا
# # results = vector_store.similarity_search('apple are my favorite food', k=7)
# results = vector_store.similarity_search('what fruit does the person like  ', k=7)
# results = vector_store.similarity_search('what fruit does the person hate ', k=7)

# # عرض النتائج
# for doc in results:
#     print(doc.page_content)
# implement it in agent
from langchain.agents import create_agent
from langchain_core.tools import create_retriever_tool
from dotenv import load_dotenv
# from langchain.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings

load_dotenv()

# تهيئة نموذج التحويل إلى متجهات
embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# النصوص
texts = [
    'i like apples',
    'i hate bannana ',
    'i like grabs',
    'i hate strabery',
]

# إنشاء قاعدة FAISS
vector_store = FAISS.from_texts(texts=texts, embedding=embed)
 
# البحث عن النصوص الأكثر تشابهًا
# results = vector_store.similarity_search('apple are my favorite food', k=7)
results = vector_store.similarity_search('what fruit does the person like  ', k=7)
results = vector_store.similarity_search('what fruit does the person hate ', k=7)
retriver = vector_store.as_retriever(kwargs={'k':3})
ret_tool = create_retriever_tool(retriever=retriver , name='kn_search',description='searching the match data based on the data taht given')

agent = create_agent(
    model='deepseek-chat',
    tools=[ret_tool],
    system_prompt=(
    'You are a helpful assistant specialized in fruit preferences. For any questions about fruits that a person likes or dislikes, first call the kn_search tool to retrieve relevant context from the provided data. After retrieving the information, analyze it and provide a clear, concise answer summarizing the fruits the person likes and dislikes based on the retrieved data. Do not make up any information not present in the retrieved context.')
)
res = agent.invoke({
    'messages': [{'role': 'user', 'content': 'What fruits does the user like and dislike?'}]
})
print(res)

# print(res['messages'[-1]])
# عرض النتائج
# for doc in results:
#     print(doc.page_content)