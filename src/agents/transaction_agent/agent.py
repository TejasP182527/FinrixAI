import os
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from llm.llm_client import LLMClient
from agents.transaction_agent.prompt import review_transaction_prompt

class TransactionAgent:
    '''
    Agent responsible for analyzing transactions and identifying potential fraud.
    Uses Staticmethods to allow for easy integration with other agents and components.
    '''
    @staticmethod
    def evaluate_transaction(transaction: dict) -> str:
        client = LLMClient()
        prompt = review_transaction_prompt(transaction)
        response = client.generate_response(prompt,"Transaction Agent")
        print("\n\nFinrixAI: Generated transaction analysis from LLM.")
        return response
