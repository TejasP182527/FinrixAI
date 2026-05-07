import os
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from llm.llm_client import LLMClient
from agents.report_agent.prompt import investigation_prompt

class ReportAgent:
    '''
    ReportAgent is responsible for generating a financial fraud investigation report based on transaction data, analysis summaries, graph summaries, and similar cases.
    Uses Static methods to generate prompts and interact with the LLM client.
    '''
    @staticmethod
    def generate_report(transaction: dict, transaction_analysis: str, graph_summary: dict, similar_cases: list) -> str:
        '''
        Generates a financial fraud investigation report using the LLM client.
        '''
        try:
            prompt = investigation_prompt(transaction, transaction_analysis, graph_summary, similar_cases)
            llm_client = LLMClient()
            report = llm_client.generate_response(prompt,"Report Agent")
            print("\n\nFinrixAI: Generated investigation report from LLM.")
            return report
        except Exception as e:
            print(f"\n\nFinrixAI: Error generating investigation report: {e}")
            return "Error generating investigation report."