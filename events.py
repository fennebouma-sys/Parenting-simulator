"""
Event system with random events, timed events, and consequences
"""

import random
from typing import Dict, List, Any, Callable
from config import GAME_SETTINGS


class Event:
    def __init__(self,
                 event_id: str,
                 title: str,
                 description: str,
                 choices: List[Dict],
                 year_range: tuple = None,
                 conditions: Callable = None,
                 consequence_handler: Callable = None):
        """
        Initialize an event

        Args:
            event_id: Unique identifier
            title: Event title
            description: Event description
            choices: List of choice dicts with 'text', 'consequences', 'requirements'
            year_range: Tuple of (min_year, max_year) when event can occur
            conditions: Function that returns True if event can happen
            consequence_handler: Function to handle consequences
        """
        self.event_id = event_id
        self.title = title
        self.description = description
        self.choices = choices
        self.year_range = year_range
        self.conditions = conditions
        self.consequence_handler = consequence_handler


class EventManager:
    def __init__(self):
        """Initialize event manager"""
        self.events = []
        self.triggered_events = []  # Track which events have been triggered
        self.queued_events = []  # Events scheduled for specific years
        self.event_history = []

        # Initialize all events
        self._initialize_events()

    def _initialize_events(self):
        """Initialize all game events"""
        # This will be populated with tons of events
        # I'll create categories: baby years, toddler, school, teen, etc.
        pass

    def add_event(self, event: Event):
        """Add an event to the pool"""
        self.events.append(event)

    def queue_event(self, event: Event, year: int):
        """Queue an event for a specific year"""
        self.queued_events.append({"event": event, "year": year})

    def get_available_events(self, current_year: int, player, relationships) -> List[Event]:
        """Get events available for current year"""
        available = []

        # Check queued events
        for queued in self.queued_events:
            if queued["year"] == current_year:
                available.append(queued["event"])

        # Check random events
        for event in self.events:
            # Skip if already triggered (for one-time events)
            if event.event_id in self.triggered_events:
                continue

            # Check year range
            if event.year_range:
                min_year, max_year = event.year_range
                if not (min_year <= current_year <= max_year):
                    continue

            # Check conditions
            if event.conditions and not event.conditions(player, relationships, current_year):
                continue

            available.append(event)

        return available

    def trigger_random_event(self, current_year: int, player, relationships) -> Event:
        """Randomly trigger an event if conditions are met"""
        if random.random() > GAME_SETTINGS["random_event_frequency"]:
            return None

        available_events = self.get_available_events(current_year, player, relationships)
        if not available_events:
            return None

        event = random.choice(available_events)
        self.triggered_events.append(event.event_id)
        self.event_history.append({
            "event_id": event.event_id,
            "year": current_year,
            "title": event.title
        })

        return event

    def mark_triggered(self, event_id: str):
        """Mark an event as triggered"""
        if event_id not in self.triggered_events:
            self.triggered_events.append(event_id)

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "triggered_events": self.triggered_events,
            "queued_events": [
                {"event_id": q["event"]["event_id"], "year": q["year"]}
                for q in self.queued_events
            ],
            "event_history": self.event_history
        }

    @classmethod
    def from_dict(cls, data: Dict, events_list: List[Event]):
        """Load from dictionary"""
        manager = cls()
        manager.triggered_events = data["triggered_events"]
        manager.event_history = data["event_history"]

        # Reconstruct queued events
        for queued_data in data["queued_events"]:
            event_id = queued_data["event_id"]
            year = queued_data["year"]
            event = next((e for e in events_list if e.event_id == event_id), None)
            if event:
                manager.queued_events.append({"event": event, "year": year})

        return manager


# Event builder functions to create events more easily
def create_simple_event(event_id: str, title: str, description: str,
                       choices: List[Dict], year_range: tuple = None) -> Event:
    """Helper to create a simple event"""
    return Event(event_id, title, description, choices, year_range)


def create_conditional_event(event_id: str, title: str, description: str,
                            choices: List[Dict], year_range: tuple,
                            condition_func: Callable) -> Event:
    """Helper to create a conditional event"""
    return Event(event_id, title, description, choices, year_range, condition_func)


