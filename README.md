# 🤖 RoboCombat: Team Battle

Two teams. Two robots. One arena.

Your team writes the brain of a battle robot in Python. Your robot has to **hunt, aim, shoot and dodge**, and all of it comes from your code. On battle day, both teams' files go in the same folder and the robots fight on their own for **15 minutes**. **The team with the most kills wins.**

You can't drive the robot yourself. Everything it does comes from your code.

---

## 1. What's in this folder

```
RoboCombat_Battle/
├── README.md          <- you are here
├── arena.py           <- the game. DO NOT EDIT
├── bot_template.py    <- starter code. Copy it to make your bot
├── requirements.txt   <- the library the game needs
└── run_battle.bat     <- Windows: double-click to start a match
```

---

## 2. Setup (do this once)

1. Install **Python 3.10 or newer** from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during install.
2. Open a terminal in this folder and install the game library:

   ```
   pip install pygame-ce
   ```

---

## 3. Start your bot (students)

1. **Copy** `bot_template.py` and rename the copy after your team. The name **must end in `_bot.py`**:

   ```
   red_team_bot.py      ✅
   blue_team_bot.py     ✅
   my_robot.py          ❌  (doesn't end in _bot.py)
   ```

   The arena turns your file name into your team name on screen. `red_team_bot.py` shows up as **Red Team**.

2. **Test it.** If your file is the only bot in the folder, it fights the built-in **Practice Bot**:

   ```
   python arena.py
   ```

   Want a quick test instead of a full 15 minutes?

   ```
   python arena.py --minutes 2
   ```

   Close the window or press **Esc** to stop.

3. **Improve your code, run it again, repeat.**

4. **Hand in only your `_bot.py` file.**

> 💡 Practising with a friend from the other team? Put both bot files in the folder and run `python arena.py`. They'll fight each other.

---

## 4. Battle day (teacher)

1. Put both teams' files in this folder next to `arena.py`. Remove any other `_bot.py` files.
2. Double-click **`run_battle.bat`**, or run:

   ```
   python arena.py
   ```

   You can also name the two files yourself:

   ```
   python arena.py red_team_bot.py blue_team_bot.py
   ```

3. When the timer runs out, the winner appears on screen and the final score prints in the terminal.

The first file alphabetically plays as **BLUE** (starts on the left). The other plays as **RED** (starts on the right). For a fair rematch, swap the order on the command line.

---

## 5. How your bot's code must be structured

You can write **any strategy you like**. You can add helper functions, extra classes, variables and memory. There are only **three things the arena needs**:

```python
class StudentAgent:                    # 1. A class with exactly this name

    def __init__(self, name):          # 2. Takes a name (the arena gives it)
        self.name = name               #    and must store it as self.name

    def get_action(self, state):       # 3. Called 60 times per second.
        return 'SHOOT'                 #    Returns ONE action word (see below)
```

A typical bot file is organised like this. The template already follows this layout:

```
your_team_bot.py
│
├── imports            import math, random
├── arena facts        WIDTH, HEIGHT, OBSTACLES ...
├── helper functions   distance(), angle_to(), angle_difference() ... add your own!
└── class StudentAgent
      ├── __init__()   set up memory (self.something = ...)
      └── get_action() look at `state` -> decide -> return an action
```

**Memory:** anything you save on `self` (like `self.mode = 'hunting'`) is still there next frame. Use it for timers, plans, or remembering where the enemy was a moment ago.

---

## 6. What your bot can see: `state`

Every frame, `get_action(self, state)` receives a fresh `state` object:

| Field | Meaning |
|---|---|
| `state.my_x`, `state.my_y` | Your position (pixels) |
| `state.my_heading` | The direction you face, 0–360 degrees |
| `state.my_hp` | Your health, 0–100 |
| `state.my_score` | Your kills |
| `state.my_cooldown` | Frames until you can shoot again (`0` = ready to fire) |
| `state.enemy_x`, `state.enemy_y` | Enemy position |
| `state.enemy_heading` | The direction the enemy faces, which tells you where it's aiming |
| `state.enemy_hp` | Enemy health |
| `state.enemy_score` | Enemy kills |
| `state.enemy_bullets` | A list of the enemy's bullets that are flying right now (see below) |
| `state.time_left` | Seconds left in the match |

### Enemy bullets

Each bullet in `state.enemy_bullets` has:

| Field | Meaning |
|---|---|
| `bullet.x`, `bullet.y` | Where the bullet is now |
| `bullet.dx`, `bullet.dy` | How far it moves each frame. Next frame it will be at `(x + dx, y + dy)` |

```python
for bullet in state.enemy_bullets:
    threat = bullet_threat(state, bullet)      # helper from the template
    if threat is not None:
        miss_distance, frames = threat
        if miss_distance < BOT_RADIUS:         # it's going to hit us...
            ...                                # ...so what do you do?
```

The template's `bullet_threat()` helper does the maths: it tells you **how close** a bullet will pass and **how many frames** until it gets there. What your bot does with that information is up to you.

Bots can't see their **own** bullets. Remember what you fired if you need to know.

---

## 7. What your bot can do: actions

