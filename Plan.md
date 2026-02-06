# Polylogue MVP Plan

## 1) Product Goal
Build a basic working prototype that helps a Hindi speaker learn English by moving from:
1. Alphabet sounds
2. Single words
3. Two-word phrases
4. Sentences
5. Paragraphs

The learning method is gradual exposure: show limited items, provide optional translation help, and ask comfort before advancing to harder content.

## 2) Language Pair for MVP
- Target language: English
- Known language: Hindi
- Future-ready design: keep model fields generic so later we can support other pairs.

## 3) Current Codebase Status (Already Present)
The repository already has a Django base with:
- Yellow + navy themed UI
- Home screen + sidebar layout
- Starter course flow and starter book flow
- 5-item pagination for course content
- Manual Hindi reveal per item
- SQLite models: `Flow`, `Progress`, `Note`

Missing key behavior for the requested MVP:
- Language selection step (currently fixed content)
- Comfort checkpoints between levels
- Adaptive repetition when learner is not comfortable
- Sentence/paragraph interaction by tapping words
- Full-page translation toggle
- Personal note + word origin UI
- Alphabet pronunciation audio
- PDF upload-to-learning pipeline

## 4) MVP Scope (What We Will Build First)
### In Scope
- Single learner, local app, no auth
- Onboarding screen with fixed choice for now:
  - "I want to learn: English"
  - "I already know: Hindi"
- Progressive learning path:
  - Letters (5 at a time, with pronunciation audio)
  - Words
  - Phrases
  - Sentences
  - Paragraphs
- Comfort check at level transitions:
  - "Ready for next level?" Yes / Need more practice
- If not ready:
  - Serve extra/repeated content in same level
- Sentence/paragraph mode:
  - Hindi hidden by default
  - Tap word to reveal Hindi + audio + note/origin info
- Page-level "Show full translation" toggle
- Basic note-taking per word
- PDF upload entry point and processing plan (minimal first pass)

### Out of Scope for Immediate Prototype
- Multi-user accounts
- Advanced spaced repetition algorithm
- Highly accurate etymology engine
- Perfect PDF layout preservation
- Mobile app packaging

## 5) MVP Experience Flow
1. User opens app and sees onboarding.
2. User selects English target + Hindi known language.
3. User starts course.
4. Sidebar shows current level and progress.
5. Main screen shows 5 items.
6. User clicks `Next` through pages.
7. At a level boundary, app asks comfort check.
8. If user is not comfortable, app keeps learner in current level and injects additional/repeated items.
9. Once comfortable, app advances to next level.
10. In sentence/paragraph levels, user can:
   - Tap individual words for translation/audio/note/origin
   - Toggle full-page Hindi translation on/off

## 6) Data/Model Plan
Keep existing models and extend them in small steps:
- `Flow`: keep as course container (`default` / `pdf`)
- `Progress` (extend):
  - `level`, `index`, `is_comfortable`, `transition_prompt_seen`
- `Note` (extend):
  - `word`, `note_text`, `origin_text`
- New `WordMeta` (planned):
  - `english_word`, `hindi_translation`, `audio_path`, `origin_text`
- New `ContentChunk` (planned):
  - `flow`, `level`, `position`, `english_text`, `hindi_text`, `token_json`

## 7) Step-by-Step Build Plan (Piece by Piece)
### Phase 0: Documentation + alignment (this commit)
- Rewrite `Plan.md`
- Update `README.md` with install + run + MVP goals

### Phase 1: Onboarding + fixed language pair
- Add onboarding route/template
- Save selected pair in session (English/Hindi only for now)
- Redirect into starter course

### Phase 2: Progression engine upgrades
- Add level transition logic
- Add comfort checkpoint UI
- Add "repeat current level" branch
- Keep paging at 5 items

### Phase 3: Sentence/paragraph interaction
- Tokenize sentence/paragraph content into clickable words
- Add per-word popover/panel:
  - Hindi
  - Audio button (placeholder or generated files)
  - Personal note
  - Word origin text
- Add full-translation toggle for page

### Phase 4: Audio for alphabets (minimum viable)
- Add static audio files or TTS-generated files for A-Z
- Play audio on click

### Phase 5: PDF starter pipeline
- Upload PDF
- Extract text
- Split to words/phrases/sentences/paragraphs
- Create a new `Flow` and chunks

### Phase 6: Stabilize and run locally
- Add smoke tests for routes and progression state
- Validate `python manage.py runserver` flow end-to-end
- Demo-ready basic prototype

## 8) Tomorrow Morning Prototype Target
A "basic working prototype" means:
- App runs locally
- User can start with English/Hindi selection
- User can progress across levels with comfort checks
- User can reveal translation per word and page-level translation for sentence/paragraph screens
- Notes work for tapped words
- Alphabet audio works at least for A-Z
- PDF can be uploaded and queued with at least simple parsed output

## 9) Immediate Next Steps (After This Plan)
1. Implement onboarding screen and route wiring.
2. Add comfort checkpoint state in `Progress`.
3. Implement adaptive repeat logic for words/phrases/sentences.
4. Upgrade sentence/paragraph template to word-level taps.
5. Add audio assets and play controls for letters.
