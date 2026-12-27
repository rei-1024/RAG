from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

#提示词模板
prompt_template = PromptTemplate.from_template("我的邻居姓{lastname},刚生了{gender}，你帮我起个名字，简单回答")

#调用.format方法注入信息即可
prompt_text = prompt_template.format(lastname="李",gender="男孩")

#创建模型对象
model = Tongyi(model="qwen-max")

#构建链
chain = prompt_template | model

res = chain.invoke(input={"lastname":"李","gender":"女儿"})
print(res)