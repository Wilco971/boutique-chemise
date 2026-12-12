"""Transparent-background floating bears for the page decorations."""
import sys, math, time
sys.path.insert(0, '/home/claude/scripts')
import gum

POSES = [
    ('yellow', 'bear_yellow_a', (0.25, 0.15, -0.35)),
    ('yellow', 'bear_yellow_b', (-0.3, -0.25, 0.45)),
    ('red', 'bear_red_a', (0.2, -0.2, -0.5)),
    ('orange', 'bear_orange_a', (-0.25, 0.3, 0.3)),
    ('green', 'bear_green_a', (0.3, 0.1, 0.25)),
    ('red', 'label_red', (0.0, 0.0, 0.0)),
    ('yellow', 'label_yellow', (0.0, 0.0, 0.0)),
    ('green', 'label_green', (0.0, 0.0, 0.0)),
]
only = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else None

for color, name, rot in POSES:
    if only and name not in only:
        continue
    sc = gum.reset()
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    gum.set_world((1, 0.97, 0.93), 0.35)
    b = gum.bear(color, (0, 0, -1.0), rot)
    gum.camera((0, -7.6, 0), (0, 0, 0), lens=100)
    gum.area((-3, -4, 3), (0, 0, 0), power=520, size=3)
    gum.area((4, -2, -1), (0, 0, 0), power=200, size=4, color=(1, 0.95, 0.9))
    gum.area((0, 4, 2), (0, 0, 0), power=450, size=3)
    t = time.time()
    gum.render(f'/home/claude/renders/{name}.png', 560, 640, samples=96, transparent=True)
    print(name, 'time', round(time.time() - t, 1))
