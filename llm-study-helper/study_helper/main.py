import sys
from .chains import summary_chain, quiz_chain, plan_chain, quiz_parser
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown

console = Console()

def study_helper(topic: str):
    # Summary Section
    console.print(Panel(f"📘 Summary of {topic}", style="purple"))
    summary = summary_chain.invoke({"topic": topic})
    console.print(Markdown(summary.content if hasattr(summary, "content") else str(summary)))

    # Quiz Section
    console.print(Panel(f"📝 Quiz on {topic}", style="orange1"))
    quiz_output = quiz_chain.invoke({"topic": topic})

    try:
        quiz = quiz_parser.parse(quiz_output)
        table = Table(title="Quiz Questions", show_lines=True)
        table.add_column("Question", style="cyan", overflow="fold")
        table.add_column("Options", style="yellow")
        table.add_column("Answer", style="green")

        for q in quiz if isinstance(quiz, list) else [quiz]:
            options = "\n".join([f"- {opt}" for opt in q["options"]])
            table.add_row(q["question"], options, q["answer"])

        console.print(table)

    except Exception:
        raw_content = quiz_output.content if hasattr(quiz_output, "content") else str(quiz_output)
        console.print("[red]⚠️ Could not parse quiz JSON, showing raw output:\n")
        console.print(Markdown(raw_content))

    # Study Plan Section
    console.print(Panel(f"📅 Study Plan for {topic}", style="green"))
    plan_output = plan_chain.invoke({"topic": topic})

    try:
        # Attempt to parse JSON into structured plan
        plan = plan_output if isinstance(plan_output, dict) else None
        if plan:
            table = Table(title="Study Plan", show_lines=True)
            table.add_column("Day", style="cyan", justify="center")
            table.add_column("Focus", style="magenta")
            table.add_column("Activities", style="yellow")

            for day in plan.get("days", []):
                activities = "\n".join(day.get("activities", []))
                table.add_row(day.get("day", ""), day.get("focus", ""), activities)

            console.print(table)
        else:
            raise ValueError("Plan not in JSON format")

    except Exception:
        raw_content = plan_output.content if hasattr(plan_output, "content") else str(plan_output)
        console.print("[red]⚠️ Could not parse plan JSON, showing raw text:\n")
        console.print(Markdown(raw_content))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        console.print("Usage: python -m study_helper.main '<topic>'", style="bold red")
        sys.exit(1)

    topic = sys.argv[1]
    study_helper(topic)
