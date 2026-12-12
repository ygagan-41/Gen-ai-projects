from langchain_ollama import ChatOllama
from prompts import get_summarization_prompt

llm = ChatOllama(
    model = "free01/gemma4:e4b",
    temperature=0.2
)

def summarize_text(text, summary_length, summary_format):

    #create the prompt
    prompt  = get_summarization_prompt(
        text,
        summary_length,
        summary_format
    )

    #send prompt to the AI Model
    response = llm.invoke(prompt)

    return response.content