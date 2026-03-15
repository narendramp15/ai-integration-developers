from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferWindowMemory

SYSTEM_PROMPT = '''
You are a helpful customer support assistant.
Answer product questions and help users check order status.
'''

class SupportBot:

    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
        self.memory = ConversationBufferWindowMemory(k=10)

    async def respond(self, message: str):
        response = self.llm.invoke(message)
        return response.content