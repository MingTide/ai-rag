#knowledge_base.py
import os

path = "./Data/MD5_data.text"  #check_md5函数  store_md5函数

chroma_collection_name = "RAG_Knowledge"        #KnowledgeBaseService类
# 在线向量模型：阿里云百炼 text-embedding-v4（取代本地 Ollama 模型）
embedding_model = "text-embedding-v4"           #KnowledgeBaseService类，SearchServiceRetriever类【search_service.py】

# dashscope SDK 的访问地址与密钥（密钥只从环境变量读取，不写进代码）
dashscope_base_http_api_url = "https://llm-sljn96jkbcnf5b3i.cn-beijing.maas.aliyuncs.com/api/v1"
dashscope_api_key = os.getenv("DASHSCOPE_API_KEY", "")

chroma_persist_directory = "./chroma_db"        #KnowledgeBaseService类

spliter_chunk_size = 1000                       #KnowledgeBaseService类
spliter_chunk_overlap = 100                     #KnowledgeBaseService类
separators = ["\n\n","\n",".","?","!","。","？","！"," ",""]  #KnowledgeBaseService类

split_threshold = 1000         #KnowledgeBaseService类的_to_vector_store函数

#search_service.py
search_result_maxnum = 1  #向量检索最多返回的结果数量

#rag.py
# chat 走 OpenAI 兼容接口（与 apiKey.py 里的 MaaS 服务一致），不再使用本地 Ollama
chat_model = "kimi-k3.1-pro"
chat_base_url = "https://llm-sljn96jkbcnf5b3i.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
chat_api_key = dashscope_api_key

session_id_config = {
        "configurable": {"session_id": "admin_user"}
    }








