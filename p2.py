from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from base64 import b64decode
load_dotenv()
model = init_chat_model('deepseek-chat',)
message = {
    'role':'user','content':[
        {'type':'text','text':'describe the contents of this image '},
        {
            # 'type':'image','url':'https://www.akc.org/wp-content/uploads/2017/11/Miniature-Bull-Terrier-standing-outdoors.jpg'
                        'type':'image','base64':b64decode(open('g.png' , 'rb').read()).decode()
, 'mime-type':'image/png'
        }
        ]
    }

# for chnk in model.stream([message]) :
#     print(chnk , end='', flush=True)
res = model.invoke([message])
print(res)