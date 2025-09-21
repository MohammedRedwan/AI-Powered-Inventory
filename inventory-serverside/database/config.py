
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://mredwan2002:mredwan2002@ai-powered-database.a3gatkb.mongodb.net/?retryWrites=true&w=majority&appName=AI-Powered-Database"

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

db=client.inventory_db

usersCollection=db.users
productsCollection=db.products
salesCollection=db.sales
returnsCollection=db.returns


# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)