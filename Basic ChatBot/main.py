from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import json
from pathlib import Path

llm = ChatOllama( model= "free01/gemma4:e4b ", temperature=0)

history_file = Path(__file__).with_name("conversation_history.json") 

# __file__ is the path to main.py.
# Path(__file__) turns that path into a Path object.
# with_name(...) replaces main.py with conversation_history.json.
# So the history file is saved beside main.py, even if you launch the program while your terminal is in another folder.

# Let the user choose the chatbot's behavior at startup.
system_prompt = input("How should the chatbot behave? (press Enter for a helpful assistant): ").strip()
if not system_prompt:
    system_prompt = "You are a helpful assistant."

history = [SystemMessage(content=system_prompt)]

"""This code loads the saved conversation when the program starts.
- if history_file.exists(): checks whether the history file is there. If it isn’t, Python skips this block.
- history_file.read_text(encoding="utf-8") reads the file as text.
- json.loads(...) turns that text into Python data. The result is stored in saved_messages.
- for message in saved_messages: goes through each saved message, one at a time.
- If the message’s role is "user", it creates a HumanMessage and adds it to history.
- If the role is "assistant", it creates an AIMessage and adds it to history.
That rebuilds the conversation in the format LangChain expects, so the chatbot can send it to the LLM."""
if history_file.exists():
    saved_messages = json.loads(history_file.read_text(encoding="utf-8"))

    for message in saved_messages:
        if message["role"] == "user":
            history.append(HumanMessage(content=message["content"]))
        elif message["role"] == "assistant":
            history.append(AIMessage(content=message["content"]))
            
while True:
    query = input("you: ")

    if not query.strip():
        print("Please enter a message.")
        continue

    if query.strip().lower() == "exit":
        break

    if query.strip().lower() == "clear":
        history = [SystemMessage(content=system_prompt)]
        history_file.write_text("[]", encoding="utf-8")
        print("Conversation cleared.")
        continue

    history.append(HumanMessage(content=query))
    try:
        response = llm.invoke(history)
    except Exception as error:
        history.pop()  # Remove the message that could not be sent.
        print("I couldn't connect to the AI. Check that Ollama is running and the model is available.")
        print(f"Details: {error}")
        continue

    history.append(AIMessage(content=response.content))

    print(f"chatbot: {response.content}")

    # Save user and assistant messages for the next run.
    #isinstance() checks what kind of object a value is.
    """means: “Is message a HumanMessage object?” It returns True if it is, and False otherwise. In the history-saving code, it helps decide
      whether a message came from the user or the assistant, so it can save the correct role in the JSON file"""
    saved_messages = []
    for message in history:
        if isinstance(message,HumanMessage):
            saved_messages.append({"role":"user","content":message.content})

        elif isinstance(message, AIMessage):
            saved_messages.append({"role": "assistant", "content": message.content})

        history_file.write_text(
            json.dumps(saved_messages, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        """ensure_ascii=False keeps characters such as Hindi letters and emoji readable instead of converting them to codes.
        indent=2 formats the JSON with indentation so it’s easier for a person to read.
        history_file.write_text(..., encoding="utf-8") writes that text to the file using UTF-8 encoding."""


   
