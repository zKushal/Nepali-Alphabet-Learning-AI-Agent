from pydantic_ai import Agent
from agent.system_prompt import create_agent
from db.connection import init_db
from dotenv import load_dotenv

def main():
    init_db()
    agent = create_agent()

    print("\nWelcome to the Learning Agent! Type 'exit' or 'quit' to end the session.\n")


    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in {"exit", "quit", "clear", "cls", "reset", "goodbye", "bye"}:
            print("Thank you for using the Learning Agent. Goodbye!")
            break

        if not user_input.strip():
            print("Please enter a valid input.")
            continue

        response = agent.run_sync(user_input)
        print(f"\nAgent: {response.output}\n")

if __name__ == "__main__":
    load_dotenv()  # Load environment variables from .env file
    main()
