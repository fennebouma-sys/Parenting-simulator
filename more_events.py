"""
Additional comprehensive events for more variety and replayability
"""

from events import Event


def create_financial_events():
    """Financial pressure and money events"""
    events = []

    # Car breaks down
    events.append(Event(
        event_id="car_breakdown",
        title="Car Breakdown",
        description="Your car broke down and needs €1500 in repairs. It's the same week as Wupje's birthday. You have some savings but not enough for both.",
        choices=[
            {
                "text": "Fix the car - use bike/bus temporarily for birthday stuff",
                "consequences": {
                    "player": {"money": -35, "energy": -10, "happiness": -5},
                    "relationships": {"Wupje": {"happiness": -10}},
                    "memory": "You chose car repairs over Wupje's birthday party"
                }
            },
            {
                "text": "Skip repairs - throw Wupje an amazing party",
                "consequences": {
                    "player": {"money": -25, "happiness": -10, "energy": -15},
                    "relationships": {"Wupje": {"happiness": 15, "bond": 8}},
                    "memory": "You put off car repairs for Wupje's birthday"
                }
            },
            {
                "text": "Ask Mirna for help",
                "consequences": {
                    "player": {"happiness": -5, "money": 10},
                    "relationships": {"Mirna": {"closeness": 5}, "Wupje": {"happiness": 5}},
                    "memory": "Mirna helped out with car repairs"
                }
            },
            {
                "text": "Small party, partial repairs - compromise",
                "consequences": {
                    "player": {"money": -30, "energy": -20, "happiness": -10},
                    "relationships": {"Wupje": {"happiness": 2}},
                    "memory": "You tried to juggle everything"
                }
            }
        ],
        year_range=(6, 14),
        conditions=lambda p, r, y: p.stats["money"] < 60
    ))

    # Unexpected windfall
    events.append(Event(
        event_id="tax_return",
        title="Unexpected Tax Return",
        description="You get a larger tax return than expected - €2000! What do you do with it?",
        choices=[
            {
                "text": "Save it for emergencies",
                "consequences": {
                    "player": {"money": 30, "happiness": 5},
                    "relationships": {"Schatje": {"love": 5, "trust": 5}},
                    "memory": "You saved the tax windfall"
                }
            },
            {
                "text": "Family vacation to Spain!",
                "consequences": {
                    "player": {"happiness": 20, "energy": -30},
                    "relationships": {"Schatje": {"love": 15}, "Wupje": {"happiness": 20, "bond": 10}},
                    "memory": "Amazing family vacation to Spain"
                }
            },
            {
                "text": "New AI equipment you've been wanting",
                "consequences": {
                    "player": {"happiness": 25, "work_performance": 10},
                    "relationships": {"Schatje": {"love": -5, "resentment": 3}},
                    "memory": "You bought that AI equipment"
                }
            },
            {
                "text": "Split it - some fun, some savings",
                "consequences": {
                    "player": {"money": 15, "happiness": 12},
                    "relationships": {"Schatje": {"love": 3}, "Wupje": {"happiness": 8}},
                    "memory": "You balanced the windfall wisely"
                }
            }
        ],
        year_range=(3, 15)
    ))

    # School trip abroad
    events.append(Event(
        event_id="school_trip_paris",
        title="School Trip to Paris",
        description="Wupje's school is organizing a trip to Paris. It costs €750 and she desperately wants to go. All her friends are going.",
        choices=[
            {
                "text": "Of course! This is educational",
                "consequences": {
                    "player": {"money": -50, "happiness": 5},
                    "relationships": {"Wupje": {"happiness": 20, "trust": 5, "bond": 5}},
                    "memory": "Wupje went to Paris with her school"
                },
                "requirements": {"money": 50}
            },
            {
                "text": "Too expensive - maybe next time",
                "consequences": {
                    "player": {"happiness": -10},
                    "relationships": {"Wupje": {"happiness": -25, "trust": -10, "bond": -8}},
                    "hidden": {"wupje_anxiety": 5},
                    "memory": "You couldn't afford the Paris trip"
                }
            },
            {
                "text": "She can go if she helps pay - get a job",
                "consequences": {
                    "player": {"money": -30, "happiness": 0},
                    "relationships": {"Wupje": {"happiness": -5, "independence": 10}},
                    "memory": "Wupje earned part of her Paris trip money"
                },
                "requirements": {"money": 30}
            }
        ],
        year_range=(13, 15)
    ))

    return events


