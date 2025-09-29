"""
Main runner for AI-LCA Tool.
Launches a simple CLI chatbot interface.
"""

import sys
from ai_lca_tool.app import chatbot
from ai_lca_tool.utils import helpers


def main():
    print("🌍 AI-LCA Tool Chatbot")
    print("Type 'upload <file_path>' to provide a dataset (CSV or XLSX).")
    print("Type 'calculate lca' to run analysis on the uploaded dataset.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            sys.exit(0)

        if user_input.startswith("upload "):
            file_path = user_input.replace("upload ", "").strip()
            try:
                saved_path = helpers.save_uploaded_file(file_path)
                print(f"✅ File uploaded and saved: {saved_path}")
            except Exception as e:
                print(f"❌ Upload failed: {str(e)}")
            continue

        # Otherwise, send input to chatbot
        response = chatbot.chatbot_response(user_input)
        print(f"Bot: {response}\n")


if __name__ == "__main__":
    main()
