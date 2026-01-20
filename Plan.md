# Polylogue MVP Plan

## Vision
Polylogue teaches language comprehension by progressively increasing difficulty from letters to paragraphs, emphasizing exposure and repeated context over translation. The MVP focuses on a single user flow, persistent progress, and a simple content pipeline, with an Android WebView wrapper planned after the web app is stable.

## MVP Goals
- Deliver a local web app with a complete learning flow and persistent progress.
- Support two flows: a default app flow and user-uploaded PDF flows.
- Keep UI simple, responsive, and fast to iterate.

## Scope
### In Scope (MVP)
- Single user, no login.
- Default flow: English letters, words, phrases, sentences, paragraphs.
- Starter book: a short built-in text source for paragraph-level practice.
- PDF upload flow: extract plain text, convert into learning chunks, and expose as a separate flow in the left panel.
- Progress tracking per flow with resume-at-last-position.
- Word tap reveals Hindi translation (no audio in MVP).
- User notes per word (simple text field stored in SQLite).
- Comfort checkpoints at transitions (words -> phrases -> sentences -> paragraphs) with option to continue current level.
- Translation toggle for full page view.

### Out of Scope (MVP)
- User authentication and multi-user accounts.
- Audio playback and pronunciation.
- Layout-accurate PDF rendering.
- Offline-first or sync features.

## User Flow
1) Launch app -> choose flow from left panel (default flow or a PDF flow).
2) For default flow, start at letters; PDF flows start at word-level chunks.
3) Show 5 items per page with Next/Back navigation.
4) Progress is saved only on Next/Back.
5) Tap a word to see Hindi translation and a note field.
6) At transition points, ask comfort level; continue current level if needed.
7) User can toggle full translation view.

## Content Plan
### Static Content (JSON)
- English alphabet list and Hindi phonetic hints.
- Word list (starter words).
- Phrases, sentences, and a starter book.

### Dynamic Content (SQLite)
- Flow progress (current level, page index, comfort checkpoints).
- Word notes by user.
- PDF upload metadata (filename, processing state).
- Extracted text chunks for each PDF flow.

## Data Model (Draft)
- Flow: id, type (default|pdf), title, status
- Progress: flow_id, level, index, updated_at
- Note: word_key, note_text
- Pdf: id, filename, state, created_at
- ContentChunk: flow_id, level, position, text

## Routing and Pages (Draft)
- / : home with flow selection + resume
- /flow/<id> : main learning screen
- /flow/<id>/next : advance and save
- /flow/<id>/back : back and save
- /flow/<id>/translation-toggle : toggle full translation
- /word/<id>/note : create/update note
- /pdf/upload : upload form
- /pdf/<id>/status : processing state

## PDF Processing (MVP)
- Accept PDF, extract plain text.
- Normalize text: remove extra whitespace, split by paragraphs and sentences.
- Chunk into words/phrases/sentences/paragraphs.
- Store as ContentChunk for a new flow.

## Android WebView (Phase 1.5)
- WebView wrapper loading the web app.
- No native features required.

## Milestones
1) Project setup (Django + HTMX, static layout, basic routes).
2) Default flow data + progression logic.
3) Progress persistence (SQLite).
4) Word translation reveal + notes.
5) PDF upload and background processing.
6) Starter book integration.
7) MVP polish and local run instructions.

## Next Steps After MVP
- User authentication and profiles.
- Audio for pronunciation.
- Layout-accurate PDF rendering.
- Personalized spaced repetition.
- Multi-language pairs.
