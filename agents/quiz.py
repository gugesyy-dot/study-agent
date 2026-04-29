from utils.llm import call_llm

def generate_quiz(text):
    prompt = f"""
根据以下内容生成3道选择题和2道简答题：
{text}
"""
    return call_llm(prompt)
