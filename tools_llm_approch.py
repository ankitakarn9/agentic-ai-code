# Mock LLM for local testing
class MockLLM:
    def reason(self, query):
        query = query.lower()

        if "sales" in query and ("increase" in query or "growth" in query or "difference" in query):
            return "sales_comparison"

        if any(op in query for op in ['+', '-', '*', '/']):
            return "calculator"

        math_keywords = ["add", "sum", "total", "calculate"]
        for word in math_keywords:
            if word in query:
                return "calculator"

        return "qa"


# OpenAI LLM - Production Ready
"""
from openai import OpenAI

class OpenAILLM:
    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)

    def reason(self, query):
        prompt = f'''
        You are an AI agent that selects the correct tool.
        Available tools: calculator, sales_comparison, qa

        User query: {query}

        Reply with only one word:
        calculator OR sales_comparison OR qa
        '''

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content.strip().lower()
"""



# Tools
def sales_tool():
    # Mock sales database
    return {
        "November": 120000,
        "December": 150000,
        "January": 170000
    }

def calculator_tool(expression):
    return eval(expression)

def qa_tool(question):
    return "This is a knowledge-based answer."


tools = {
    "sales": sales_tool,
    "calculator": calculator_tool,
    "qa": qa_tool
}



# Agent with Tool Chaining
class SmartBusinessAgent:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools

    def run(self, query):
        intent = self.llm.reason(query)

        # Case 1: Sales Increase Query (Multi-step tool chaining)
        if intent == "sales_comparison":
            sales_data = self.tools["sales"]()

            months = list(sales_data.keys())
            last_month = months[-1]
            prev_month = months[-2]

            last_value = sales_data[last_month]
            prev_value = sales_data[prev_month]

            expression = f"{last_value} - {prev_value}"
            increase = self.tools["calculator"](expression)

            return f"Sales increased by {increase} from {prev_month} to {last_month}"

        # Case 2: Direct Calculator Query
        if intent == "calculator":
            return self.tools["calculator"](query)

        # Case 3: Q&A Query
        return self.tools["qa"](query)



# Running Agent Using Mock LLM
llm = MockLLM()   # I will Replace this with OpenAILLM(api_key="your-key") in production
agent = SmartBusinessAgent(llm, tools)

print(agent.run("How much has the sales increased?"))
print(agent.run("50 * 4"))
print(agent.run("Explain Agentic AI"))
