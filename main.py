from graph import graph
from dotenv import load_dotenv

from langgraph.checkpoint.mongodb import MongoDBSaver
load_dotenv()
MONGODB_URL = "localhost:27017"


def init():
    while True:
        user_input = input("> ")
        result = graph.invoke({"messages":[{"role":"user","content":user_input}]})
        print(result)

init()        