def create_health_events():
    """Health and wellness events"""
    events = []

    # Burnout warning
    events.append(Event(
        event_id="burnout_warning",
        title="You're Exhausted",
        description="You've been running on empty for months. Headaches, insomnia, irritability. Schatje is worried. Your doctor suggests taking time off.",
        choices=[
            {
                "text": "Take a week off work - mental health break",
                "consequences": {
                    "player": {"energy": 30, "happiness": 15, "work_performance": -5, "health": 15},
                    "relationships": {"Schatje": {"love": 10}, "Wupje": {"bond": 8}},
                    "hidden": {"thomas_burnout": -20, "thomas_depression": -10},
                    "memory": "You took time off to recover"
                },
                "flags": ["took_mental_health_break"]
            },
            {
                "text": "Push through - I can handle it",
                "consequences": {
                    "player": {"energy": -15, "happiness": -15, "health": -15},
                    "hidden": {"thomas_burnout": 20, "thomas_depression": 10},
                    "memory": "You ignored burnout warning signs"
                }
            },
            {
                "text": "Reduce hours at DSW - long-term solution",
                "consequences": {
                    "player": {"energy": 15, "happiness": 10, "money": -10, "work_performance": -10},
                    "relationships": {"Schatje": {"love": 8}},
                    "skills": {"work_life_balance": 15},
                    "hidden": {"thomas_burnout": -15},
                    "memory": "You chose health over career growth"
                }
            }
        ],
        year_range=(8, 16),
        conditions=lambda p, r, y: p.hidden_stats["thomas_burnout"] > 50 or p.stats["energy"] < 30
    ))

    # Wupje gets sick
    events.append(Event(
        event_id="wupje_hospital",
        title="Wupje in Hospital",
        description="Wupje has appendicitis and needs emergency surgery. She's scared. You're in the middle of a critical work presentation.",
        choices=[
            {
                "text": "Drop everything - rush to hospital",
                "consequences": {
                    "player": {"happiness": -10, "energy": -25, "work_performance": -15},
                    "relationships": {"Wupje": {"trust": 15, "bond": 12}, "DSW Colleagues": {"respect": -10}},
                    "memory": "You were there when Wupje needed surgery"
                },
                "wupje_memory": "Papa dropped everything when I was in hospital"
            },
            {
                "text": "Finish presentation first (30 min) then go",
                "consequences": {
                    "player": {"happiness": -15, "energy": -20, "work_performance": 5},
                    "relationships": {"Wupje": {"trust": -8, "bond": -5}, "Schatje": {"love": -10, "resentment": 10}},
                    "hidden": {"trust_debt": 10},
                    "memory": "You finished your presentation before going to Wupje"
                }
            }
        ],
        year_range=(8, 14)
    ))

    # Mental health for Thomas
    events.append(Event(
        event_id="thomas_depression",
        title="Feeling Lost",
        description="You've been feeling empty lately. Nothing brings joy anymore. Even concerts feel hollow. Schatje suggests therapy.",
        choices=[
            {
                "text": "Start therapy - address it properly",
                "consequences": {
                    "player": {"happiness": 5, "money": -15, "energy": -10},
                    "relationships": {"Schatje": {"love": 10, "trust": 8}},
                    "hidden": {"thomas_depression": -25},
                    "memory": "You started therapy for depression"
                },
                "requirements": {"money": 15},
                "flags": ["in_therapy"]
            },
            {
                "text": "I'll handle it myself - exercise and podcasts",
                "consequences": {
                    "player": {"happiness": -5, "energy": -15},
                    "hidden": {"thomas_depression": 5},
                    "memory": "You tried to self-manage depression"
                }
            },
            {
                "text": "I'm fine - just tired",
                "consequences": {
                    "player": {"happiness": -15},
                    "relationships": {"Schatje": {"love": -10}},
                    "hidden": {"thomas_depression": 15},
                    "memory": "You denied your depression"
                }
            }
        ],
        year_range=(10, 17),
        conditions=lambda p, r, y: p.hidden_stats["thomas_depression"] > 40
    ))

    return events


