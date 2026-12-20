import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("API key not found! Check your .env file.")
    exit()
    
client = genai.Client(api_key=API_KEY)

def ask_llm(question,subject):
    try:
        response=client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
            You are a helpful college study assistant.
            Explain in simple English with examples.
            Subject: {subject}
            Question: {question}
            """
        )
        return response.text or "No answer generated."
    except Exception as e:
        print("API Error:", e)
        return None
#----------------- Main Chatbot -----------------#
def main():
    print("\n ===== SKill Me AI =====")
    # --- input from user
    subject=input("Enter subject: ").strip() or "General"
    while True:
        question=input("\n You: ").strip()
        if question.lower()=="quit":
            print("Goodbye! Happy learning.")
            break
        else:
            if not question:
                print("Please enter a question.")
                continue
            print("\n AI:",ask_llm(question,subject))

        #----call the LLM API to get answer
if __name__=="__main__":
    main()