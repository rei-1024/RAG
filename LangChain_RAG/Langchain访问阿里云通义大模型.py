from langchain_community.llms.tongyi import Tongyi

model = Tongyi(model="qwen-max")

#调用invoke向模型提问（一次性返回结果）
res = model.invoke(input="你是谁？")

print(res)