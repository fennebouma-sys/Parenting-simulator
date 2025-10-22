"""
User interface and display functions
"""

import os
import time
from typing import List, Dict


class UI:
    """Handle all UI display"""

    # Colors using ANSI codes
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # Colors
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"

    @staticmethod
    def clear_screen():
        """Clear the terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')

    @staticmethod
    def print_header(text: str):
        """Print a large header"""
        print(f"\n{UI.BOLD}{UI.CYAN}{'=' * 70}")
        print(f"{text.center(70)}")
        print(f"{'=' * 70}{UI.RESET}\n")

    @staticmethod
    def print_title():
        """Print game title"""
        title = """
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║           🍼  PARENTING SIMULATOR: THOMAS' JOURNEY  🍼        ║
    ║                                                               ║
    ║              From Blijdorp to Best Kept Secret                ║
    ║                    Wupje's Story: Year 0-18                   ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
        """
        print(f"{UI.CYAN}{UI.BOLD}{title}{UI.RESET}")

    @staticmethod
    def print_year_header(year: int):
        """Print year header"""
        age_descriptions = {
            0: "👶 Newborn - The Beginning",
            1: "🍼 Baby - First Steps",
            2: "👧 Toddler - Terrible Twos",
            3: "🎨 Preschool - Discovery",
            4: "📚 Preschool - Learning",
            5: "🎒 Primary School Starts",
            8: "⚽ Growing Up Fast",
            12: "🎸 Pre-Teen Years",
            15: "🎭 Teenage Drama",
            18: "🎓 Adulthood Begins"
        }

        description = age_descriptions.get(year, f"Year {year}")
        print(f"\n{UI.BOLD}{UI.YELLOW}{'═' * 70}")
        print(f"  YEAR {year}: {description}")
        print(f"{'═' * 70}{UI.RESET}\n")

    @staticmethod
    def print_event(event_title: str, event_description: str):
        """Print an event"""
        print(f"{UI.BOLD}{UI.MAGENTA}📍 EVENT: {event_title}{UI.RESET}")
        print(f"{UI.WHITE}{event_description}{UI.RESET}\n")

    @staticmethod
    def print_choices(choices: List[Dict], show_preview: bool = True, disabled_choices: Dict = None):
        """Print available choices"""
        disabled_choices = disabled_choices or {}

        print(f"{UI.BOLD}What do you do?{UI.RESET}\n")

        for i, choice in enumerate(choices, 1):
            choice_text = choice["text"]

            # Check if disabled
            if i in disabled_choices:
                reason = disabled_choices[i]
                print(f"{UI.DIM}  {i}. {choice_text} {UI.RED}[LOCKED: {reason}]{UI.RESET}")
                continue

            # Show choice
            print(f"{UI.GREEN}  {i}.{UI.RESET} {UI.BOLD}{choice_text}{UI.RESET}")

            # Show preview if enabled
            if show_preview and "preview" in choice:
                print(f"     {UI.DIM}→ {choice['preview']}{UI.RESET}")

        print()

    @staticmethod
    def get_choice(max_choice: int, disabled_choices: Dict = None) -> int:
        """Get user's choice"""
        disabled_choices = disabled_choices or {}

        while True:
            try:
                choice_input = input(f"{UI.CYAN}Enter your choice (1-{max_choice}): {UI.RESET}").strip()

                # Check for special commands
                if choice_input.lower() in ['quit', 'exit', 'q']:
                    return -1
                if choice_input.lower() in ['stats', 's']:
                    return -2
                if choice_input.lower() in ['relationships', 'r']:
                    return -3
                if choice_input.lower() in ['help', 'h', '?']:
                    return -4

                choice = int(choice_input)

                if choice < 1 or choice > max_choice:
                    print(f"{UI.RED}Please enter a number between 1 and {max_choice}{UI.RESET}")
                    continue

                if choice in disabled_choices:
                    print(f"{UI.RED}That choice is locked: {disabled_choices[choice]}{UI.RESET}")
                    continue

                return choice

            except ValueError:
                print(f"{UI.RED}Please enter a valid number{UI.RESET}")

    @staticmethod
    def print_stats(player):
        """Print player stats"""
        UI.clear_screen()
        UI.print_header("YOUR STATS")
        print(player.get_stat_summary())
        input(f"\n{UI.DIM}Press Enter to continue...{UI.RESET}")

    @staticmethod
    def print_relationships(relationships):
        """Print relationship summary"""
        UI.clear_screen()
        UI.print_header("RELATIONSHIPS")
        print(relationships.get_all_relationships_summary())
        input(f"\n{UI.DIM}Press Enter to continue...{UI.RESET}")

    @staticmethod
    def print_changes(changes: Dict):
        """Print consequence changes"""
        from choices import format_changes
        changes_text = format_changes(changes)
        if changes_text:
            print(f"\n{changes_text}\n")
            time.sleep(1)

    @staticmethod
    def print_warnings(warnings: List[str]):
        """Print warnings"""
        if warnings:
            print(f"\n{UI.RED}{UI.BOLD}⚠️  WARNINGS ⚠️{UI.RESET}")
            for warning in warnings:
                print(f"{UI.RED}{warning}{UI.RESET}")
            print()
            time.sleep(2)

    @staticmethod
    def print_ending(ending_type: str, description: str, stats: Dict, achievements: List):
        """Print game ending"""
        UI.clear_screen()
        UI.print_header("YOUR JOURNEY ENDS")

        print(f"{UI.BOLD}{UI.CYAN}Ending: {ending_type}{UI.RESET}\n")
        print(f"{UI.WHITE}{description}{UI.RESET}\n")

        print(f"\n{UI.BOLD}Final Stats:{UI.RESET}")
        print(f"Wupje's Trust: {stats.get('wupje_trust', 0)}/100")
        print(f"Wupje's Happiness: {stats.get('wupje_happiness', 0)}/100")
        print(f"Relationship with Schatje: {stats.get('schatje_love', 0)}/100")
        print(f"Work-Life Balance: {stats.get('work_life_balance', 0)}/100")

        if achievements:
            print(f"\n{UI.BOLD}{UI.YELLOW}🏆 ACHIEVEMENTS UNLOCKED 🏆{UI.RESET}")
            for achievement in achievements:
                print(f"  ✓ {achievement}")

        print()

    @staticmethod
    def print_menu():
        """Print main menu"""
        UI.clear_screen()
        UI.print_title()

        print(f"{UI.BOLD}Main Menu:{UI.RESET}\n")
        print(f"  {UI.GREEN}1.{UI.RESET} New Game")
        print(f"  {UI.GREEN}2.{UI.RESET} Load Game")
        print(f"  {UI.GREEN}3.{UI.RESET} Load Checkpoint")
        print(f"  {UI.GREEN}4.{UI.RESET} Settings")
        print(f"  {UI.GREEN}5.{UI.RESET} Quit")
        print()

    @staticmethod
    def print_help():
        """Print help text"""
        help_text = """
╔════════════════════════════════════════════════════════════════════╗
║                            HELP & TIPS                             ║
╚════════════════════════════════════════════════════════════════════╝

🎮 COMMANDS:
  - Enter number to make a choice
  - 's' or 'stats' - View your stats
  - 'r' or 'relationships' - View relationships
  - 'h' or 'help' - Show this help
  - 'q' or 'quit' - Save and quit

📊 STATS:
  • Energy: Depletes with activities, restore with rest
  • Happiness: Your mental wellbeing
  • Money: Financial resources (scale of 0-100)
  • Health: Physical health
  • Work Performance: How you're doing at DSW

🎯 SKILLS (Level up through choices):
  • Patience: Ability to handle stress
  • Communication: How well you express yourself
  • Work-Life Balance: Can you juggle it all?

💕 RELATIONSHIPS:
  Each person tracks multiple attributes:
  • Wupje: Bond, Trust, Happiness
  • Schatje: Love, Trust, Resentment
  • Family & Friends: Closeness, specific attributes

⚠️  WARNING SIGNS:
  • Low Energy → Burnout risk
  • Low Happiness → Depression risk
  • Schatje's Resentment → Relationship crisis
  • Wupje's Trust falling → Long-term damage

🎯 TIPS:
  • Balance is key - neglecting any area has consequences
  • Some choices have long-term effects
  • Relationships remember your past choices
  • Not all problems have perfect solutions
  • Checkpoints at years 5, 10, 15 let you replay

        """
        UI.clear_screen()
        print(help_text)
        input(f"\n{UI.DIM}Press Enter to continue...{UI.RESET}")

    @staticmethod
    def confirm(message: str) -> bool:
        """Get yes/no confirmation"""
        while True:
            response = input(f"{UI.YELLOW}{message} (y/n): {UI.RESET}").strip().lower()
            if response in ['y', 'yes']:
                return True
            if response in ['n', 'no']:
                return False
            print(f"{UI.RED}Please enter 'y' or 'n'{UI.RESET}")

    @staticmethod
    def pause(message: str = "Press Enter to continue..."):
        """Pause and wait for input"""
        input(f"\n{UI.DIM}{message}{UI.RESET}\n")