# Pre-built event categories
def create_baby_events() -> List[Event]:
    """Create events for baby years (0-2)"""
    events = []

    # First night home
    events.append(Event(
        event_id="baby_first_night",
        title="First Night Home",
        description="Wupje is crying non-stop. It's 3 AM and you both haven't slept in 24 hours. Schatje is exhausted.",
        choices=[
            {
                "text": "I'll take the night shift, you sleep",
                "consequences": {
                    "player": {"energy": -20, "happiness": -10},
                    "relationships": {"Schatje": {"love": 5, "trust": 3}}
                },
                "memory": "You took the first brutal night shift"
            },
            {
                "text": "Let's split it - I'll do first half",
                "consequences": {
                    "player": {"energy": -15, "happiness": -5},
                    "relationships": {"Schatje": {"love": 2}}
                },
                "memory": "You both struggled through the first night together"
            },
            {
                "text": "Can your mother help us?",
                "consequences": {
                    "player": {"energy": -5, "happiness": 5},
                    "relationships": {"Schatje": {"love": -3, "resentment": 2}, "Mirna": {"closeness": 5}}
                },
                "memory": "Mirna helped with the first night"
            }
        ],
        year_range=(0, 0)
    ))

    # Paternity leave decision
    events.append(Event(
        event_id="paternity_leave",
        title="Paternity Leave Decision",
        description="DSW offers you 6 weeks paternity leave. Your manager hints that taking it all might affect your project timeline.",
        choices=[
            {
                "text": "Take all 6 weeks - family first",
                "consequences": {
                    "player": {"happiness": 15, "work_performance": -10},
                    "relationships": {"Schatje": {"love": 10, "trust": 8}, "Wupje": {"bond": 5}, "DSW Colleagues": {"respect": -5}},
                    "skills": {"work_life_balance": 5}
                },
                "memory": "You took full paternity leave",
                "flags": ["took_full_leave"]
            },
            {
                "text": "Take 3 weeks - compromise",
                "consequences": {
                    "player": {"happiness": 5, "work_performance": -3},
                    "relationships": {"Schatje": {"love": 3}, "Wupje": {"bond": 2}}
                },
                "memory": "You took partial paternity leave",
                "flags": ["took_partial_leave"]
            },
            {
                "text": "Take 2 weeks - protect career",
                "consequences": {
                    "player": {"happiness": -5, "work_performance": 5},
                    "relationships": {"Schatje": {"love": -5, "resentment": 5}, "DSW Colleagues": {"respect": 5}},
                    "hidden": {"schatje_resentment": 5}
                },
                "memory": "You prioritized work over paternity leave",
                "flags": ["minimal_leave"]
            }
        ],
        year_range=(0, 0)
    ))

    return events


def create_toddler_events() -> List[Event]:
    """Create events for toddler years (2-4)"""
    events = []

    # First words
    events.append(Event(
        event_id="first_words",
        title="Wupje's First Word",
        description="Wupje is trying to say her first word! You've been teaching her different words.",
        choices=[
            {
                "text": "Keep encouraging 'papa'",
                "consequences": {
                    "player": {"happiness": 10},
                    "relationships": {"Wupje": {"bond": 3}, "Schatje": {"love": -1}}
                },
                "memory": "Wupje's first word was 'papa'"
            },
            {
                "text": "Encourage whatever comes naturally",
                "consequences": {
                    "player": {"happiness": 8},
                    "relationships": {"Wupje": {"bond": 2}}
                },
                "memory": "You let Wupje develop speech naturally"
            }
        ],
        year_range=(1, 2)
    ))

    return events


def create_school_events() -> List[Event]:
    """Create events for school years (5-11)"""
    events = []

    # First day of school
    events.append(Event(
        event_id="first_day_school",
        title="First Day of School",
        description="Wupje is starting primary school. She seems nervous but excited. Do you take time off work to bring her?",
        choices=[
            {
                "text": "Take the morning off - this is huge!",
                "consequences": {
                    "player": {"happiness": 10, "work_performance": -5},
                    "relationships": {"Wupje": {"bond": 5, "trust": 3}, "Schatje": {"love": 3}},
                    "memory": "You were there for Wupje's first day of school"
                },
                "memory": "Papa brought me to my first day"
            },
            {
                "text": "Schatje can handle it, I have meetings",
                "consequences": {
                    "player": {"happiness": -5, "work_performance": 5},
                    "relationships": {"Wupje": {"bond": -3, "trust": -2}, "Schatje": {"love": -5, "resentment": 5}},
                    "hidden": {"schatje_resentment": 5, "trust_debt": 5}
                },
                "memory": "You missed Wupje's first day of school"
            }
        ],
        year_range=(5, 5)
    ))

    return events


