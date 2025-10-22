"""
Choice system and consequence handler
"""

from typing import Dict, List, Any
from player import Player
from relationships import RelationshipManager


class ChoiceHandler:
    def __init__(self, player: Player, relationships: RelationshipManager):
        """Initialize choice handler"""
        self.player = player
        self.relationships = relationships
        self.flags = []  # Track flags from choices
        self.consequences_log = []

    def apply_consequences(self, choice: Dict, current_year: int) -> Dict[str, List]:
        """
        Apply consequences from a choice

        Returns a dict of changes categorized by type
        """
        changes = {
            "player_stats": [],
            "player_skills": [],
            "relationships": [],
            "hidden": [],
            "flags": [],
            "memories": []
        }

        consequences = choice.get("consequences", {})

        # Apply player stat changes
        if "player" in consequences:
            for stat, value in consequences["player"].items():
                if stat in self.player.stats:
                    result = self.player.modify_stat(stat, value, choice.get("text", ""))
                    if result:
                        changes["player_stats"].append(result)

        # Apply skill changes
        if "skills" in consequences:
            for skill, value in consequences["skills"].items():
                result = self.player.modify_skill(skill, value)
                if result:
                    changes["player_skills"].append(result)

        # Apply relationship changes
        if "relationships" in consequences:
            for person, attrs in consequences["relationships"].items():
                for attr, value in attrs.items():
                    result = self.relationships.modify_relationship(
                        person, attr, value, choice.get("text", "")
                    )
                    if result:
                        changes["relationships"].append(result)

        # Apply hidden stat changes
        if "hidden" in consequences:
            for hidden_stat, value in consequences["hidden"].items():
                if hidden_stat in self.player.hidden_stats:
                    old_value = self.player.hidden_stats[hidden_stat]
                    self.player.hidden_stats[hidden_stat] = max(0, min(100,
                        self.player.hidden_stats[hidden_stat] + value))
                    changes["hidden"].append({
                        "stat": hidden_stat,
                        "change": value
                    })

        # Handle flags
        if "flags" in choice:
            for flag in choice["flags"]:
                self.flags.append(flag)
                changes["flags"].append(flag)

        # Handle memories
        if "memory" in choice:
            self.player.add_memory(choice["memory"], current_year)
            changes["memories"].append({
                "person": "Thomas",
                "memory": choice["memory"]
            })

        # Add memory for Wupje if specified
        if "memory" in choice and isinstance(choice["memory"], str):
            # Check if there's a Wupje-specific memory
            wupje_memory = choice.get("wupje_memory")
            if wupje_memory:
                self.relationships.add_memory("Wupje", wupje_memory, current_year)
                changes["memories"].append({
                    "person": "Wupje",
                    "memory": wupje_memory
                })

        # Log this consequence
        self.consequences_log.append({
            "year": current_year,
            "choice": choice.get("text", ""),
            "changes": changes
        })

        return changes

    def check_choice_requirements(self, choice: Dict) -> tuple[bool, str]:
        """
        Check if a choice's requirements are met

        Returns (can_choose, reason_if_not)
        """
        requirements = choice.get("requirements", {})

        # Check stat requirements
        for stat, required_value in requirements.items():
            if stat in self.player.stats:
                if self.player.stats[stat] < required_value:
                    return False, f"Requires {stat}: {required_value} (you have {self.player.stats[stat]})"

            if stat in self.player.skills:
                if self.player.skills[stat] < required_value:
                    return False, f"Requires {stat} skill: {required_value} (you have {self.player.skills[stat]})"

        # Check flag requirements
        required_flags = requirements.get("flags", [])
        for flag in required_flags:
            if flag not in self.flags:
                return False, f"Requires previous choice: {flag}"

        return True, ""

    def get_choice_preview(self, choice: Dict, show_preview: bool = True) -> str:
        """Get a preview of what a choice will do (for easy mode)"""
        if not show_preview:
            return ""

        consequences = choice.get("consequences", {})
        preview_parts = []

        # Player stats
        if "player" in consequences:
            stat_changes = []
            for stat, value in consequences["player"].items():
                symbol = "+" if value > 0 else ""
                stat_changes.append(f"{stat.title()}: {symbol}{value}")
            if stat_changes:
                preview_parts.append("You: " + ", ".join(stat_changes))

        # Relationships
        if "relationships" in consequences:
            for person, attrs in consequences["relationships"].items():
                rel_changes = []
                for attr, value in attrs.items():
                    symbol = "+" if value > 0 else ""
                    rel_changes.append(f"{attr}: {symbol}{value}")
                if rel_changes:
                    preview_parts.append(f"{person}: " + ", ".join(rel_changes))

        return " | ".join(preview_parts) if preview_parts else "???"

    def has_flag(self, flag: str) -> bool:
        """Check if a flag is set"""
        return flag in self.flags

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "flags": self.flags,
            "consequences_log": self.consequences_log
        }

    @classmethod
    def from_dict(cls, data: Dict, player: Player, relationships: RelationshipManager):
        """Load from dictionary"""
        handler = cls(player, relationships)
        handler.flags = data.get("flags", [])
        handler.consequences_log = data.get("consequences_log", [])
        return handler


def format_changes(changes: Dict) -> str:
    """Format changes for display"""
    lines = []

    # Player stats
    if changes["player_stats"]:
        lines.append("\n--- YOUR CHANGES ---")
        for change in changes["player_stats"]:
            symbol = "▲" if change["change"] > 0 else "▼"
            color = "↑" if change["change"] > 0 else "↓"
            lines.append(f"{symbol} {change['stat'].replace('_', ' ').title()}: {change['old']} → {change['new']} ({change['change']:+d})")

    # Skills
    if changes["player_skills"]:
        lines.append("\n--- SKILL CHANGES ---")
        for change in changes["player_skills"]:
            symbol = "▲" if change["change"] > 0 else "▼"
            lines.append(f"{symbol} {change['skill'].replace('_', ' ').title()}: {change['old']} → {change['new']} ({change['change']:+d})")

    # Relationships
    if changes["relationships"]:
        lines.append("\n--- RELATIONSHIP CHANGES ---")
        for change in changes["relationships"]:
            symbol = "♥" if change["change"] > 0 else "💔"
            lines.append(f"{symbol} {change['person']} - {change['attribute'].replace('_', ' ').title()}: {change['old']} → {change['new']} ({change['change']:+d})")

    # Memories
    if changes["memories"]:
        lines.append("\n--- NEW MEMORIES ---")
        for memory in changes["memories"]:
            lines.append(f"📝 {memory['person']}: {memory['memory']}")

    # Flags
    if changes["flags"]:
        lines.append("\n--- UNLOCKED ---")
        for flag in changes["flags"]:
            lines.append(f"🔓 {flag.replace('_', ' ').title()}")

    return "\n".join(lines)
