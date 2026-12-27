from langchain_community.chat_models.tongyi import ChatTongyi

#得到模型对象，qwen3-max就是聊天模型
model = ChatTongyi(model="qwen3.7-max")

#准备消息列表
messages = [
  ("system","你是一个田园诗人"),
  ("human","给我创造一首唐诗，废话不要太多")
]

#流式输出
res = model.stream(input=messages)

#for循环迭代打印输出,通过.content来获取内容
for chunk in res:
  print(chunk.content,end="",flush=True)