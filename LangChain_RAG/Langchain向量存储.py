from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader

vector_store = InMemoryVectorStore(
  embedding=DashScopeEmbeddings()
)

loader = CSVLoader(
  file_path="./LangChain_Rag/data/student.csv",
  encoding="utf-8",
  source_column="name"  #指定本条数据的来源是哪里
)

documents = loader.load()

#向量存储的 新增，删除，存储
vector_store.add_documents(
  documents=documents,  #被添加的文档，类型：list[document]
  ids= ["id"+str(i) for i in range(1,len(documents)+1)]   #给添加的文档提供id（字符串） list[str]
)

#删除 传入[id,id...]
vector_store.delete(["id1","id2"])

#检索
result = vector_store.similarity_search(
  "陈俊宇",
  2   #检索结果要几个
)

print(result)