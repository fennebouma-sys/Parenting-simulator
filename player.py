"""
Player character class (Thomas) with stats, skills, and progression
"""

import copy
from typing import Dict, Any
from config import INITIAL_STATS, HIDDEN_STATS, THOMAS_PROFILE


class Player:
    def __init__(self, profile: Dict = None):
        """Initialize player with profile and stats"""
        self.profile = profile or copy.deepcopy(THOMAS_PROFILE)
        self.stats = copy.deepcopy(INITIAL_STATS)
        self.hidden_stats = copy.deepcopy(HIDDEN_STATS)
        self.skills = {
            "patience": 60,
            "communication": 65,
            "work_life_balance": 50,
            "conflict_resolution": 50,
            "emotional_intelligence": 55,
            "teaching": 45,
            "cooking": 60,
            "sports_coaching": 50
        }
        self.achievements = []
        self.memories = []
        self.decisions_made = []

    def modify_stat(self, stat_name: str, amount: int, reason: str = "") -> Dict[str, Any]:
        """Modify a stat and return the change info"""
        if stat_name in self.stats:
            old_value = self.stats[stat_name]
            self.stats[stat_name] = max(0, min(100, self.stats[stat_name] + amount))
            new_value = self.stats[stat_name]
            change = new_value - old_value

            # Update hidden stats based on stat changes
            self._update_hidden_stats(stat_name, new_value)

            return {
                "stat": stat_name,
                "old": old_value,
                "new": new_value,
                "change": change,
                "reason": reason
            }
        return {}

    def modify_skill(self, skill_name: str, amount: int) -> Dict[str, Any]:
        """Modify a skill and return the change info"""
        if skill_name in self.skills:
            old_value = self.skills[skill_name]
            self.skills[skill_name] = max(0, min(100, self.skills[skill_name] + amount))
            new_value = self.skills[skill_name]
            change = new_value - old_value

            return {
                "skill": skill_name,
                "old": old_value,
                "new": new_value,
                "change": change
            }
        return {}

    def _update_hidden_stats(self, stat_name: str, value: int):
        """Update hidden stats based on visible stat changes"""
        # Depression increases when happiness is low or work-life balance is bad
        if stat_name == "happiness" and value < 40:
            self.hidden_stats["thomas_depression"] = min(100, self.hidden_stats["thomas_depression"] + 2)

        # Burnout increases with low energy and high work performance pressure
        if stat_name == "energy" and value < 30:
            self.hidden_stats["thomas_burnout"] = min(100, self.hidden_stats["thomas_burnout"] + 3)

        # Work-life balance affects both depression and burnout
        if stat_name == "work_life_balance" and value < 30:
            self.hidden_stats["thomas_burnout"] = min(100, self.hidden_stats["thomas_burnout"] + 2)
            self.hidden_stats["thomas_depression"] = min(100, self.hidden_stats["thomas_depression"] + 1)

    def can_afford(self, cost: int) -> bool:
        """Check if player can afford something"""
        return self.stats["money"] >= cost

    def has_energy(self, energy_needed: int) -> bool:
        """Check if player has enough energy"""
        return self.stats["energy"] >= energy_needed

    def spend_money(self, amount: int, reason: str = ""):
        """Spend money"""
        return self.modify_stat("money", -amount, reason)

    def spend_energy(self, amount: int, reason: str = ""):
        """Spend energy"""
        return self.modify_stat("energy", -amount, reason)

    def add_memory(self, memory: str, year: int):
        """Add a memory"""
        self.memories.append({"text": memory, "year": year})

    def add_achievement(self, achievement_id: str):
        """Add an achievement"""
        if achievement_id not in self.achievements:
            self.achievements.append(achievement_id)

    def record_decision(self, decision: Dict):
        """Record a decision made"""
        self.decisions_made.append(decision)

    def get_parenting_style(self) -> str:
        """Determine current parenting style based on decisions"""
        return self.hidden_stats["parenting_style"]

    def update_parenting_style(self, choice_type: str):
        """Update parenting style based on choices"""
        # This will be calculated based on patterns in decisions
        if choice_type == "strict":
            if self.hidden_stats["parenting_style"] != "strict":
                # Moving toward strict
                pass
        elif choice_type == "lenient":
            if self.hidden_stats["parenting_style"] != "lenient":
                # Moving toward lenient
                pass

    def get_stat_summary(self) -> str:
        """Get formatted stat summary"""
        lines = []
        lines.append("=== YOUR STATS ===")
        lines.append(f"Energy: {self._get_stat_bar('energy')} {self.stats['energy']}/100")
        lines.append(f"Happiness: {self._get_stat_bar('happiness')} {self.stats['happiness']}/100")
        lines.append(f"Money: {self._get_stat_bar('money')} {self.stats['money']}/100")
        lines.append(f"Health: {self._get_stat_bar('health')} {self.stats['health']}/100")
        lines.append(f"Work Performance: {self._get_stat_bar('work_performance')} {self.stats['work_performance']}/100")
        lines.append(f"\nPatience: {self._get_stat_bar('patience', is_skill=True)} {self.skills['patience']}/100")
        lines.append(f"Communication: {self._get_stat_bar('communication', is_skill=True)} {self.skills['communication']}/100")
        lines.append(f"Work-Life Balance: {self._get_stat_bar('work_life_balance', is_skill=True)} {self.skills['work_life_balance']}/100")
        return "\n".join(lines)

    def _get_stat_bar(self, stat_name: str, is_skill: bool = False) -> str:
        """Generate a visual bar for a stat"""
        value = self.skills[stat_name] if is_skill else self.stats[stat_name]
        filled = int(value / 10)
        empty = 10 - filled

        # Color coding
        if value >= 70:
            return "[" + "█" * filled + "░" * empty + "]"
        elif value >= 40:
            return "[" + "▓" * filled + "░" * empty + "]"
        else:
            return "[" + "▒" * filled + "░" * empty + "]"

    def to_dict(self) -> Dict:
        """Convert player to dictionary for saving"""
        return {
            "profile": self.profile,
            "stats": self.stats,
            "hidden_stats": self.hidden_stats,
            "skills": self.skills,
            "achievements": self.achievements,
            "memories": self.memories,
            "decisions_made": self.decisions_made
        }

    @classmethod
    def from_dict(cls, data: Dict):
        """Load player from dictionary"""
        player = cls(data["profile"])
        player.stats = data["stats"]
        player.hidden_stats = data["hidden_stats"]
        player.skills = data["skills"]
        player.achievements = data["achievements"]
        player.memories = data["memories"]
        player.decisions_made = data["decisions_made"]
        return player
