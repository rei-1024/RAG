#embedding -> 文本转向量

from langchain_community.embeddings import DashScopeEmbeddings

#创建模型对象(不传model默认用的是text-embeddings-v1)
model = DashScopeEmbeddings()

#不用invoke和stream
#embed_query,embed_documents
print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你","我不喜欢你","我非常喜欢你"]))