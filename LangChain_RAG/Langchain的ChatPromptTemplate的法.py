#PromptTemplate:通用提示词模板，支持动态注入信息
#FewShotPromptTemplate:支持基于模板注入任意数量的示例信息
#ChatPromptTemplate：支持注入任意数量的历史会话信息

from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

chat_propmt_template = ChatPromptTemplate.from_messages(
  [
    ("system","你是一个边塞诗人，可以作诗"),
     MessagesPlaceholder("history"),
  ]
)

#历史数据list
history_data = [
   ("human","你来写一首唐代的诗,简短一点"),
   ("ai","床前明月光，疑是地上霜，举头望明月，低头思故乡"),
   ("human","解释一下唐代和宋代是诗歌的区别"),
]

#用invoke注入，用字典形式
prompt_chat = chat_propmt_template.invoke({"history":history_data}).to_string()

print(prompt_chat)

model = ChatTongyi(model="qwen3.7-max")
res = model.invoke(prompt_chat) 
print(res.content)