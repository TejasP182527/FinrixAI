import os
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
import json
from random_id import random_id

#Importing components
from src.agents.report_agent.agent import ReportAgent
from src.agents.transaction_agent.agent import TransactionAgent
from src.graph.graph_builder import GraphBuilder
from src.rag.retriever import FraudMemoryRetriever

#Sample data for testing
from src.data.fraud_data import fraud_cases
from src.data.transaction_data import transactions

def main(analysis_agent, report_agent, graph_builder, retriever):
    '''
    Main function to run the FinrixAI application.
    '''
    try:
        print("\n\nWelcome to FinrixAI - Autonomous Financial Fraud Investigation System powered by Agentic AI")
        custom_id = random_id(length=9, character_set="0123456789")
        
        # Example transaction data
        transaction = {
            "transaction_id": f"TXN{custom_id}",
            "sender": "AccountA",
            "receiver": "AccountB",
            "amount": 6595000,
            "location": "Pune",
            "device_id": "D88776"
        }
        print(f"\n\nFinrixAI: Processing transaction - {transaction['transaction_id']}")

        print(f"\n\n==== TRANSACTION ANALYSIS ====")
        analysis_result = analysis_agent.evaluate_transaction(transaction)
        print(f"\n\nFinrixAI: Transaction Analysis Completed...")
        
        print(f"\n\n==== GRAPH CONSTRUCTION ====")
        graph = graph_builder.build_graph(transaction)
        graph_summary = graph_builder.summarize_graph(graph)
        print(f"\n\nGraph Summary: {graph_summary}")

        print(f"\n\n==== RETRIEVING SIMILAR CASES ====")
        similar_cases = retriever.retrieve_similar_cases(transaction)

        print(f"\n\n==== GENERATING REPORT ====")
        report = report_agent.generate_report(transaction, analysis_result, graph_summary, similar_cases)
        print(f"\n\nFinrixAI: Report Generated...\n{report}")

        return report

    except Exception as e:
        print(f"\n\nFinrixAI: Error in main execution: {e}")
        return "Error in main execution."

if __name__ == "__main__":
    main(TransactionAgent, ReportAgent, GraphBuilder, FraudMemoryRetriever)