def create_social_events():
    """Social and friendship events"""
    events = []

    # Rogier moving away
    events.append(Event(
        event_id="rogier_moving",
        title="Rogier is Moving to Amsterdam",
        description="Your old roommate and EFR friend Rogier is moving to Amsterdam for work. He wants to have a proper goodbye weekend.",
        choices=[
            {
                "text": "Guys' weekend - like old times!",
                "consequences": {
                    "player": {"happiness": 20, "energy": -30, "money": -15},
                    "relationships": {"Rogier": {"closeness": 15}, "Schatje": {"love": -5}, "Wupje": {"bond": -3}},
                    "memory": "Epic goodbye weekend with Rogier"
                }
            },
            {
                "text": "Dinner with families - involve everyone",
                "consequences": {
                    "player": {"happiness": 10, "energy": -15, "money": -20},
                    "relationships": {"Rogier": {"closeness": 8}, "Schatje": {"love": 5}, "Wupje": {"happiness": 5}},
                    "memory": "Family goodbye for Rogier"
                }
            },
            {
                "text": "Can't make it - family commitments",
                "consequences": {
                    "player": {"happiness": -10},
                    "relationships": {"Rogier": {"closeness": -15}, "Schatje": {"love": 3}},
                    "memory": "You missed Rogier's goodbye"
                }
            }
        ],
        year_range=(5, 12)
    ))

    # EFR reunion
    events.append(Event(
        event_id="efr_reunion",
        title="EFR Board Reunion",
        description="Your old EFR board is having a 10-year reunion. Everyone's coming from all over. It's the same weekend as Wupje's important football match.",
        choices=[
            {
                "text": "Go to reunion - reconnect with old friends",
                "consequences": {
                    "player": {"happiness": 15, "energy": -25, "money": -15},
                    "relationships": {"Rogier": {"closeness": 10}, "Wupje": {"trust": -10, "happiness": -15}},
                    "hidden": {"trust_debt": 10},
                    "memory": "You chose EFR reunion over Wupje's match"
                }
            },
            {
                "text": "Wupje's match - friends will understand",
                "consequences": {
                    "player": {"happiness": -5, "energy": -15},
                    "relationships": {"Wupje": {"trust": 10, "bond": 10, "happiness": 15}, "Rogier": {"closeness": -5}},
                    "memory": "You chose Wupje's match over EFR reunion"
                },
                "wupje_memory": "Papa came to my important match"
            },
            {
                "text": "Match in morning, reunion at night - do both",
                "consequences": {
                    "player": {"happiness": 5, "energy": -40, "money": -15},
                    "relationships": {"Wupje": {"bond": 5}, "Rogier": {"closeness": 5}},
                    "hidden": {"thomas_burnout": 10},
                    "memory": "You exhausted yourself doing both"
                }
            }
        ],
        year_range=(10, 13),
        conditions=lambda p, r, y: "football" in r.get_wupje_talents()
    ))

    # New friends vs old friends
    events.append(Event(
        event_id="friend_balance",
        title="DSW Team Building Weekend",
        description="DSW is organizing a team building weekend. Good for career, and you like your colleagues. But you promised Luc you'd help him move this weekend.",
        choices=[
            {
                "text": "Team building - career matters",
                "consequences": {
                    "player": {"happiness": 10, "work_performance": 10, "energy": -20},
                    "relationships": {"DSW Colleagues": {"respect": 10}, "Luc": {"closeness": -10, "favor_balance": -1}},
                    "memory": "You chose work over helping Luc"
                }
            },
            {
                "text": "Help Luc - family first",
                "consequences": {
                    "player": {"happiness": 5, "energy": -25, "work_performance": -5},
                    "relationships": {"Luc": {"closeness": 15, "favor_balance": 1}, "DSW Colleagues": {"respect": -5}},
                    "memory": "You helped Luc move"
                }
            }
        ],
        year_range=(6, 12)
    ))

    return events


