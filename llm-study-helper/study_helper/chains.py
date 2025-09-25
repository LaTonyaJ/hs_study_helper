from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from .config import llm
from .prompts import summary_prompt, quiz_prompt, plan_prompt
from langchain.schema.runnable import RunnableSequence

# --- Chains ---
summary_chain = summary_prompt | llm

# Quiz output schema
quiz_schema = [
    ResponseSchema(name="question", description="The quiz question"),
    ResponseSchema(name="options", description="Multiple choice options as a list"),
    ResponseSchema(name="answer", description="Correct answer")
]
quiz_parser = StructuredOutputParser.from_response_schemas(quiz_schema)
quiz_format_instructions = quiz_parser.get_format_instructions()
quiz_chain = quiz_prompt | llm

plan_chain = plan_prompt | llm