# A Birthday Story for My Sister 🌿

A responsive, seven-chapter illustrated birthday experience made with Python and Streamlit for a sister turning 20. It brings together a watercolor cockatiel-and-cat illustration, a botanical storybook style, a dentistry tribute, 20 interactive wishes, a message across distance, and a final note.

## Personalize it first

Open `app.py` and edit the clearly labeled values near the top:

- `SISTER_NAME = "Your Sister's Name"` — replace with her name.
- `BROTHER_NAME = "Oqilbek"` — edit if you want a different signature.
- `BIRTHDAY_AGE = 20` — change if needed.
- `BIRTHDAY_LETTER`, `DISTANCE_LETTER`, and `FINAL_NOTE` — revise the writing in one place.

The animal illustration was created as a separate watercolor cockatiel (yellow crest, orange cheeks, grey body) with a cat companion, using the visible characteristics from the reference. The original reference screenshot that included a person is **not** included in the public project bundle or displayed in the website.

## Included features

- Seven chapter-like sections with previous/next navigation.
- A non-clickable chapter progress indicator during the story, plus a chapter-revisit menu at the end.
- Garden, library, and animal-corner interactions.
- A dentistry-themed tribute and interactive future-wish card.
- Twenty individually written wishes with session progress tracking; no need to open all wishes before continuing.
- A distance letter with a keep/open interaction.
- Final birthday celebration, balloons, and a revealable final note.
- Local image assets, richer paper-like frames, botanical flourishes, character micro-animations, responsive styling, and reduced-motion support.
- Distinct local character poses: the cockatiel with a letter and a cat resting on books, in addition to the original companion illustration.
- Optional audio player: add a licensed MP3 file named `birthday_music.mp3` inside `assets/` to show the player. Audio is not required to run the app.

## Project structure

```text
sister_birthday/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── assets/
    ├── animal_companions.webp
    ├── birthday_cake.png
    ├── dentistry_scene.png
    ├── dentistry_scene.svg
    ├── distance_scene.png
    ├── distance_scene.svg
    ├── garden_scene.png
    ├── garden_scene.svg
    ├── library_scene.png
    ├── library_scene.svg
    ├── parrot_letter.svg
    ├── parrot_letter.png
    ├── cat_books.svg
    ├── cat_books.png
    ├── botanical_corner.svg
    └── botanical_corner.png
```

PNG scene images are local renders of the editable SVG artwork. The new character and botanical SVGs also have same-named PNG renders for reliable display in the app's HTML image frames, so the deployed app does not depend on remote image URLs. The uploaded reference screenshot is intentionally excluded, because it includes a person; the yellow crest, orange cheek patches, and grey feathers guided the separate cockatiel illustrations.

## Run locally (Windows PowerShell)

1. Extract the ZIP.
2. In VS Code, choose **File → Open Folder** and select the extracted `sister_birthday` folder.
3. Open **Terminal → New Terminal** and run:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If PowerShell blocks environment activation, you can skip activation and run:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit normally opens a browser at `http://localhost:8501`.

## Deploy to GitHub and Streamlit Community Cloud

1. Create a new repository on GitHub.
2. Upload `app.py`, `requirements.txt`, `README.md`, `.gitignore`, and the entire `assets` folder. Keep `app.py` at repository root.
3. Commit the files.
4. Open https://share.streamlit.io/ and sign in with GitHub.
5. Create a new app and choose your repository and branch.
6. Set the main file path to `app.py`, then deploy.
7. Open the public `.streamlit.app` URL on a phone and check all seven chapters and the images.
8. If you later add `assets/birthday_music.mp3`, commit it to GitHub too; the app will then show the optional player.

### Troubleshooting

- **Missing image**: check spelling and capitalization; the `assets` folder must be committed with the app.
- **ModuleNotFoundError**: confirm Streamlit is listed in `requirements.txt`; redeploy after committing changes.
- **App shows old version**: wait for the Cloud deployment to finish, then refresh the public page.
- **Music player not shown**: no audio file is bundled. Add a track you have permission to use at `assets/birthday_music.mp3`.

## Visual refinement

The enhanced version adds botanical accents, textured paper-like panels, reusable image frames, subtle whole-character motion, small floating petals on the opening and final pages, and locally stored SVG character poses. CSS animations respect `prefers-reduced-motion`. The original seven chapters, letter text, wish collection, progress tracking, navigation, final-note reveal, and optional music player are retained.

## Testing status

The project was assembled with local assets and the Python source can be syntax-checked. Streamlit Cloud deployment and actual mobile browser rendering have not been performed from this environment; please run locally and verify the journey once before sharing the public link.
