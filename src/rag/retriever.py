import json
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from src.data.fraud_data import fraud_cases

class FraudMemoryRetriever:
    '''
    FraudMemoryRetriever is responsible for retrieving relevant past transaction data to assist in fraud detection.
    uses static methods to perform retrieval operations.
    '''

    @staticmethod
    def retrieve_similar_cases(transaction: dict):
        try:
            print(f"\n\nFinrixAI: Retrieving fraud memory for transaction: {transaction['transaction_id']}")
            amount = transaction['amount']
            similar_cases = []
            for case in fraud_cases.values():
                if abs(case['amount'] - amount) < 10000:  # Example criterion: similar amount
                    similar_cases.append(case)
            print(f"\n\nFinrixAI: Retrieved {len(similar_cases)} similar cases for transaction: {transaction['transaction_id']}")
            return similar_cases
        
        except Exception as e:
            print(f"\n\nFinrixAI: Error retrieving fraud memory: {e}")
            return []