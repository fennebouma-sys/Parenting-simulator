"""
Comprehensive database of all game events
"""

from events import Event, create_baby_events, create_toddler_events, create_school_events, create_thomas_specific_events


def create_all_events():
    """Create and return all game events"""
    all_events = []

    # Add base events
    all_events.extend(create_baby_events())
    all_events.extend(create_toddler_events())
    all_events.extend(create_school_events())
    all_events.extend(create_thomas_specific_events())

    # Add more comprehensive events below
    all_events.extend(create_teen_events())
    all_events.extend(create_crisis_events())
    all_events.extend(create_work_events())
    all_events.extend(create_family_events())
    all_events.extend(create_hobby_events())
    all_events.extend(create_moral_dilemma_events())

    return all_events


def create_teen_events():
    """Events for teenage years (13-17)"""
    events = []

    # Rebellion phase
    events.append(Event(
        event_id="first_rebellion",
        title="Wupje's First Big Rebellion",
        description="Wupje comes home 2 hours after curfew, smelling of alcohol. This is the first time she's broken your trust like this.",
        choices=[
            {
                "text": "Ground her for a month - strict consequences",
                "consequences": {
                    "player": {"patience": -10, "happiness": -5},
                    "relationships": {"Wupje": {"trust": -10, "happiness": -15, "independence": 5}},
                    "hidden": {"parenting_style": "strict"}
                },
                "memory": "You punished Wupje harshly for breaking curfew"
            },
            {
                "text": "Have a calm conversation about why this worries you",
                "consequences": {
                    "player": {"patience": 5, "happiness": -3},
                    "relationships": {"Wupje": {"trust": 5, "bond": 3}},
                    "skills": {"communication": 5}
                },
                "requirements": {"communication": 60},
                "memory": "You handled Wupje's rebellion with understanding"
            },
            {
                "text": "Let it slide - she's just being a teenager",
                "consequences": {
                    "player": {"happiness": 5},
                    "relationships": {"Wupje": {"trust": 2, "independence": 10}, "Schatje": {"love": -5}},
                    "hidden": {"parenting_style": "lenient"}
                },
                "memory": "You were lenient about Wupje's curfew breaking"
            },
            {
                "text": "Call Schatje immediately and yell at Wupje together",
                "consequences": {
                    "player": {"patience": -15, "happiness": -10},
                    "relationships": {"Wupje": {"trust": -15, "bond": -10, "happiness": -20}, "Schatje": {"love": 2}},
                    "hidden": {"wupje_therapy_need": 10}
                },
                "memory": "You lost your temper when Wupje broke curfew"
            }
        ],
        year_range=(13, 16)
    ))

    # Wants to quit activity
    events.append(Event(
        event_id="quit_football",
        title="Wupje Wants to Quit Football",
        description="Wupje has been playing football for 5 years. You've invested time and money. Now she wants to quit to focus on music instead.",
        choices=[
            {
                "text": "Let her quit - support her new passion",
                "consequences": {
                    "player": {"happiness": -5, "money": 5},
                    "relationships": {"Wupje": {"trust": 8, "happiness": 10, "bond": 5}},
                    "memory": "You supported Wupje's decision to switch from football to music"
                },
                "wupje_memory": "Papa let me follow my heart"
            },
            {
                "text": "Make her finish the season - you don't quit commitments",
                "consequences": {
                    "player": {"happiness": 5},
                    "relationships": {"Wupje": {"trust": -3, "happiness": -8}},
                    "memory": "You made Wupje honor her football commitment"
                }
            },
            {
                "text": "She can do both - no quitting",
                "consequences": {
                    "player": {"happiness": 10},
                    "relationships": {"Wupje": {"trust": -10, "happiness": -15, "bond": -5}},
                    "hidden": {"wupje_anxiety": 10}
                },
                "memory": "You refused to let Wupje quit football"
            }
        ],
        year_range=(10, 14),
        conditions=lambda p, r, y: "football" in r.get_wupje_talents()
    ))

    # First heartbreak
    events.append(Event(
        event_id="first_heartbreak",
        title="First Heartbreak",
        description="Wupje's first relationship just ended. She's devastated and hasn't left her room in two days. You can hear her crying.",
        choices=[
            {
                "text": "Give her space - she'll come to you when ready",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"happiness": -5, "independence": 5}}
                },
                "memory": "You gave Wupje space during her first heartbreak"
            },
            {
                "text": "Force the door and comfort her",
                "consequences": {
                    "player": {"happiness": 5},
                    "relationships": {"Wupje": {"bond": 8, "trust": 5, "happiness": 5, "independence": -3}},
                    "memory": "You were there for Wupje's first heartbreak"
                },
                "wupje_memory": "Papa held me when my heart broke"
            },
            {
                "text": "Take her to see King Gizzard - distraction therapy",
                "consequences": {
                    "player": {"happiness": 10, "energy": -25, "money": -15},
                    "relationships": {"Wupje": {"bond": 10, "happiness": 8}},
                    "memory": "Concert therapy for Wupje's heartbreak"
                },
                "requirements": {"money": 15},
                "wupje_memory": "Papa took me to a concert when I was heartbroken"
            }
        ],
        year_range=(14, 17)
    ))

    return events


