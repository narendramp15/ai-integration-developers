from langchain_openai import ChatOpenAI
from app.services.order_service import lookup_order
from app.rag.search import search_docs

class SupportAgent:

    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

    async def handle(self, message: str):

        if "order" in message.lower():
            return lookup_order(message)

        docs = search_docs(message)

        prompt = f'''
You are a helpful customer support assistant.

User question:
{message}

Relevant documentation:
{docs}
'''

        response = self.llm.invoke(prompt)

        return response.content