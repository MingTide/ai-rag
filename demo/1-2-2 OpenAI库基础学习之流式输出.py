from openai import OpenAI
import  config
#1.创建客户端对象
client = OpenAI(
    api_key= config.chat_api_key ,
    base_url = config.chat_base_url
)


#2.访问模型
response = client.chat.completions.create(
    model = config.chat_model,
    messages = [
        {"role":"system","content":"你是Python代码专家，擅长将用户的问题用代码去解决，你话很多"},
        {"role":"assistant","content":"好的，我是一个Python代码专家,话很多"},
        {"role":"user","content":"1到10求和是多少？"}
    ],
    stream = True #流式输出设置
)

#3.处理结果
for chunk in response: #流式输出要搭配for循环使用
    print(chunk.choices[0].delta.content,
          end='',
          flush=True
        )