def create_crisis_events():
    """Major crisis events that can happen"""
    events = []

    # Job loss threat
    events.append(Event(
        event_id="dsw_restructure",
        title="DSW Restructuring",
        description="DSW is restructuring. Your department might be affected. You could take a severance package or fight for your role. Mortgage payments loom.",
        choices=[
            {
                "text": "Fight for your position - family needs stability",
                "consequences": {
                    "player": {"energy": -20, "happiness": -10, "work_performance": 10},
                    "relationships": {"Schatje": {"trust": 5}, "DSW Colleagues": {"respect": 5}}
                },
                "memory": "You fought to keep your job at DSW"
            },
            {
                "text": "Take severance and look for better opportunities",
                "consequences": {
                    "player": {"happiness": -15, "money": 20, "energy": -10},
                    "relationships": {"Schatje": {"love": -10, "trust": -5}, "Wupje": {"happiness": -5}}
                },
                "memory": "You took a risk and left DSW"
            },
            {
                "text": "Accept demotion to stay safe",
                "consequences": {
                    "player": {"happiness": -20, "work_performance": -15, "money": -10},
                    "hidden": {"thomas_depression": 15}
                },
                "memory": "You accepted a demotion to protect your family"
            }
        ],
        year_range=(5, 15),
        conditions=lambda p, r, y: p.stats["work_performance"] < 75
    ))

    # Schatje wants to separate
    events.append(Event(
        event_id="separation_crisis",
        title="Schatje Wants to Talk",
        description="Schatje sits you down. 'I feel like I'm raising Wupje alone. I love you, but I can't keep doing this.' The divorce word hasn't been said yet, but it's hanging there.",
        choices=[
            {
                "text": "Promise to change and really mean it - take immediate action",
                "consequences": {
                    "player": {"happiness": -10, "work_performance": -10},
                    "relationships": {"Schatje": {"love": 10, "trust": 5, "resentment": -15}, "Wupje": {"bond": 5}},
                    "skills": {"work_life_balance": 10},
                    "memory": "You fought for your marriage"
                },
                "flags": ["relationship_recovery"]
            },
            {
                "text": "Suggest couples therapy",
                "consequences": {
                    "player": {"happiness": -5, "money": -10},
                    "relationships": {"Schatje": {"love": 5, "trust": 8, "resentment": -10}},
                    "memory": "You and Schatje started therapy"
                },
                "requirements": {"money": 25}
            },
            {
                "text": "Get defensive - you work hard for this family!",
                "consequences": {
                    "player": {"happiness": -15},
                    "relationships": {"Schatje": {"love": -20, "trust": -15, "resentment": 20}, "Wupje": {"happiness": -10}},
                    "flags": ["separation_path"]
                },
                "memory": "You got defensive when Schatje needed you to listen"
            },
            {
                "text": "Maybe she's right - agree to separation",
                "consequences": {
                    "player": {"happiness": -20, "energy": -20},
                    "relationships": {"Schatje": {"love": -30}, "Wupje": {"happiness": -20, "trust": -10}},
                    "flags": ["separated"]
                },
                "memory": "You and Schatje separated"
            }
        ],
        year_range=(8, 16),
        conditions=lambda p, r, y: r.get_relationship("Schatje").values["love"] < 45 or r.get_relationship("Schatje").values["resentment"] > 60
    ))

    # Wupje needs therapy
    events.append(Event(
        event_id="therapy_needed",
        title="School Counselor Calls",
        description="Wupje's school counselor calls. Wupje has been showing signs of anxiety and depression. They strongly recommend professional help.",
        choices=[
            {
                "text": "Get her therapy immediately - this is serious",
                "consequences": {
                    "player": {"money": -15, "happiness": -5},
                    "relationships": {"Wupje": {"therapy_need": -30, "trust": 5, "happiness": 10}},
                    "memory": "You got Wupje the help she needed"
                },
                "requirements": {"money": 15}
            },
            {
                "text": "Try to handle it yourself - family talks",
                "consequences": {
                    "player": {"energy": -20, "happiness": -10},
                    "relationships": {"Wupje": {"therapy_need": -10, "bond": 3}},
                    "skills": {"communication": -5},
                    "memory": "You tried to help Wupje without professional support"
                }
            },
            {
                "text": "She's fine - this is just teenage drama",
                "consequences": {
                    "player": {"happiness": 5},
                    "relationships": {"Wupje": {"therapy_need": 20, "trust": -15, "happiness": -15}},
                    "hidden": {"wupje_anxiety": 20}
                },
                "memory": "You ignored warning signs about Wupje's mental health"
            }
        ],
        year_range=(12, 17),
        conditions=lambda p, r, y: r.get_relationship("Wupje").values["therapy_need"] > 50
    ))

    return events