Return **exactly one** of these strings each frame:

| Action | Effect |
|---|---|
| `'FORWARD'` | Move 4 px in the direction you face |
| `'BACKWARD'` | Move 4 px backwards |
| `'STRAFE_LEFT'` | Step 4 px sideways to your left, still facing the same way (great for dodging) |
| `'STRAFE_RIGHT'` | Step 4 px sideways to your right, still facing the same way |
| `'TURN_LEFT'` | Rotate 5° anticlockwise |
| `'TURN_RIGHT'` | Rotate 5° clockwise |
| `'SHOOT'` | Fire a bullet straight ahead (only works once every 0.5 s) |
| `'IDLE'` | Do nothing |

If your code crashes or returns something else, that frame counts as `'IDLE'`. The error prints in the terminal so you can fix it.

---

## 8. The arena

```
(0,0) ──────────────────── x ──────────────────────▶ (800,0)
  │
  │   🔵 start (100,300)                 🔴 start (700,300)
  │
  │         ┌──┐                            ┌──┐
  y         │  │         ┌──────┐           │  │
  │         │  │         └──────┘           │  │
  │         └──┘                            └──┘
  ▼
(0,600)                                            (800,600)
```

- The arena is **800 × 600** pixels. **(0, 0) is the top-left corner, and y gets bigger as you go DOWN.**
- **Heading:** 0° = facing right, 90° = down, 180° = left, 270° (or -90°) = up. `TURN_RIGHT` adds 5°.
- **Titanium Pillars** (x, y, width, height): `(200,150,50,300)`, `(550,150,50,300)`, `(350,275,100,50)`. Bullets can't pass through them, and neither can robots.

### Combat rules

| Rule | Value |
|---|---|
| Health | 100 HP |
| Bullet damage | 10 (so 10 hits = 1 kill) |
| Bullet speed | 10 px per frame |
| Gun cooldown | 30 frames (0.5 seconds) |
| Robot size | circle, radius 20 px |
| Match length | 15 minutes |

When a robot reaches 0 HP, the enemy scores **1 kill**. The robot then respawns instantly with full health in a random corner: (100,100), (700,100), (100,500) or (700,500).

---

## 9. Fair-play rules

Breaking these means **disqualification**:

1. **Your team writes its own code.**
2. **Only hand in your `_bot.py` file.** Do not edit `arena.py`.
3. **No `os`, `sys` or `subprocess` imports.** Use `math`, `random` and your own logic. (The arena warns the teacher if it finds these.)
4. **Don't try to change `state`.** It is read-only information.
5. **Keep `get_action` fast.** No endless `while` loops. The arena prints a warning if your bot keeps taking longer than 10 ms to decide.

---

## 10. Ideas to make your bot smarter

The starter bot is deliberately basic. Every `TODO` in it is yours to improve. A winning bot needs to **attack AND defend**. Here are ideas, from easy to hard. Pick any, or invent your own!

**⭐ Getting started**
- **Better dodging:** the template always strafes left, even into a wall. Work out which side gets you out of the bullet's path.
- **Keep a good distance.** If two robots overlap, bullets spawn on the far side of the target and miss. The template stops at 150 px. Try other distances!
- **Back away when your health is low.**

**⭐⭐ Getting better**
- **Line of sight:** check whether a pillar is between you and the enemy before shooting, so you don't waste bullets. Hiding behind a pillar is also a great dodge!
- **Unstick yourself:** if your position hasn't changed for several frames, you're stuck. Back up and turn.
- **Watch the enemy's aim:** if `state.enemy_heading` points at you, it's about to fire, so start moving early.
- **Modes (a state machine):** store `self.mode` as `'hunt'`, `'attack'`, `'dodge'` or `'escape'`, and behave differently in each.

**⭐⭐⭐ Champion level**
- **Lead your shots:** remember where the enemy was last frame to work out its speed. Then aim where it *will be* when the bullet arrives. This beats bots that dodge!
- **Strafe while reloading:** keep sliding sideways so you're a moving target, but stay aimed.
- **Pathfinding:** plan a route around the pillars instead of driving straight at the enemy.
- **Use the clock:** play safe when you're winning near the end, and take risks when you're losing.

> 🧮 **Maths you'll use:** `math.atan2` (angle to a point), `math.hypot` (distance), `math.cos` and `math.sin` (where you'll be after moving), and `% 360` (keeping angles tidy).

---

## 11. Troubleshooting

| Problem | Fix |
|---|---|
| `Pygame is not installed` | Run `pip install pygame-ce` |
| `pip` isn't recognised | Try `python -m pip install pygame-ce` |
| `No bot files found` | Your file name must end in `_bot.py` and be in the same folder as `arena.py` |
| `must contain a class named StudentAgent` | Check the spelling. It's case-sensitive: `StudentAgent` |
| `has a bug and could not be loaded` | There's an error in your file. The message tells you which line |
| `More than two bot files found` | Remove the extra `_bot.py` files, or name the two you want |
| Your bot just sits still | Your code is probably crashing every frame. Read the errors in the terminal |

Good luck, and may the best bot win! 🏆
