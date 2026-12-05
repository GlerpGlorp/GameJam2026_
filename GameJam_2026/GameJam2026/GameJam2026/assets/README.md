# Game assets

Add optional transparent PNG files to the matching folders under `images/`.
The project includes fallback graphics, so all folders may remain empty.
Audio files can be placed in `audio/`; fonts can be placed in `fonts/`.

The centralized loader is `asset_loader.py` (`load_image(category, filename,
size=...)`). Loaded surfaces are cached by file, size and fallback settings.
