# The Last Light — Pygame horror adventure

A small, room-based indie horror game. The original quest structure and story
beats are retained: prepare dinner, deliver it to your brother, collect and
store five toys, investigate your father's study, inspect the basement fuse
box, complete the bathroom sequence, and survive the lights-out events.

## Run

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
python main.py
```

The game targets **60 FPS** (`settings.py`). It uses Pygame and does not require
any external art or audio files to start.

## Controls

- **WASD** or **arrow keys** — move
- **E** — interact with nearby objects, doors, switches and stairs
- **F** — toggle the flashlight / phone light (subject to inventory rules)
- **Left mouse button** — start the microwave when standing beside it
- **Q** — open / close the quest journal\n- **Esc** — quit

Approach an object and use the on-screen prompt. The kitchen dinner sequence is:
collect the meal from the fridge, put it in the microwave, wait for the timer,
collect the cooked meal, then approach your brother's door in the upstairs
corridor and press **E** to deliver it. In your room, pick up each of the five
toys and deposit them one at a time in the toy box.

## Assets

All art is optional. Add PNGs to the corresponding folders:

```text
assets/
  images/
    characters/
    furniture/
    rooms/
    objects/
    ui/
  audio/
  fonts/
```

The centralized loader is `asset_loader.py`:

```python
from asset_loader import load_image

sprite = load_image("characters", "player.png", size=(40, 60))
```

- PNG transparency is preserved (`convert_alpha`).
- Optional `size=(width, height)` scales the image smoothly.
- Loaded images are cached by path, size and fallback settings.
- Missing or invalid images produce a generated placeholder graphic. Empty
  asset folders are therefore supported and do not block the game.
- `clear_image_cache()` clears cached surfaces during development.

Keep filenames descriptive and use the matching category folder. The player
sprite is currently the first optional image wired into the runtime; the same
loader can be used for furniture, room and UI art as those sprites are added.

## Quest task behaviour

The objective selector lives in `quest_tasks.py` and is independent of Pygame.
The HUD asks it for the current room's objective only. The corridor has no
unrelated global checklist; the brother delivery objective appears when the
player is near his door. Finished objectives disappear, and the bathroom
objective is gated by the key and the dinner/toy progression.

Run the pure task-system tests with:

```bash
python -m unittest discover -s tests -v
```

## Current limitations

- The original project still uses several feature modules that wrap scene
  methods at startup. They were retained to avoid a risky full rewrite of the
  existing story/event chain.
- Only the player currently loads a PNG through the centralized asset loader;
  the rest of the rooms and characters retain their procedural Pygame art until
  matching PNGs are supplied and wired in.
- Runtime playtesting requires Pygame and a graphical display. In this build
  environment Pygame could not be installed because package-network access was
  unavailable, so interactive room-by-room playtesting could not be completed.


## Quest journal and reusable models

Press **Q** to pause movement and open the quest journal. It shows the main
story stages, completion checkmarks and an overall progress bar. Press **Q**
again to return to the game. The in-room objective strip also has a small
progress indicator.

`game_models.py` contains lightweight dataclasses for characters, items,
objectives and quests. They are intentionally independent of Pygame so they
can be reused by gameplay logic, UI code and tests. The quest journal uses
these models to build its progress view.

The HUD uses the DejaVu Sans system font when available so Polish characters
such as ą, ć, ę, ł, ń, ó, ś, ź and ż render correctly.
