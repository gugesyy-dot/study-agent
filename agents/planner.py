from utils.llm import call_llm

def optimize_learning(wrong_questions):
    prompt = f"""
分析这些错题并给出学习建议：
{wrong_questions}
"""
    return call_llm(prompt)