def create_learning_moments():
    """Teaching and learning moment events"""
    events = []

    # Homework help
    events.append(Event(
        event_id="difficult_homework",
        title="Wupje's Difficult Math Homework",
        description="Wupje is struggling with math homework and frustrated to tears. You're exhausted from work but she really needs help.",
        choices=[
            {
                "text": "Sit down and help her patiently",
                "consequences": {
                    "player": {"energy": -20, "happiness": 5},
                    "relationships": {"Wupje": {"bond": 8, "trust": 5, "happiness": 10}},
                    "skills": {"patience": 5, "teaching": 5},
                    "memory": "You helped Wupje with her homework"
                }
            },
            {
                "text": "'Figure it out yourself' - builds independence",
                "consequences": {
                    "player": {"energy": 0, "happiness": -5},
                    "relationships": {"Wupje": {"trust": -5, "happiness": -10, "independence": 5}},
                    "memory": "You made Wupje solve problems herself"
                }
            },
            {
                "text": "Ask Schatje to help - you're too tired",
                "consequences": {
                    "player": {"energy": 0, "happiness": -3},
                    "relationships": {"Wupje": {"bond": -3}, "Schatje": {"resentment": 3}},
                    "memory": "Schatje helped with Wupje's homework"
                }
            },
            {
                "text": "Get a tutor - proper support",
                "consequences": {
                    "player": {"money": -12, "happiness": 5},
                    "relationships": {"Wupje": {"happiness": 5}},
                    "memory": "You got Wupje a tutor"
                },
                "requirements": {"money": 12}
            }
        ],
        year_range=(7, 13),
        conditions=lambda p, r, y: "mathematics" in r.get_wupje_talents() or "studious" in r.get_wupje_personality().get("traits", [])
    ))

    # Tech teaching
    events.append(Event(
        event_id="teach_coding",
        title="Wupje Wants to Learn Coding",
        description="Wupje (age 12) saw you working on AI code and wants to learn programming. This could be amazing bonding time.",
        choices=[
            {
                "text": "Teach her yourself - weekly coding sessions",
                "consequences": {
                    "player": {"happiness": 20, "energy": -15},
                    "relationships": {"Wupje": {"bond": 15, "happiness": 15}},
                    "skills": {"teaching": 10},
                    "memory": "You taught Wupje to code"
                },
                "flags": ["coding_together"]
            },
            {
                "text": "Sign her up for coding camp",
                "consequences": {
                    "player": {"money": -15, "happiness": 5},
                    "relationships": {"Wupje": {"happiness": 10, "independence": 5}},
                    "memory": "Wupje went to coding camp"
                },
                "requirements": {"money": 15}
            },
            {
                "text": "'Maybe when you're older'",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"bond": -5, "happiness": -10}},
                    "memory": "You dismissed Wupje's interest in coding"
                }
            }
        ],
        year_range=(11, 13),
        conditions=lambda p, r, y: "technology" in r.get_wupje_talents() or "analytical" in r.get_wupje_personality().get("traits", [])
    ))

    # Music interest
    events.append(Event(
        event_id="music_lessons",
        title="Wupje Wants Guitar Lessons",
        description="Wupje wants to learn guitar. She's been air-guitaring to your Queens of the Stone Age records.",
        choices=[
            {
                "text": "Get her lessons and a guitar",
                "consequences": {
                    "player": {"money": -20, "happiness": 10},
                    "relationships": {"Wupje": {"happiness": 20, "bond": 10}},
                    "memory": "You supported Wupje's music passion"
                },
                "requirements": {"money": 20},
                "flags": ["music_together"]
            },
            {
                "text": "Teach her yourself - bonding time",
                "consequences": {
                    "player": {"happiness": 15, "energy": -20, "money": -10},
                    "relationships": {"Wupje": {"bond": 15, "happiness": 18}},
                    "memory": "You taught Wupje guitar"
                },
                "requirements": {"money": 10}
            },
            {
                "text": "Too expensive right now",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"happiness": -15, "bond": -5}},
                    "memory": "You couldn't afford guitar lessons"
                }
            }
        ],
        year_range=(9, 13),
        conditions=lambda p, r, y: "music" in r.get_wupje_talents()
    ))

    return events


# Export all new events
def create_additional_events():
    """Combine all additional events"""
    all_events = []
    all_events.extend(create_financial_events())
    all_events.extend(create_health_events())
    all_events.extend(create_social_events())
    all_events.extend(create_learning_moments())
    return all_events
