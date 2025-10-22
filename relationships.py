"""
Relationship tracking system for all characters
"""

import copy
from typing import Dict, List, Any
from config import INITIAL_RELATIONSHIPS, WUPJE_PERSONALITIES, WUPJE_TALENTS
import random


class Relationship:
    def __init__(self, name: str, initial_values: Dict):
        """Initialize a relationship"""
        self.name = name
        self.values = copy.deepcopy(initial_values)
        self.history = []

    def modify(self, attribute: str, amount: int, reason: str = "") -> Dict[str, Any]:
        """Modify a relationship attribute"""
        if attribute in self.values:
            old_value = self.values[attribute]
            self.values[attribute] = max(0, min(100, self.values[attribute] + amount))
            new_value = self.values[attribute]
            change = new_value - old_value

            # Record the change
            self.history.append({
                "attribute": attribute,
                "change": change,
                "reason": reason
            })

            return {
                "person": self.name,
                "attribute": attribute,
                "old": old_value,
                "new": new_value,
                "change": change,
                "reason": reason
            }
        return {}

    def add_memory(self, memory: str, year: int):
        """Add a memory with this person"""
        if "memories" in self.values:
            self.values["memories"].append({"text": memory, "year": year})

    def get_summary(self) -> str:
        """Get formatted relationship summary"""
        lines = [f"=== {self.name.upper()} ==="]
        for key, value in self.values.items():
            if key != "memories" and key != "personality" and key != "talents":
                if isinstance(value, (int, float)):
                    bar = self._get_bar(value)
                    lines.append(f"{key.replace('_', ' ').title()}: {bar} {value}/100")
                elif isinstance(value, str):
                    lines.append(f"{key.replace('_', ' ').title()}: {value}")
        return "\n".join(lines)

    def _get_bar(self, value: int) -> str:
        """Generate a visual bar"""
        filled = int(value / 10)
        empty = 10 - filled
        if value >= 70:
            return "[" + "♥" * filled + "·" * empty + "]"
        elif value >= 40:
            return "[" + "○" * filled + "·" * empty + "]"
        else:
            return "[" + "·" * filled + " " * empty + "]"

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "name": self.name,
            "values": self.values,
            "history": self.history
        }

    @classmethod
    def from_dict(cls, data: Dict):
        """Load from dictionary"""
        rel = cls(data["name"], data["values"])
        rel.history = data["history"]
        return rel


class RelationshipManager:
    def __init__(self):
        """Initialize relationship manager"""
        self.relationships = {}
        for name, values in INITIAL_RELATIONSHIPS.items():
            self.relationships[name] = Relationship(name, values)

        # Initialize Wupje with random personality and talents
        self._initialize_wupje()

    def _initialize_wupje(self):
        """Initialize Wupje's personality and talents"""
        wupje = self.relationships["Wupje"]

        # Assign random personality
        personality = random.choice(WUPJE_PERSONALITIES)
        wupje.values["personality"] = personality

        # Assign 2-3 random talents
        num_talents = random.randint(2, 3)
        talents = random.sample(WUPJE_TALENTS, num_talents)
        wupje.values["talents"] = talents

    def get_relationship(self, name: str) -> Relationship:
        """Get a relationship by name"""
        return self.relationships.get(name)

    def modify_relationship(self, name: str, attribute: str, amount: int, reason: str = "") -> Dict[str, Any]:
        """Modify a relationship attribute"""
        if name in self.relationships:
            return self.relationships[name].modify(attribute, amount, reason)
        return {}

    def add_memory(self, name: str, memory: str, year: int):
        """Add a memory with a person"""
        if name in self.relationships:
            self.relationships[name].add_memory(memory, year)

    def get_relationship_summary(self, name: str) -> str:
        """Get summary of a specific relationship"""
        if name in self.relationships:
            return self.relationships[name].get_summary()
        return f"No relationship found with {name}"

    def get_all_relationships_summary(self) -> str:
        """Get summary of all relationships"""
        lines = []
        priority_order = ["Wupje", "Schatje", "Mirna", "Luc", "Rogier", "DSW Colleagues"]

        for name in priority_order:
            if name in self.relationships:
                lines.append(self.relationships[name].get_summary())
                lines.append("")

        return "\n".join(lines)

    def get_wupje_personality(self) -> Dict:
        """Get Wupje's personality"""
        wupje = self.relationships["Wupje"]
        return wupje.values.get("personality", {})

    def get_wupje_talents(self) -> List[str]:
        """Get Wupje's talents"""
        wupje = self.relationships["Wupje"]
        return wupje.values.get("talents", [])

    def check_critical_relationships(self) -> List[str]:
        """Check for critical relationship states"""
        warnings = []

        # Check Schatje
        schatje = self.relationships["Schatje"]
        if schatje.values["love"] < 40:
            warnings.append("⚠️  Your relationship with Schatje is in crisis!")
        if schatje.values["resentment"] > 60:
            warnings.append("⚠️  Schatje's resentment is building up!")

        # Check Wupje
        wupje = self.relationships["Wupje"]
        if wupje.values["trust"] < 40:
            warnings.append("⚠️  Wupje doesn't trust you much anymore!")
        if wupje.values["happiness"] < 40:
            warnings.append("⚠️  Wupje seems very unhappy!")
        if wupje.values["therapy_need"] > 60:
            warnings.append("⚠️  Wupje might benefit from therapy!")

        return warnings

    def calculate_favor_balance(self, name: str, favor: int):
        """Calculate favor balance (used for family members like Luc)"""
        if name in self.relationships:
            rel = self.relationships[name]
            if "favor_balance" in rel.values:
                rel.values["favor_balance"] += favor

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            name: rel.to_dict()
            for name, rel in self.relationships.items()
        }

    @classmethod
    def from_dict(cls, data: Dict):
        """Load from dictionary"""
        manager = cls.__new__(cls)
        manager.relationships = {
            name: Relationship.from_dict(rel_data)
            for name, rel_data in data.items()
        }
        return manager
