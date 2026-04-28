import sys
import argparse
from core.llm_connector import LLMConnector
from core.agent import MastanAgent
from gui.main_window import MainWindow
from PyQt5.QtWidgets import QApplication

def run_cli(agent):
    print("--- LOCAL_MASTAN CLI MODE ---")
    print("Ki obostha boss? (Type 'exit' to quit)")
    while True:
        try:
            user_input = input("\nUser: ")
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("Accha boss, pore kotha hobe. Allah hafez!")
                break
            
            print("Mastan is thinking...", end="\r")
            response = agent.plan_and_execute(user_input, callback=lambda x: print(f"[{x}]", end="\r"))
            print(f"\nMastan: {response}")
        except KeyboardInterrupt:
            break

def main():
    parser = argparse.ArgumentParser(description="LOCAL_MASTAN - Offline Banglish AI Agent")
    parser.add_argument("--cli", action="store_true", help="Run in CLI mode")
    parser.add_argument("--model", default="mistral", help="Ollama model to use")
    parser.add_argument("--check", action="store_true", help="Check Ollama health")
    args = parser.parse_args()

    llm = LLMConnector(model=args.model)
    
    if args.check:
        ok, msg = llm.check_health()
        print(f"Status: {msg}")
        sys.exit(0 if ok else 1)

    # Check health before starting
    ok, msg = llm.check_health()
    if not ok:
        print(f"Error: {msg}")
        if not args.cli:
            # In GUI mode, we might want to show a popup, but for now just exit
            pass
        # sys.exit(1) # Commented out so it can run even if Ollama is off (for UI testing)

    agent = MastanAgent(llm)

    if args.cli:
        run_cli(agent)
    else:
        app = QApplication(sys.argv)
        window = MainWindow(agent)
        window.show()
        sys.exit(app.exec_())

if __name__ == "__main__":
    main()
