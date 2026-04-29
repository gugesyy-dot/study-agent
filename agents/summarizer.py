from utils.llm import call_llm

def summarize(text):
    prompt = f"""
请将以下内容整理为清晰的学习笔记：
{text}
"""
    return call_llm(prompt)
