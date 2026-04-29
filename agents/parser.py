from utils.llm import call_llm

def parse_content(text):
    prompt = f"""
提取以下内容的核心知识点、结构和关键词：
{text}
"""
    return call_llm(prompt)
