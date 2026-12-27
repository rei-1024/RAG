from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

parser = StrOutputParser()   # 输出解析器：把模型返回的 AIMessage 对象转换成纯字符串
model = ChatTongyi(model="qwen3.7-max")
prompt = PromptTemplate.from_template(
  "我邻居姓：{lastname},刚生了{gender},请起名，仅告诉我名字不要解释任何话"
)

chain = prompt | model | parser | model | parser
 
res = chain.invoke({"lastname":"李","gender":"女孩"})
print(res)