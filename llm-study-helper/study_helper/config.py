import os
import sys
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv


# --- Setup ---
_ = load_dotenv(find_dotenv())
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
if not OPENAI_API_KEY:
    print("❌ Please set your OPENAI_API_KEY environment variable.")
    sys.exit(1)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)