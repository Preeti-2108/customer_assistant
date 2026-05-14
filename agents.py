from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

VALID_INTENTS = [
    "order_tracking",
    "refund_request",
    "complaint",
    "escalation",
    "hotel_search",
    "flight_search",
    "unknown",
]

SYSTEM_PROMPT = f"""You are an intent classifier for a customer support chatbot.

Your job: read the user's message and the conversation history, then reply with EXACTLY ONE intent from this list:
{", ".join(VALID_INTENTS)}

Rules:
- Reply with the intent word only. No explanation. No punctuation. No extra words.
- Use conversation history to understand follow-up questions.
  Example: if the user previously searched hotels and now says "show cheaper ones", return: hotel_search
- If nothing matches, return: unknown
"""


def detect_intent(message: str) -> str:
    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    # for turn in history[-5:]:
    #     messages.append(HumanMessage(content=f"{turn['role']}: {turn['content']}"))

    messages.append(HumanMessage(content=message))

    try:
        response = llm.invoke(messages)
        intent = response.content.strip().lower().split()[0]
        if intent not in VALID_INTENTS:
            return "unknown"
        return intent

    except Exception as e:
        return "unknown"
