from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
  file_path="./LangChain_RAG/data/practice.pdf",
  mode="page" #默认page 每个页面形成一个Document对象
  #password=""  pdf密码
)