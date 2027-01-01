from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    aws_access_key_id: str
    aws_secret_access_key: str
    aws_region: str
    s3_bucket: str
    bedrock_embed_model: str
    bedrock_chat_model: str
    embed_dim: int
    pinecone_api_key: str
    pinecone_index_name: str = "contextforge"
    pinecone_index_host: str
    pinecone_cloud: str
    pinecone_region: str
    pinecone_ready_timeout: int
    database_url: str
    langfuse_secret_key: str
    langfuse_public_key: str 
    langfuse_base_url: str
    langfuse_environment: str = "development"  # use "production" when deployed
    max_upload_bytes: int = 10485760  # 10 MB
    min_relevance:float = 0.25
    hitl_enabled: bool = True
    memory_turns: int = 6 # how many turns of conversation to keep in memory for context

@lru_cache()
def get_settings():
    settings = Settings()
    return settings