def create_thomas_specific_events() -> List[Event]:
    """Create events specific to Thomas's life"""
    events = []

    # Concert with or without family
    events.append(Event(
        event_id="king_gizzard_concert",
        title="King Gizzard Concert",
        description="King Gizzard is playing in Rotterdam! You've been dying to see them. Wupje is 8 and might enjoy it too, or you could go with friends.",
        choices=[
            {
                "text": "Take Wupje - share your passion!",
                "consequences": {
                    "player": {"happiness": 15, "energy": -25, "money": -15},
                    "relationships": {"Wupje": {"bond": 8, "happiness": 10}},
                    "memory": "You took Wupje to her first King Gizzard concert"
                },
                "memory": "Papa took me to see King Gizzard!",
                "flags": ["concert_with_wupje"]
            },
            {
                "text": "Go with Schatje - date night",
                "consequences": {
                    "player": {"happiness": 12, "energy": -25, "money": -30},
                    "relationships": {"Schatje": {"love": 8}},
                    "memory": "You and Schatje saw King Gizzard together"
                }
            },
            {
                "text": "Go with friends from EFR",
                "consequences": {
                    "player": {"happiness": 10, "energy": -25, "money": -15},
                    "relationships": {"Rogier": {"closeness": 5}},
                    "memory": "Concert with the old EFR crew"
                }
            },
            {
                "text": "Skip it - save money and spend time with family",
                "consequences": {
                    "player": {"happiness": -10, "money": 5},
                    "relationships": {"Wupje": {"bond": 2}, "Schatje": {"love": 3}},
                    "hidden": {"thomas_depression": 3}
                }
            }
        ],
        year_range=(8, 12),
        conditions=lambda p, r, y: p.stats["money"] >= 15
    ))

    # Best Kept Secret festival
    events.append(Event(
        event_id="best_kept_secret",
        title="Best Kept Secret Weekend",
        description="Best Kept Secret lineup is incredible this year. It's a weekend festival. What do you do?",
        choices=[
            {
                "text": "Take the whole family - make it special!",
                "consequences": {
                    "player": {"happiness": 20, "energy": -40, "money": -60},
                    "relationships": {"Wupje": {"bond": 10, "happiness": 12}, "Schatje": {"love": 10}},
                    "memory": "Family weekend at Best Kept Secret"
                },
                "requirements": {"money": 60},
                "flags": ["festival_family"]
            },
            {
                "text": "Go with Schatje, Mirna watches Wupje",
                "consequences": {
                    "player": {"happiness": 15, "energy": -40, "money": -45},
                    "relationships": {"Schatje": {"love": 8}, "Wupje": {"bond": -2}, "Mirna": {"closeness": 3}},
                    "memory": "Festival weekend with Schatje"
                },
                "requirements": {"money": 45}
            },
            {
                "text": "Just go Sunday - compromise",
                "consequences": {
                    "player": {"happiness": 8, "energy": -25, "money": -20},
                    "relationships": {"Schatje": {"love": 2}},
                    "memory": "Sunday at Best Kept Secret"
                },
                "requirements": {"money": 20}
            },
            {
                "text": "Skip it this year",
                "consequences": {
                    "player": {"happiness": -15},
                    "hidden": {"thomas_depression": 5}
                }
            }
        ],
        year_range=(6, 16),
        conditions=lambda p, r, y: y % 2 == 0  # Every other year
    ))

    # Zaalvoetbal tournament final
    events.append(Event(
        event_id="zaalvoetbal_tournament",
        title="Zaalvoetbal Tournament Final",
        description="Your zaalvoetbal team made it to the finals! It's the same day as Wupje's school musical where she has a small role.",
        choices=[
            {
                "text": "Skip tournament - Wupje comes first",
                "consequences": {
                    "player": {"happiness": -5, "energy": -15},
                    "relationships": {"Wupje": {"bond": 8, "trust": 5, "happiness": 10}},
                    "memory": "You missed your tournament for Wupje's musical"
                },
                "memory": "Papa came to my musical!"
            },
            {
                "text": "Play tournament, promise to make it up",
                "consequences": {
                    "player": {"happiness": 5, "energy": -20},
                    "relationships": {"Wupje": {"bond": -5, "trust": -8, "happiness": -10}},
                    "hidden": {"trust_debt": 10}
                },
                "memory": "You chose zaalvoetbal over Wupje"
            },
            {
                "text": "Play first half, rush to musical",
                "consequences": {
                    "player": {"happiness": -3, "energy": -30},
                    "relationships": {"Wupje": {"bond": 2, "trust": 1}},
                    "memory": "You tried to do both but arrived sweaty and late"
                }
            }
        ],
        year_range=(7, 12)
    ))

    return events
