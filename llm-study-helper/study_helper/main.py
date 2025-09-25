import sys
from .chains import summary_chain, quiz_chain, plan_chain, quiz_parser

def study_helper(topic: str):
    print(f"\n📘 Summary of {topic}:\n")
    summary = summary_chain.invoke({"topic": topic})
    print(summary)

    print(f"\n📝 Quiz on {topic}:\n")
    quiz_output = quiz_chain.invoke({"topic": topic})
    try:
        quiz = quiz_parser.parse(quiz_output)
        for i, q in enumerate(quiz if isinstance(quiz, list) else [quiz], 1):
            print(f"{i}. {q['question']}")
            for opt in q['options']:
                print(f"   - {opt}")
            print(f"   ✅ Answer: {q['answer']}\n")
    except Exception:
        print("⚠️ Could not parse quiz JSON, raw output:\n", quiz_output)

    print(f"\n📅 Study Plan for {topic}:\n")
    plan = plan_chain.invoke({"topic": topic})
    print(plan)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m study_helper.main '<topic>'")
        sys.exit(1)

    topic = sys.argv[1]
    study_helper(topic)