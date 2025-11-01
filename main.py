import json
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

# ============================================================
# Load environment variables (your OpenAI API key)
# ============================================================

load_dotenv()   # This loads the .env file and adds all key-value pairs to environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:  # Safety check
    raise ValueError("❌ OPENAI_API_KEY not found! Please add it to your .env file.")


# ============================================================
# Initialize the OpenAI LLM using LangChain wrapper
# ============================================================

# Initialize model
try:
    llm = init_chat_model(
        model="gpt-4o-mini",
        temperature=0.6,
        openai_api_key=OPENAI_API_KEY
    )
    print("✅ Model loaded successfully!")

    # Test prompt
    response = llm.invoke("Say hello, I am your AI agent.")
    print("\nResponse from LLM:\n", response.content)

except Exception as e:
    print("❌ Error loading model or calling OpenAI API:")
    print(e)
    
    
# ============================================================
# 3️⃣ Helper functions for memory (store past problems & solutions)
# ============================================================
MEMORY_FILE = "memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r") as memory:
        return json.load(memory)
    
def save_memory(mem):
    with open(MEMORY_FILE, "w") as memory:
        json.dump(mem, memory, indent=4)
        


# ============================================================
# 4️⃣ Core function: research a developer problem
# ============================================================
        
    