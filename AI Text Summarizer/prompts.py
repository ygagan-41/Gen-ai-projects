def get_summarization_prompt(text, summary_length, summary_format):

    length_instructions = {
        "short": "Summarize the text in 2-3 sentences. Include only the most important information.",
        "medium": "Summarize the text in one paragraph. Include the main ideas and important details.",
        "detailed": "Write a detailed summary covering all major ideas, important facts, and supporting details."
    }

    format_instructions = {
        "paragraph": "Write the summary in paragraph format.",
        "bullet": "Write the summary using clear bullet points."
    }

    if summary_length not in length_instructions:
        raise ValueError("Invalid Summary Length")

    if summary_format not in format_instructions:
        raise ValueError("Invalid Summary Format")
    
    prompt = f"""You are an intelligent AI text summarizer.
    Your task is to summarize the text provided below.
    Follow these rules:
    1. Do not add information that is not present in the original text.
    2. Keep the original meaning unchanged.
    3. Avoid unnecessary repetition.
    4. Use simple and clear language.
    5. Include important information.
    Summary Length:
    {length_instructions[summary_length]}
    
    Summary Format:
    {format_instructions[summary_format]}
    
    Original Text:
    {text}
    
    Generate the summary now."""

    return prompt