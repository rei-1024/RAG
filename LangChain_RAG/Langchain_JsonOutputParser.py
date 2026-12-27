from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi

#创建所需的解析器
str_parser = StrOutputParser()
json_parser = JsonOutputParser()

#创建模型
model = ChatTongyi(model="qwen3.7-max")

#第一个提示词模板
first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，仅需起名其他什么都不要说，并封装为json格式返回给我，要求key为name，value为你起的名字"
    
)

#第二个提示词模板
second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

chain = first_prompt | model | json_parser | second_prompt | model | str_parser

res: str = chain.stream({"lastname": "张", "gender": "女儿"})
for chunk in res:
  print(chunk,end="",flush=True)
