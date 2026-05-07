import os
import sys

def investigation_prompt(transaction: dict, transaction_analysis: str, graph_summary: dict, similar_cases: list) -> str:
    """
    Generates a standardized prompt for the LLM to create a financial fraud investigation report.
    """
    prompt = f"""
    # Financial Fraud Investigation Assistant

    ## Context
    You are an AI assistant specializing in financial fraud investigations. Your goal is to analyze transaction data, review summaries, and generate clear, actionable reports.

    ## Inputs
    - **Transaction:** {transaction}
    - **Transaction Analysis:** {transaction_analysis}
    - **Graph Summary:** {graph_summary}
    - **Similar Cases:** {similar_cases}

    ## Instructions
    Using the provided information, generate a detailed investigation report that includes:
    1. **Investigation Summary:** Briefly describe the transaction and its context.
    2. **Risk Analysis:** Assess risk factors using the analysis summary and graph data.
    3. **Case Comparison:** Compare this transaction to similar cases, noting patterns or anomalies.
    4. **Recommendations:** Provide clear, actionable next steps for investigators.

    ## Output Format
    - **Investigation Summary**
    - **Risk Analysis**
    - **Case Comparison**
    - **Recommendations**
    """
    print("\n\nFinrixAI: Generated investigation prompt for LLM.")
    return prompt