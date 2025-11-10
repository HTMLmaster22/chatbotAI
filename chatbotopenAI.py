import openai

# Set your API key
openai.api_key = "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"

def chat_with_gpt(prompt):
    # Use the correct method for chat completions in OpenAI SDK v1.0.0 or higher
    response = openai.completions.create(
        model="gpt-3.5-turbo",  # or "gpt-4" based on your needs
        prompt=prompt,
        max_tokens=150  # You can adjust this as needed
    )
    
    # Return the content of the response
    return response.choices[0].text.strip()

if __name__ == '__main__':
    while True:
        # Get user input
        user_input = input("You: ")
        
        # Exit condition
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Chatbot: Goodbye!")
            break

        # Get the chatbot response
        response = chat_with_gpt(user_input)
        
        # Output the chatbot's response
        print("Chatbot:", response)
