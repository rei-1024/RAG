from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
  file_path = "./LangChain_RAG/data/student.csv",
  csv_args={
    "delimiter":",",  #指定分隔符
    "quotechar":'"',  #指定带有分隔符文本的引号包围是单引号还是双引号
    "fieldnames":["a","b","c"] #如果数据原本有表头就不要这行代码，没有就可以用
  },
  encoding="utf-8"
)

#批量加载.load() -> [Document,Document,...
documents = loader.load()

#.lazy_load()
for document in loader.lazy_load():
  print(document)