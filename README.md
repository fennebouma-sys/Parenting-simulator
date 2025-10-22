# 🍼 Parenting Simulator: Thomas' Journey

A comprehensive text-based parenting simulator inspired by BitLife and The Sims, following Thomas's journey raising his daughter Wupje from birth to age 18.

## 🎮 Game Overview

You are **Thomas**, a 27-year-old AI Specialist living in Blijdorp with your partner Schatje. Your daughter Wupje has just been born, and over the next 18 years, every choice you make will shape her life, your relationships, and your own wellbeing.

## ✨ Features

### 🎯 Deep Resource Management
- **Stats**: Energy, Happiness, Money, Health, Work Performance
- **Skills**: Patience, Communication, Work-Life Balance, and more
- **Hidden Variables**: Depression, Burnout, Resentment, Anxiety

### 💕 Complex Relationship System
Track relationships with multiple characters:
- **Wupje** (daughter): Bond, Trust, Happiness, Independence
- **Schatje** (partner): Love, Trust, Resentment
- **Mirna** (mother): Closeness, Trust
- **Luc** (brother): Closeness, Favor Balance
- **Rogier** (friend): Closeness, Contact Frequency
- **DSW Colleagues**: Respect, Trust

### 🎲 Dynamic Events
- **Randomized Events**: No two playthroughs are the same
- **Wupje's Personality**: Randomly assigned traits and talents
- **Thomas-Specific Events**: Concerts, festivals, zaalvoetbal tournaments
- **Crisis Events**: Job loss, relationship problems, mental health
- **Moral Dilemmas**: No clear right answers

### 🎭 Multiple Endings
- **Perfect Dad**: The hardest ending to achieve
- **Best Friend Dad**: High trust relationship
- **Provider But Distant**: Successful career, distant relationship
- **Divorced But Present**: Separated but active father
- **Estranged**: Broken relationship
- **Burnout**: Mental health crisis

### 🏆 Achievement System
Track accomplishments like:
- Never Missed a Moment (perfect attendance)
- Balance Master (high work-life balance)
- Concert Buddy (shared passion with Wupje)
- Patience of a Saint (never lost temper)

### 💾 Save System
- Auto-save every 2 years
- Manual save anytime
- Checkpoints at ages 5, 10, and 15
- Replay from checkpoints with different choices

## 🎮 How to Play

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd Parenting-simulator

# No dependencies needed - pure Python!
python game.py
```

### Controls

- **Numbers (1-9)**: Make choices
- **s** or **stats**: View your stats
- **r** or **relationships**: View relationships
- **h** or **help**: Show help
- **q** or **quit**: Save and quit

### Game Modes

- **Normal Mode**: See previews of choice consequences
- **Hard Mode**: No previews - blind choices only

## 🌟 Thomas's World

### Background
- **Job**: AI Specialist at DSW Zorgverzekeraar
- **Location**: Blijdorp
- **Hobbies**: Zaalvoetbal, concerts, festivals, podcasts
- **Favorite Bands**: King Gizzard, Queens of the Stone Age, Radiohead
- **Favorite Festivals**: Best Kept Secret, Pohoda
- **Favorite Podcasts**: The Rest is Politics
- **Personality**: Loves trying new things, enjoys doing laundry, concert enthusiast

### Family & Friends
- **Schatje**: Partner
- **Mirna**: Mother
- **Luc**: Brother (AI student in Leiden)
- **Rogier**: Former roommate and EFR board friend
- **DSW Colleagues**: Work friends
- **EFR Friends**: Old university board connections

## 🎯 Game Mechanics

### Energy System
- Most activities cost energy
- Low energy → Burnout risk
- Restore with rest, podcasts, sleep

### Money System
- Scale of 0-100
- Concerts cost 15, Festivals 30-60
- Balance spending with family needs

### Consequence System
- **Immediate Effects**: Stat changes, skill improvements
- **Long-term Effects**: Relationship memories, trust debt
- **Cascading Effects**: Early choices affect later options
- **Point of No Return**: Some choices are permanent

### Parenting Styles
Your choices determine your parenting style:
- **Strict**: High discipline, potential rebellion
- **Lenient**: Freedom, potential boundary issues
- **Balanced**: Middle ground
- **Distant**: Work-focused, relationship damage
- **Friend**: Close bond, respect challenges

## 📊 Tips for Success

1. **Balance is Key**: Don't neglect any area (work, family, self)
2. **Relationships Remember**: Past choices affect future options
3. **Watch Hidden Stats**: Depression and burnout build slowly
4. **Invest in Skills**: Communication and patience unlock better choices
5. **Schatje Matters**: Don't focus only on Wupje
6. **Your Wellbeing**: Taking care of yourself helps everyone
7. **No Perfect Path**: Every choice has tradeoffs

## 🎨 Customization

### Adapting to Different Characters

The game is currently geared toward Thomas, but you can easily adapt it:

1. Edit `config.py` to change:
   - Player profile
   - Initial stats
   - Cost constants
   - Relationship names

2. Add/modify events in `events_database.py`

3. Create new personality types in `WUPJE_PERSONALITIES`

## 📁 Project Structure

```
Parenting-simulator/
├── game.py                  # Main game loop
├── player.py               # Player character class
├── relationships.py        # Relationship tracking
├── events.py              # Event system
├── events_database.py     # All game events
├── choices.py             # Choice handling and consequences
├── save_system.py         # Save/load functionality
├── ui.py                  # User interface
├── config.py              # Game configuration
├── saves/                 # Save files directory
└── README.md             # This file
```

## 🎯 Future Enhancements

Possible additions:
- More events (hundreds more scenarios)
- Multiple children
- Career changes and opportunities
- Health crises
- Extended family events
- Friend group dynamics
- Wupje's perspective mode
- Photo/memory gallery
- Statistics tracking
- New Game+ mode
- Modding support

## 🤝 Contributing

This is a single-player experience, but feel free to:
- Add new events
- Create new endings
- Add achievements
- Improve balance
- Fix bugs

## 📝 License

This is a personal project. Use and modify as you wish!

## 🙏 Acknowledgments

Inspired by:
- BitLife (mobile game)
- The Sims (game series)
- Real parenting experiences

---

**Remember**: There's no perfect playthrough. Every parent makes mistakes. The goal is to do your best while staying true to yourself.

Good luck, Thomas! 🍼👶💕
