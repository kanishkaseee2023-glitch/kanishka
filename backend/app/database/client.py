from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

class MongoDBClient:
    def __init__(self):
        self.client = AsyncIOMotorClient(settings.mongodb_url)
        self.db = self.client[settings.database_name]

    def get_collection(self, collection_name: str):
        return self.db[collection_name]

    def close(self):
        self.client.close()

# Initialize MongoDB client
mongo_client = MongoDBClient()

def get_user_collection():
    return mongo_client.get_collection("users")

def get_quiz_collection():
    return mongo_client.get_collection("quizzes")

def get_performance_collection():
    return mongo_client.get_collection("performance")