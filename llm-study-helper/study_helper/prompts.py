from langchain.prompts import PromptTemplate

# --- Prompts ---
summary_prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple terms for a high school student, "
             "using 2-3 short paragraphs and an example."
)

quiz_prompt = PromptTemplate(
    input_variables=["topic"],
    template=(
        "Create 3 multiple-choice quiz questions about {topic}. "
        "Each should have 4 options. Return the result in this format:\n"
        "{{quiz_format_instructions}}"
    )
)

plan_prompt = PromptTemplate(
    input_variables=["topic"],
    template="Create a simple 5-day study plan for a high school student to learn {topic}. "
             "Keep each day short and practical."
)