def create_work_events():
    """Work-related events"""
    events = []

    # Promotion offer
    events.append(Event(
        event_id="promotion_offer",
        title="Promotion Opportunity",
        description="You're offered a senior AI specialist role at DSW. 30% more pay, but it means leading a team and likely 50+ hour weeks.",
        choices=[
            {
                "text": "Take it - this is your career!",
                "consequences": {
                    "player": {"happiness": 10, "money": 20, "work_performance": 15, "energy": -15},
                    "relationships": {"Schatje": {"resentment": 10}, "Wupje": {"bond": -5}, "DSW Colleagues": {"respect": 10}},
                    "skills": {"work_life_balance": -15},
                    "memory": "You chose career over work-life balance"
                },
                "flags": ["senior_role"]
            },
            {
                "text": "Decline - family comes first",
                "consequences": {
                    "player": {"happiness": -5, "work_performance": -5},
                    "relationships": {"Schatje": {"love": 8}, "Wupje": {"bond": 5}},
                    "skills": {"work_life_balance": 10},
                    "memory": "You turned down a promotion for your family"
                },
                "flags": ["chose_family"]
            },
            {
                "text": "Negotiate for flexible hours",
                "consequences": {
                    "player": {"happiness": 8, "money": 15, "work_performance": 10},
                    "relationships": {"Schatje": {"love": 5}, "DSW Colleagues": {"respect": 5}},
                    "skills": {"work_life_balance": 5},
                    "memory": "You negotiated a balanced promotion"
                },
                "requirements": {"communication": 70}
            }
        ],
        year_range=(5, 14),
        conditions=lambda p, r, y: p.stats["work_performance"] >= 70
    ))

    # AI project deadline
    events.append(Event(
        event_id="critical_project",
        title="Critical AI Project Deadline",
        description="Your AI project at DSW has a critical deadline. Your team is behind. Working this weekend could save it. But it's also Wupje's 10th birthday party.",
        choices=[
            {
                "text": "Work the weekend - team is counting on you",
                "consequences": {
                    "player": {"happiness": -15, "energy": -35, "work_performance": 20},
                    "relationships": {"Wupje": {"trust": -15, "happiness": -20, "bond": -10}, "DSW Colleagues": {"respect": 15}},
                    "hidden": {"trust_debt": 15}
                },
                "memory": "You missed Wupje's 10th birthday for work",
                "wupje_memory": "Papa missed my 10th birthday"
            },
            {
                "text": "Skip work - birthday is once a year",
                "consequences": {
                    "player": {"happiness": 10, "energy": -20, "work_performance": -15, "money": -10},
                    "relationships": {"Wupje": {"trust": 10, "happiness": 15, "bond": 10}, "DSW Colleagues": {"respect": -10}},
                    "memory": "You chose Wupje's birthday over a critical deadline"
                },
                "wupje_memory": "Papa was there for my 10th birthday"
            }
        ],
        year_range=(10, 10)
    ))

    return events


