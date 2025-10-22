"""
Game configuration and character profiles
"""

# Thomas's profile (default player)
THOMAS_PROFILE = {
    "name": "Thomas",
    "age": 27,
    "location": "Blijdorp",
    "job": "AI Specialist",
    "employer": "DSW Zorgverzekeraar",
    "hobbies": ["zaalvoetbal", "concerts", "festivals", "podcasts"],
    "favorite_bands": ["King Gizzard", "Queens of the Stone Age", "Radiohead"],
    "favorite_festivals": ["Best Kept Secret", "Pohoda"],
    "favorite_podcasts": ["The Rest is Politics"],
    "personality_traits": ["loves trying new things", "enjoys doing laundry", "concert enthusiast"],
    "partner": "Schatje",
    "family": {
        "mother": "Mirna",
        "brother": "Luc"
    },
    "friends": {
        "Rogier": {"relationship": "former roommate, EFR board friend", "closeness": 80}
    },
    "background": "Did board at EFR, still has good friends from there. Lived with Rogier a few years ago."
}

# Initial stats
INITIAL_STATS = {
    "energy": 100,
    "happiness": 75,
    "money": 50,
    "health": 90,
    "work_performance": 70,
    "patience": 60,
    "communication": 65,
    "work_life_balance": 50
}

# Relationship initial values
INITIAL_RELATIONSHIPS = {
    "Schatje": {
        "love": 85,
        "trust": 80,
        "resentment": 0,
        "memories": []
    },
    "Wupje": {
        "bond": 100,  # Starts max with newborn
        "trust": 100,
        "happiness": 90,
        "independence": 0,
        "therapy_need": 0,
        "personality": None,  # Will be randomly assigned
        "talents": [],  # Will be randomly assigned
        "memories": []
    },
    "Mirna": {
        "closeness": 75,
        "trust": 85,
        "memories": []
    },
    "Luc": {
        "closeness": 70,
        "favor_balance": 0,  # Tracks if you help each other
        "memories": []
    },
    "Rogier": {
        "closeness": 80,
        "contact_frequency": 60,
        "memories": []
    },
    "DSW Colleagues": {
        "respect": 70,
        "trust": 65,
        "memories": []
    }
}

# Hidden variables
HIDDEN_STATS = {
    "thomas_depression": 0,
    "thomas_burnout": 0,
    "schatje_resentment": 0,
    "wupje_anxiety": 0,
    "trust_debt": 0,
    "parenting_style": "balanced"  # Can be: strict, lenient, balanced, distant, friend
}

# Game settings
GAME_SETTINGS = {
    "starting_year": 0,  # Wupje's age
    "ending_year": 18,
    "show_stat_changes": True,
    "hard_mode": False,  # No preview of consequences
    "checkpoint_years": [5, 10, 15],
    "energy_cost_multiplier": 1.0,
    "random_event_frequency": 0.3  # 30% chance per decision point
}

# Wupje personality types (randomly assigned at birth)
WUPJE_PERSONALITIES = [
    {"type": "Shy & Thoughtful", "traits": ["introverted", "creative", "sensitive"]},
    {"type": "Outgoing & Energetic", "traits": ["extroverted", "athletic", "social"]},
    {"type": "Curious & Academic", "traits": ["studious", "analytical", "perfectionist"]},
    {"type": "Rebellious & Independent", "traits": ["strong-willed", "creative", "challenging"]},
    {"type": "Balanced & Adaptable", "traits": ["flexible", "friendly", "stable"]}
]

# Possible talents (2-3 randomly assigned)
WUPJE_TALENTS = [
    "football", "art", "music", "mathematics", "languages",
    "dancing", "writing", "science", "cooking", "technology"
]

# Achievement definitions
ACHIEVEMENTS = {
    "perfect_attendance": {"name": "Never Missed a Moment", "desc": "Attended all school events", "points": 100},
    "work_life_master": {"name": "Balance Master", "desc": "Maintained work-life balance above 70", "points": 75},
    "concert_buddy": {"name": "Concert Buddy", "desc": "Took Wupje to 5+ concerts", "points": 50},
    "patience_saint": {"name": "Patience of a Saint", "desc": "Never lost temper with Wupje", "points": 100},
    "divorce_avoided": {"name": "Together Forever", "desc": "Relationship with Schatje stayed above 60", "points": 80},
    "independence_king": {"name": "Independence King", "desc": "Raised Wupje to be highly independent", "points": 60},
    "best_friend_dad": {"name": "Best Friend Dad", "desc": "Wupje's trust stayed above 85", "points": 90},
    "provider": {"name": "The Provider", "desc": "Money never dropped below 40", "points": 50},
    "festival_family": {"name": "Festival Family", "desc": "Attended 3+ festivals with family", "points": 60}
}

# Ending conditions
ENDING_THRESHOLDS = {
    "perfect_dad": {
        "requirements": {"wupje_trust": 90, "wupje_happiness": 85, "schatje_love": 80, "work_life_balance": 70},
        "description": "You managed to be an amazing father, partner, and professional. Wupje grows up healthy, happy, and close to you."
    },
    "best_friend_dad": {
        "requirements": {"wupje_trust": 85, "wupje_happiness": 80, "schatje_love": 60},
        "description": "Wupje sees you as her best friend. You're the first person she calls with good or bad news."
    },
    "provider_but_distant": {
        "requirements": {"money": 70, "wupje_trust": 40, "work_performance": 80},
        "description": "You provided well financially, but Wupje barely knows you. She's polite but distant."
    },
    "divorced_but_present": {
        "requirements": {"schatje_love": 30, "wupje_trust": 65},
        "description": "You and Schatje separated, but you remained an active, loving father. Wupje respects you for staying present."
    },
    "estranged": {
        "requirements": {"wupje_trust": 25},
        "description": "Wupje moved out at 18 and rarely contacts you. The relationship is broken and may never heal."
    },
    "burnout": {
        "requirements": {"thomas_burnout": 80},
        "description": "You burned out from trying to do everything. You're seeking therapy and rebuilding your life."
    }
}

# Cost constants
COSTS = {
    "concert_ticket": 15,
    "festival_weekend": 30,
    "birthday_party_small": 10,
    "birthday_party_big": 25,
    "school_trip": 20,
    "school_trip_abroad": 50,
    "therapy_session": 15,
    "sports_equipment": 10,
    "hobby_classes": 12,
    "car_repair": 35,
    "new_laptop": 40,
    "vacation_weekend": 25,
    "vacation_week": 60
}

# Energy costs
ENERGY_COSTS = {
    "work_normal": 30,
    "work_overtime": 50,
    "concert": 25,
    "festival": 40,
    "zaalvoetbal": 20,
    "school_event": 15,
    "quality_time": 20,
    "household_chores": 10,
    "podcast_relax": -10,  # Restores energy
    "sleep_full": -50  # Restores energy
}
