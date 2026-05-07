#LLM Client code
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

class LLMClient:
    def __init__(self):
        self.model = genai.GenerativeModel("gemini-2.5-flash-lite")

    def generate_response(self, prompt, agent_name):
        try:
            print(f"\n\nFinrixAI: Generating response for agent - {agent_name}")
            response = self.model.generate_content(prompt)
            print(f"\n\nFinrixAI: Generated response for agent - {agent_name}:\n{response.text}")
            return response.text
        except Exception as e:
            print(f"\n\nFinrixAI: Error generating response for agent - {agent_name}: {e}")
            return "Error generating response."