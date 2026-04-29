from agents.parser import parse_content
from agents.summarizer import summarize
from agents.quiz import generate_quiz
from agents.explainer import explain
from agents.planner import optimize_learning

def main():
    text = input("请输入学习内容：\n")

    print("\n🔍 解析中...")
    parsed = parse_content(text)
    print(parsed)

    print("\n📝 生成笔记...")
    notes = summarize(text)
    print(notes)

    print("\n❓ 生成题目...")
    quiz = generate_quiz(text)
    print(quiz)

    question = input("\n请输入一道不会的题：\n")
    explanation = explain(question)
    print("\n📘 讲解：")
    print(explanation)

    wrong = input("\n输入做错的题（用于优化学习路径）：\n")
    plan = optimize_learning(wrong)
    print("\n🧭 学习建议：")
    print(plan)

if __name__ == "__main__":
    main()
