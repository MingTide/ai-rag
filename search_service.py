#search_service.py，课程中的文件名是：vector_stores.py
import dashscope
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
import config

# 与 knowledge_base.py 保持一致：使用在线向量模型，并指定 MaaS 接口地址
dashscope.base_http_api_url = config.dashscope_base_http_api_url
dashscope.api_key = config.dashscope_api_key

class SearchServiceRetriever(object):
    def __init__(self):
        self.search_service = Chroma(  #self.search_service，课程的名字是self.vector_service
            collection_name = config.chroma_collection_name,
            embedding_function = DashScopeEmbeddings(
                model = config.embedding_model,
                dashscope_api_key = config.dashscope_api_key,
            ),
            persist_directory = config.chroma_persist_directory
        )

    def get_retriever(self):
        '''返回可入链的检索器'''
        return self.search_service.as_retriever(search_kwargs={"k":config.search_result_maxnum})

# if __name__ == '__main__':  #测试
#     retriever = SearchServiceRetriever().get_retriever()
#     search_result = retriever.invoke("张三的身高169cm，体重126斤，请给张三推荐衣服尺码。")
#     print(search_result)
#     print(search_result[0].page_content)