def create_family_events():
    """Family and extended family events"""
    events = []

    # Luc needs help
    events.append(Event(
        event_id="luc_thesis_help",
        title="Luc Needs AI Help",
        description="Your brother Luc calls. His AI thesis is due next week and he's stuck. He needs your expertise for a few hours. You promised Wupje you'd help with her science project tonight.",
        choices=[
            {
                "text": "Help Luc - family helps family",
                "consequences": {
                    "player": {"energy": -20, "happiness": 5},
                    "relationships": {"Luc": {"closeness": 10, "favor_balance": 1}, "Wupje": {"trust": -5, "happiness": -5}},
                    "memory": "You helped Luc with his thesis"
                },
                "flags": ["helped_luc"]
            },
            {
                "text": "Help Wupje - you made a promise",
                "consequences": {
                    "player": {"energy": -15, "happiness": 5},
                    "relationships": {"Wupje": {"trust": 5, "bond": 5}, "Luc": {"closeness": -5, "favor_balance": -1}},
                    "memory": "You kept your promise to Wupje"
                }
            },
            {
                "text": "Try to do both - stay up all night",
                "consequences": {
                    "player": {"energy": -40, "happiness": -10, "health": -10},
                    "relationships": {"Wupje": {"trust": 3, "bond": 3}, "Luc": {"closeness": 5}},
                    "hidden": {"thomas_burnout": 10}
                },
                "memory": "You exhausted yourself trying to help everyone"
            }
        ],
        year_range=(7, 12)
    ))

    # Mirna's birthday
    events.append(Event(
        event_id="mirna_birthday",
        title="Mirna's 60th Birthday",
        description="Your mom Mirna is turning 60. She's hinting she'd love to have the whole family over for a big celebration. But you're exhausted from work.",
        choices=[
            {
                "text": "Organize a big family party - she deserves it",
                "consequences": {
                    "player": {"energy": -25, "happiness": 10, "money": -20},
                    "relationships": {"Mirna": {"closeness": 15}, "Wupje": {"happiness": 5}, "Luc": {"closeness": 3}},
                    "memory": "You threw a beautiful party for Mirna's 60th"
                },
                "requirements": {"money": 20}
            },
            {
                "text": "Small family dinner - low key",
                "consequences": {
                    "player": {"energy": -10, "happiness": 5, "money": -10},
                    "relationships": {"Mirna": {"closeness": 5}, "Wupje": {"happiness": 2}},
                    "memory": "You celebrated Mirna's birthday with a family dinner"
                }
            },
            {
                "text": "Send flowers and call - you're too tired",
                "consequences": {
                    "player": {"energy": 0, "happiness": -5, "money": -5},
                    "relationships": {"Mirna": {"closeness": -10}, "Schatje": {"love": -5}},
                    "memory": "You missed Mirna's 60th birthday"
                }
            }
        ],
        year_range=(5, 8)
    ))

    return events


