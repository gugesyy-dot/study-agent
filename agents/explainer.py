from utils.llm import call_llm

def explain(question):
    prompt = f"""
请详细讲解这个问题：
{question}
"""
    return call_llm(prompt)
