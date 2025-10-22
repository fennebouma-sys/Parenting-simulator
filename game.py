"""
Main game loop and orchestration
"""

import sys
import random
from player import Player
from relationships import RelationshipManager
from events import EventManager
from events_database import create_all_events
from choices import ChoiceHandler, format_changes
from save_system import SaveSystem, create_game_state
from ui import UI
from config import GAME_SETTINGS, ACHIEVEMENTS, ENDING_THRESHOLDS


class ParentingSimulator:
    def __init__(self):
        """Initialize the game"""
        self.player = None
        self.relationships = None
        self.event_manager = None
        self.choice_handler = None
        self.save_system = SaveSystem()

        self.current_year = 0
        self.game_flags = {}
        self.show_stat_changes = GAME_SETTINGS["show_stat_changes"]
        self.hard_mode = GAME_SETTINGS["hard_mode"]

    def new_game(self):
        """Start a new game"""
        UI.clear_screen()
        UI.print_header("NEW GAME")

        print("Welcome to Parenting Simulator!")
        print("\nYou are Thomas, 27, living in Blijdorp with your partner.")
        print("You work as an AI Specialist at DSW Zorgverzekeraar.")
        print("You love concerts (King Gizzard!), zaalvoetbal, and trying new things.")
        print("\nYour daughter Wupje has just been born.")
        print("The next 18 years will be full of choices that shape her life... and yours.")
        print("\n" + "=" * 70)

        if UI.confirm("\nReady to begin?"):
            self._initialize_new_game()
            self.game_loop()

    def _initialize_new_game(self):
        """Initialize a new game state"""
        self.player = Player()
        self.relationships = RelationshipManager()
        self.event_manager = EventManager()
        self.choice_handler = ChoiceHandler(self.player, self.relationships)

        # Load all events
        all_events = create_all_events()
        for event in all_events:
            self.event_manager.add_event(event)

        self.current_year = 0
        self.game_flags = {}

        # Show Wupje's personality
        personality = self.relationships.get_wupje_personality()
        talents = self.relationships.get_wupje_talents()

        print(f"\n✨ Wupje's Personality: {personality['type']}")
        print(f"   Traits: {', '.join(personality['traits'])}")
        print(f"\n🎯 Natural Talents: {', '.join(talents)}")
        UI.pause()

    def load_game(self):
        """Load a saved game"""
        UI.clear_screen()
        UI.print_header("LOAD GAME")

        saves = self.save_system.list_saves()

        if not saves:
            print("No saved games found.")
            UI.pause()
            return False

        # Filter out checkpoints
        saves = [s for s in saves if not s["is_checkpoint"]]

        if not saves:
            print("No saved games found (only checkpoints).")
            UI.pause()
            return False

        print("Available saves:\n")
        for i, save in enumerate(saves, 1):
            print(f"{i}. {save['save_name']} - Year {save['year']} - {save['timestamp']}")

        print(f"\n{len(saves) + 1}. Cancel")

        choice = UI.get_choice(len(saves) + 1)

        if choice == len(saves) + 1 or choice == -1:
            return False

        save_to_load = saves[choice - 1]
        game_state = self.save_system.load_game(save_to_load["save_name"])

        if game_state:
            self._load_game_state(game_state)
            return True

        return False

    def load_checkpoint(self):
        """Load a checkpoint"""
        UI.clear_screen()
        UI.print_header("LOAD CHECKPOINT")

        checkpoints = self.save_system.get_available_checkpoints()

        if not checkpoints:
            print("No checkpoints found.")
            UI.pause()
            return False

        print("Available checkpoints:\n")
        for i, year in enumerate(checkpoints, 1):
            print(f"{i}. Year {year}")

        print(f"\n{len(checkpoints) + 1}. Cancel")

        choice = UI.get_choice(len(checkpoints) + 1)

        if choice == len(checkpoints) + 1 or choice == -1:
            return False

        year_to_load = checkpoints[choice - 1]
        game_state = self.save_system.load_checkpoint(year_to_load)

        if game_state:
            self._load_game_state(game_state)
            return True

        return False

    def _load_game_state(self, game_state: dict):
        """Load game state from dictionary"""
        self.current_year = game_state["current_year"]
        self.player = Player.from_dict(game_state["player"])
        self.relationships = RelationshipManager.from_dict(game_state["relationships"])

        all_events = create_all_events()
        self.event_manager = EventManager.from_dict(game_state["event_manager"], all_events)

        self.choice_handler = ChoiceHandler.from_dict(
            game_state["choice_handler"],
            self.player,
            self.relationships
        )
        self.game_flags = game_state["game_flags"]

    def game_loop(self):
        """Main game loop"""
        while self.current_year <= GAME_SETTINGS["ending_year"]:
            # Check for game over conditions
            if self._check_game_over():
                break

            # Display year
            UI.clear_screen()
            UI.print_year_header(self.current_year)

            # Show stats
            print(self.player.get_stat_summary())
            print()

            # Show relationship warnings
            warnings = self.relationships.check_critical_relationships()
            if warnings:
                UI.print_warnings(warnings)

            # Create checkpoint if needed
            if self.current_year in GAME_SETTINGS["checkpoint_years"]:
                game_state = create_game_state(
                    self.player, self.relationships, self.choice_handler,
                    self.event_manager, self.current_year, self.game_flags
                )
                self.save_system.create_checkpoint(game_state, self.current_year)
                print(f"💾 Checkpoint saved at Year {self.current_year}\n")

            # Get events for this year
            event = self.event_manager.trigger_random_event(
                self.current_year, self.player, self.relationships
            )

            if event:
                self._handle_event(event)
            else:
                # Generate a basic year event
                self._handle_yearly_progress()

            # Advance year
            self.current_year += 1

            # Auto-save
            if self.current_year % 2 == 0:  # Save every 2 years
                self._auto_save()

        # Game ended
        self._show_ending()

    def _handle_event(self, event):
        """Handle a specific event"""
        UI.print_event(event.title, event.description)

        # Check which choices are available
        disabled_choices = {}
        for i, choice in enumerate(event.choices, 1):
            can_choose, reason = self.choice_handler.check_choice_requirements(choice)
            if not can_choose:
                disabled_choices[i] = reason

            # Add preview if not hard mode
            if not self.hard_mode:
                choice["preview"] = self.choice_handler.get_choice_preview(choice, True)

        UI.print_choices(event.choices, not self.hard_mode, disabled_choices)

        # Get player choice
        while True:
            choice_num = UI.get_choice(len(event.choices), disabled_choices)

            if choice_num == -1:  # Quit
                if self._handle_quit():
                    return
                continue
            elif choice_num == -2:  # Stats
                UI.print_stats(self.player)
                UI.clear_screen()
                UI.print_year_header(self.current_year)
                UI.print_event(event.title, event.description)
                UI.print_choices(event.choices, not self.hard_mode, disabled_choices)
                continue
            elif choice_num == -3:  # Relationships
                UI.print_relationships(self.relationships)
                UI.clear_screen()
                UI.print_year_header(self.current_year)
                UI.print_event(event.title, event.description)
                UI.print_choices(event.choices, not self.hard_mode, disabled_choices)
                continue
            elif choice_num == -4:  # Help
                UI.print_help()
                UI.clear_screen()
                UI.print_year_header(self.current_year)
                UI.print_event(event.title, event.description)
                UI.print_choices(event.choices, not self.hard_mode, disabled_choices)
                continue
            else:
                break

        # Apply choice consequences
        chosen = event.choices[choice_num - 1]
        changes = self.choice_handler.apply_consequences(chosen, self.current_year)

        # Show changes
        if self.show_stat_changes:
            UI.print_changes(changes)

        UI.pause()

    def _handle_yearly_progress(self):
        """Handle a year with no major events"""
        print(f"📅 Year {self.current_year} passes...")
        print("\nLife continues with the usual rhythm:")
        print("• Work at DSW")
        print("• Time with Wupje and Schatje")
        print("• Zaalvoetbal on weekends")
        print("• Listening to podcasts")

        # Small stat adjustments for normal year
        self.player.modify_stat("energy", 5, "routine year")
        self.player.modify_stat("happiness", 2, "routine year")

        UI.pause()

    def _check_game_over(self):
        """Check for game over conditions"""
        # Check for critical failures
        wupje = self.relationships.get_relationship("Wupje")
        schatje = self.relationships.get_relationship("Schatje")

        if wupje.values["trust"] < 10 and self.current_year > 15:
            self.game_flags["ending"] = "estranged"
            return True

        if self.player.hidden_stats["thomas_burnout"] >= 90:
            self.game_flags["ending"] = "burnout"
            return True

        return False

    def _show_ending(self):
        """Show the game ending"""
        UI.clear_screen()

        # Determine ending
        ending_type, ending_data = self._determine_ending()

        # Collect final stats
        wupje = self.relationships.get_relationship("Wupje")
        schatje = self.relationships.get_relationship("Schatje")

        final_stats = {
            "wupje_trust": wupje.values["trust"],
            "wupje_happiness": wupje.values["happiness"],
            "schatje_love": schatje.values["love"],
            "work_life_balance": self.player.skills["work_life_balance"]
        }

        # Check achievements
        achievements = self._check_achievements()
        achievement_names = [ACHIEVEMENTS[a]["name"] for a in achievements]

        UI.print_ending(ending_type, ending_data["description"], final_stats, achievement_names)

        print(f"\n{UI.BOLD}Your Journey:{UI.RESET}")
        print(f"Total Decisions Made: {len(self.player.decisions_made)}")
        print(f"Achievements Unlocked: {len(achievements)}/{len(ACHIEVEMENTS)}")
        print(f"Memories Created: {len(self.player.memories)}")

        UI.pause("\nPress Enter to return to main menu...")

    def _determine_ending(self):
        """Determine which ending the player gets"""
        # Check if specific ending was flagged
        if "ending" in self.game_flags:
            ending_type = self.game_flags["ending"]
            return ending_type, ENDING_THRESHOLDS[ending_type]

        # Calculate which ending based on stats
        wupje = self.relationships.get_relationship("Wupje")
        schatje = self.relationships.get_relationship("Schatje")

        stats = {
            "wupje_trust": wupje.values["trust"],
            "wupje_happiness": wupje.values["happiness"],
            "schatje_love": schatje.values["love"],
            "work_life_balance": self.player.skills["work_life_balance"],
            "money": self.player.stats["money"],
            "work_performance": self.player.stats["work_performance"],
            "thomas_burnout": self.player.hidden_stats["thomas_burnout"]
        }

        # Check endings in order of priority
        for ending_name, ending_data in ENDING_THRESHOLDS.items():
            requirements = ending_data["requirements"]
            meets_requirements = all(
                stats.get(req, 0) >= value
                for req, value in requirements.items()
            )

            if meets_requirements:
                return ending_name, ending_data

        # Default ending
        return "default", {
            "description": "You did your best. Wupje is grown and finding her way. Your relationship is... complicated. But there's still time to connect."
        }

    def _check_achievements(self):
        """Check which achievements were unlocked"""
        achievements = []

        # Perfect attendance
        event_history = self.event_manager.event_history
        school_events = [e for e in event_history if "school" in e.get("event_id", "")]
        if all("missed" not in str(e) for e in school_events):
            achievements.append("perfect_attendance")

        # Work-life master
        if self.player.skills["work_life_balance"] >= 70:
            achievements.append("work_life_master")

        # Concert buddy
        concert_count = len([d for d in self.player.decisions_made if "concert" in str(d).lower() and "wupje" in str(d).lower()])
        if concert_count >= 5:
            achievements.append("concert_buddy")

        # Patience saint
        if self.player.skills["patience"] >= 80:
            achievements.append("patience_saint")

        # Relationship health
        schatje = self.relationships.get_relationship("Schatje")
        if schatje.values["love"] >= 60:
            achievements.append("divorce_avoided")

        # Wupje trust
        wupje = self.relationships.get_relationship("Wupje")
        if wupje.values["trust"] >= 85:
            achievements.append("best_friend_dad")

        # Money management
        if self.player.stats["money"] >= 40:
            achievements.append("provider")

        return achievements

    def _handle_quit(self):
        """Handle quit command"""
        if UI.confirm("Do you want to save before quitting?"):
            self._save_game()

        if UI.confirm("Really quit?"):
            sys.exit(0)

        return False

    def _save_game(self):
        """Save the current game"""
        game_state = create_game_state(
            self.player, self.relationships, self.choice_handler,
            self.event_manager, self.current_year, self.game_flags
        )
        self.save_system.save_game(game_state, "current")

    def _auto_save(self):
        """Auto-save the game"""
        game_state = create_game_state(
            self.player, self.relationships, self.choice_handler,
            self.event_manager, self.current_year, self.game_flags
        )
        self.save_system.save_game(game_state, "autosave")

    def settings_menu(self):
        """Settings menu"""
        while True:
            UI.clear_screen()
            UI.print_header("SETTINGS")

            print(f"1. Show Stat Changes: {'ON' if self.show_stat_changes else 'OFF'}")
            print(f"2. Hard Mode (No Previews): {'ON' if self.hard_mode else 'OFF'}")
            print("3. Back")
            print()

            choice = UI.get_choice(3)

            if choice == 1:
                self.show_stat_changes = not self.show_stat_changes
            elif choice == 2:
                self.hard_mode = not self.hard_mode
            elif choice == 3:
                break

    def main_menu(self):
        """Main menu loop"""
        while True:
            UI.print_menu()

            choice = UI.get_choice(5)

            if choice == 1:
                self.new_game()
            elif choice == 2:
                if self.load_game():
                    self.game_loop()
            elif choice == 3:
                if self.load_checkpoint():
                    self.game_loop()
            elif choice == 4:
                self.settings_menu()
            elif choice == 5 or choice == -1:
                if UI.confirm("Really quit?"):
                    print("\nThanks for playing!")
                    sys.exit(0)


def main():
    """Main entry point"""
    game = ParentingSimulator()
    game.main_menu()


if __name__ == "__main__":
    main()
