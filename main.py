from dotenv import load_dotenv
from agents.orchestrator import orchestrator

load_dotenv()

def main():
    print("Multi-Agent System Ready!")
    print("Try: 'research AI trends', 'build a calculator', 'plan my product launch'\n")
    
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "quit":
            break
        
        print("\nOrchestrator deciding...\n")
        result = orchestrator(user_input)
        print(f"\nResult:\n{result}\n")
        print("-" * 50)

if __name__ == "__main__":
    main()