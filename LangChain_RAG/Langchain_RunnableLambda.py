from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables import RunnableLambda

model = ChatTongyi(model="qwen3.7-max")
str_parser = StrOutputParser()

first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请帮忙起名字，仅告知我名字，不要额外信息。"
)

second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

#lambda 参数: 返回值
#表达式它等价于：
#def 函数名(参数):
#  return 返回值表达式

#函数的入参：ALMessage -> dict ({"name":"xxx"}),将函数封装到RunnableLambda里
My_func = RunnableLambda(lambda ai_msg:{"name":ai_msg.content})

chain = first_prompt | model | My_func |second_prompt | model | str_parser

for chunk in chain.stream({"lastname": "张", "gender": "女孩"}):
    print(chunk, end="", flush=True)