def create_hobby_events():
    """Events around Thomas's hobbies and interests"""
    events = []

    # Podcasts hobby event
    events.append(Event(
        event_id="podcast_discovery",
        title="Wupje Interested in Podcasts",
        description="Wupje (age 12) sees you listening to The Rest is Politics and asks what you're listening to. She seems genuinely curious about learning.",
        choices=[
            {
                "text": "Share your podcasts - bond over learning together",
                "consequences": {
                    "player": {"happiness": 15},
                    "relationships": {"Wupje": {"bond": 10, "happiness": 5}},
                    "memory": "You introduced Wupje to podcasts"
                },
                "wupje_memory": "Papa and I started listening to podcasts together",
                "flags": ["podcast_buddy"]
            },
            {
                "text": "'You wouldn't understand' - keep it to yourself",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"bond": -5, "independence": 5}},
                    "memory": "You dismissed Wupje's interest in podcasts"
                }
            }
        ],
        year_range=(12, 14)
    ))

    # New gadget
    events.append(Event(
        event_id="new_gadget_temptation",
        title="New AI Gadget Release",
        description="There's a new AI-powered device you've been wanting. It's expensive but you love trying new tech immediately. Family budget is tight this month.",
        choices=[
            {
                "text": "Buy it - this is your passion!",
                "consequences": {
                    "player": {"happiness": 20, "money": -25},
                    "relationships": {"Schatje": {"love": -5, "resentment": 5}},
                    "memory": "You couldn't resist the new gadget"
                },
                "requirements": {"money": 25}
            },
            {
                "text": "Wait until next month - be responsible",
                "consequences": {
                    "player": {"happiness": -10, "patience": 5},
                    "relationships": {"Schatje": {"love": 5, "trust": 3}},
                    "skills": {"patience": 3},
                    "memory": "You showed financial restraint"
                }
            },
            {
                "text": "Buy it and involve Wupje - teach her about tech",
                "consequences": {
                    "player": {"happiness": 25, "money": -25},
                    "relationships": {"Wupje": {"bond": 10, "happiness": 10}, "Schatje": {"love": -2}},
                    "memory": "You shared your love of new tech with Wupje"
                },
                "requirements": {"money": 25}
            }
        ],
        year_range=(5, 16),
        conditions=lambda p, r, y: y % 3 == 0  # Every 3 years
    ))

    # Laundry teaching moment
    events.append(Event(
        event_id="laundry_teaching",
        title="Teaching Wupje to Do Laundry",
        description="Wupje is 14. Time to teach life skills. You actually enjoy doing laundry. Do you teach her, or keep doing it yourself?",
        choices=[
            {
                "text": "Teach her properly - life skills matter",
                "consequences": {
                    "player": {"happiness": 5, "energy": -10},
                    "relationships": {"Wupje": {"independence": 10, "bond": 5}},
                    "skills": {"teaching": 5},
                    "memory": "You taught Wupje to do her own laundry"
                },
                "wupje_memory": "Papa taught me to do laundry like he does"
            },
            {
                "text": "Keep doing it - you enjoy it anyway",
                "consequences": {
                    "player": {"happiness": 10, "energy": -15},
                    "relationships": {"Wupje": {"independence": -5}, "Schatje": {"love": -3}},
                    "memory": "You kept doing Wupje's laundry"
                }
            }
        ],
        year_range=(14, 14)
    ))

    return events


def create_moral_dilemma_events():
    """Events with no clear right answer"""
    events = []

    # Found diary
    events.append(Event(
        event_id="found_diary",
        title="You Found Wupje's Diary",
        description="While cleaning Wupje's room (she's 15), you find her diary. It's open. You catch a glimpse of words like 'hate myself' and 'nobody understands.'",
        choices=[
            {
                "text": "Read it - you need to know if she's safe",
                "consequences": {
                    "player": {"happiness": -10},
                    "relationships": {"Wupje": {"trust": -20, "bond": -10}},
                    "memory": "You read Wupje's diary without permission"
                },
                "flags": ["read_diary"]
            },
            {
                "text": "Don't read - talk to her directly",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"trust": 5, "bond": 5}},
                    "memory": "You respected Wupje's privacy"
                },
                "requirements": {"communication": 65}
            },
            {
                "text": "Tell Schatje and decide together",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Schatje": {"love": 5, "trust": 5}, "Wupje": {"trust": -5}},
                    "memory": "You and Schatje decided together about the diary"
                }
            }
        ],
        year_range=(15, 16)
    ))

    # Friend's bad influence
    events.append(Event(
        event_id="bad_influence_friend",
        title="Wupje's Troublesome Friend",
        description="Wupje's new best friend is clearly a bad influence - skipping school, smoking. But Wupje is finally happy and social after years of being shy.",
        choices=[
            {
                "text": "Forbid the friendship",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"trust": -20, "happiness": -20, "bond": -15}},
                    "memory": "You forbade Wupje from seeing her friend"
                }
            },
            {
                "text": "Trust Wupje to make good choices",
                "consequences": {
                    "player": {"happiness": -10, "patience": -10},
                    "relationships": {"Wupje": {"trust": 10, "independence": 10}},
                    "memory": "You trusted Wupje despite your concerns"
                }
            },
            {
                "text": "Set boundaries - friend welcome but with rules",
                "consequences": {
                    "player": {"happiness": -5},
                    "relationships": {"Wupje": {"trust": 3, "happiness": -5}},
                    "memory": "You set boundaries around Wupje's friendship"
                },
                "requirements": {"communication": 70}
            }
        ],
        year_range=(13, 16),
        conditions=lambda p, r, y: "introverted" in r.get_wupje_personality().get("traits", [])
    ))

    return events
