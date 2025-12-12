import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

# --- LOAD ENVIRONMENT VARIABLES FROM .env FILE ---
load_dotenv() 

def run_chatbot():
    """
    Initializes the Gemini API and runs an interactive command-line chatbot.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("Error: GEMINI_API_KEY not found.")
        print("Please check your .env file to ensure the key is correctly set.")
        return

    try:
        # Pass the key explicitly to the client
        client = genai.Client(api_key=api_key) 
    except Exception as e:
        print("Error initializing the Gemini client. Check the key format.")
        print(f"Details: {e}")
        return

    model_name = 'gemini-2.5-flash'
    
    # Create a new chat session to maintain conversation history
    chat = client.chats.create(model=model_name)
    
    
    print("-" * 37)

    while True:
        # Get user input from the command prompt
        user_prompt = input("(Type 'quit', 'exit', or 'q' to end the conversation.) Type your prompt here: ")
        
        # Check for exit commands (THIS IS THE MODIFIED LINE)
        if user_prompt.lower() in ['quit', 'exit', 'q']:
            print("Chatbot: Goodbye!")
            break

        if not user_prompt.strip():
            continue

        try:
            # Send the user's message to the chat session
            response = chat.send_message(user_prompt)
            
            # Print the model's response
            print(f"Gemini: {response.text}")

        except APIError as e:
            print(f"API Error: An error occurred while communicating with the Gemini API. {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_chatbot()