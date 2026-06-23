# main.py
import os
from dotenv import load_dotenv
from autogen import AssistantAgent, UserProxyAgent

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

config_list = [
    {"model": "gpt-4o-mini",
      "api_key": os.getenv("OPENAI_API_KEY")
    }
]

assistant = AssistantAgent(
    name="assistant",
    llm_config={"config_list": config_list},
)

user_proxy = UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",          # fully automatic, no manual approval
    max_consecutive_auto_reply=5,
    code_execution_config={"work_dir": "coding", "use_docker": False},
    is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
)

user_proxy.initiate_chat(
    assistant,
    message="Write Python code to find all prime numbers below 50, run it, and show me the result. Say TERMINATE when done."
)