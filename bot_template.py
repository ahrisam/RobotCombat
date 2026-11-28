# =================================================================
# ROBO-COMBAT: YOUR BOT
#
# 1. Copy this file and rename the copy to  <your_team>_bot.py
#    (for example  red_team_bot.py). The name MUST end in _bot.py
# 2. Write your strategy inside get_action() below.
# 3. Run  python arena.py  to test it against the Practice Bot.
#
# This starter bot works, but it is very basic. Every section marked
# TODO is yours to improve. The Practice Bot dodges, so you'll need to
# be smarter than this to beat it!
# =================================================================
import math
import random  # optional: use it if you want some unpredictability

# ----- Arena facts you can use in your plans -----
WIDTH, HEIGHT = 800, 600          # (0, 0) is the TOP-LEFT corner, y grows DOWNWARD
BOT_RADIUS = 20                   # your bot is a circle 40 px wide
COOLDOWN_FRAMES = 30              # you can fire once every 30 frames (0.5 seconds)
BULLET_SPEED = 10                 # pixels per frame
MOVE_SPEED = 4                    # pixels per frame (forward, backward or strafing)

# The three Titanium Pillars as (x, y, width, height). Bullets stop when they hit them.
OBSTACLES = [
    (200, 150, 50, 300),
    (550, 150, 50, 300),
    (350, 275, 100, 50),
]


# =================================================================
# HELPER FUNCTIONS: use them, change them, or add your own
# =================================================================
def distance(x1, y1, x2, y2):
    """Straight-line distance between two points."""
    return math.hypot(x2 - x1, y2 - y1)


def angle_to(x1, y1, x2, y2):
    """Direction (in degrees) from point 1 to point 2. 0 = right, 90 = down."""
    return math.degrees(math.atan2(y2 - y1, x2 - x1))


def angle_difference(target, heading):
    """How far to turn, from -180 to 180.
    Positive -> TURN_RIGHT.  Negative -> TURN_LEFT."""
    return (target - heading + 180) % 360 - 180


def bullet_threat(state, bullet):
    """Works out whether an enemy bullet is coming at you.

    Returns (miss_distance, frames_until_closest), or None if the bullet is
    already moving away. A miss_distance under BOT_RADIUS means it WILL hit you
    if you stay still.
    """
    rx, ry = state.my_x - bullet.x, state.my_y - bullet.y
    speed2 = bullet.dx ** 2 + bullet.dy ** 2
    frames = (rx * bullet.dx + ry * bullet.dy) / speed2
    if frames < 0:
        return None
    closest_x = bullet.x + bullet.dx * frames
    closest_y = bullet.y + bullet.dy * frames
    return distance(closest_x, closest_y, state.my_x, state.my_y), frames


# =================================================================
# YOUR BOT
# =================================================================
class StudentAgent:
    def __init__(self, name):
        # The arena gives your bot a name based on your file name.
        self.name = name

        # Anything you store on `self` is remembered between frames.
        # Use it for memory: the enemy's last position, your current plan,
        # which way you dodged last time...
        self.dodge_direction = 'STRAFE_LEFT'

    def get_action(self, state):
        """Called 60 times per second. Must return ONE action:
        'FORWARD', 'BACKWARD', 'STRAFE_LEFT', 'STRAFE_RIGHT',
        'TURN_LEFT', 'TURN_RIGHT', 'SHOOT' or 'IDLE'

        See README.md for everything inside `state`.
        """

        # ---------------------------------------------------------
        # 1. DODGE: is a bullet about to hit us?
        # TODO: This dodge is very simple. It always steps the same way,
        #       even into walls. Can you pick the side that actually gets
        #       you out of the bullet's path? React earlier? Later?
        # ---------------------------------------------------------
        for bullet in state.enemy_bullets:
            threat = bullet_threat(state, bullet)
            if threat is not None:
                miss_distance, frames = threat
                if miss_distance < BOT_RADIUS and frames < 8:
                    return self.dodge_direction

        # ---------------------------------------------------------
        # 2. AIM: turn toward the enemy.
        # TODO: The enemy moves! Aim where it WILL be, not where it is.
        #       And check that no pillar is in the way before shooting.
        # ---------------------------------------------------------
        target = angle_to(state.my_x, state.my_y, state.enemy_x, state.enemy_y)
        turn = angle_difference(target, state.my_heading)
        if turn > 5:
            return 'TURN_RIGHT'
        if turn < -5:
            return 'TURN_LEFT'

        # ---------------------------------------------------------
        # 3. SHOOT: facing the enemy and the gun is ready? Fire!
        # ---------------------------------------------------------
        if state.my_cooldown == 0:
            return 'SHOOT'

        # ---------------------------------------------------------
        # 4. MOVE: while the gun reloads.
        # TODO: Find a way around the pillars, get unstuck from walls,
        #       keep moving so you're harder to hit...
        # Don't get too close: if robots overlap, bullets appear on the
        # far side of the target and miss!
        # ---------------------------------------------------------
        if distance(state.my_x, state.my_y, state.enemy_x, state.enemy_y) > 150:
            return 'FORWARD'
        return 'IDLE'
