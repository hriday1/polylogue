# Polylogue

Polylogue is a language learning app that helps you build comprehension step by step, moving from letters to paragraphs. The MVP focuses on a single-user learning flow and persistent progress, with support for learning from a built-in course or a user-uploaded PDF.

## MVP Features
- Single user, no login
- Default learning flow: letters -> words -> phrases -> sentences -> paragraphs
- Starter book for paragraph-level practice
- Tap words to reveal Hindi translation
- Add personal notes per word
- Progress saved per flow (resume from last position)
- PDF upload creates a separate learning flow

## Tech Stack
- Django
- HTMX
- SQLite (progress and notes)
- JSON (static content)

## Local Setup
1) Create and activate a virtual environment
2) Install dependencies
3) Run migrations
4) Start the development server

## How It Works
- Choose a flow from the left panel
- Each page shows 5 items with Next/Back navigation
- Progress saves on Next/Back
- Tap a word to reveal the Hindi translation and add a note
- Use the translation toggle to reveal the full page

## PDF Flow (MVP)
- Upload a simple English PDF
- The app extracts plain text, chunks it into learning units, and creates a new flow
- Processing runs in the background and appears in the left panel when ready

## Roadmap
- Audio pronunciation
- User accounts
- Layout-accurate PDF rendering
- Multi-language pairs
- Android WebView wrapper
