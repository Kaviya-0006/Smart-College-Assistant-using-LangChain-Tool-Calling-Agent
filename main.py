"""
Smart College Assistant AI
Entry point - runs the conversational assistant loop.
"""

from agent.assistant import CollegeAssistant
from utils.ui import print_banner, print_examples, print_divider


def main():
    print_banner()
    print_examples()

    assistant = CollegeAssistant()

    while True:
        try:
            print_divider()
            user_input = input("🎓 You: ").strip()

            if not user_input:
                continue
            if user_input.lower() in {"exit", "quit", "bye"}:
                print("\n✅ Thank you for using Smart College Assistant AI. Goodbye!\n")
                break

            print()
            response = assistant.chat(user_input)
            print(f"\n🤖 Assistant:\n{response}\n")

        except KeyboardInterrupt:
            print("\n\n✅ Session ended. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
