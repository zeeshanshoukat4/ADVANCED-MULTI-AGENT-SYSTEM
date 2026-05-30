import colorama
from colorama import Fore, Style
from communication.orchestrator import run_multi_agent

# Initialize colorama for cross-platform colored output
colorama.init()

def print_startup_banner():
    message = "🔥 Multi-Agent System Started"
    width = len(message) + 6
    
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * width + "╗")
    print(Fore.CYAN + Style.BRIGHT + "║" + " " * width + "║")
    print(Fore.CYAN + Style.BRIGHT + "║   " + Fore.YELLOW + message + Fore.CYAN + "   ║")
    print(Fore.CYAN + Style.BRIGHT + "║" + " " * width + "║")
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * width + "╝")
    print(Style.RESET_ALL)

def main():
    print_startup_banner()
    print(Fore.WHITE + Style.DIM + "Type 'exit' to quit\n")

    while True:
        user_input = input(Fore.GREEN + Style.BRIGHT + "You: " + Style.RESET_ALL)

        if user_input.lower() == "exit":
            break

        run_multi_agent(user_input)

if __name__ == "__main__":
    main()
