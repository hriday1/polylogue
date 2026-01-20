import json
from pathlib import Path

from django.shortcuts import get_object_or_404, render

from .models import Flow, Progress

BASE_DIR = Path(__file__).resolve().parent.parent
CONTENT_PATH = BASE_DIR / "data" / "default_course.json"
STARTER_BOOK_PATH = BASE_DIR / "data" / "starter_book.json"


def home(request):
    flows = Flow.objects.all().order_by("created_at")
    return render(request, "home.html", {"flows": flows})


def load_course_data():
    with CONTENT_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_starter_book():
    with STARTER_BOOK_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def ensure_default_flows():
    default_flow, _ = Flow.objects.get_or_create(title="Starter Course", flow_type="default")
    starter_book, _ = Flow.objects.get_or_create(title="Starter Book", flow_type="default")
    Progress.objects.get_or_create(flow=default_flow)
    Progress.objects.get_or_create(flow=starter_book, level="paragraphs")
    return default_flow, starter_book


def starter_course(request):
    default_flow, _ = ensure_default_flows()
    progress = Progress.objects.get(flow=default_flow)
    data = load_course_data()
    level_items = data[progress.level]
    page_size = 5
    page_items = level_items[progress.index : progress.index + page_size]
    context = {
        "flow": default_flow,
        "progress": progress,
        "items": page_items,
        "has_prev": progress.index > 0,
        "has_next": progress.index + page_size < len(level_items),
        "level_label": progress.get_level_display(),
        "page_size": page_size,
    }
    return render(request, "course.html", context)


def course_next(request):
    default_flow, _ = ensure_default_flows()
    progress = Progress.objects.get(flow=default_flow)
    data = load_course_data()
    level_items = data[progress.level]
    page_size = 5
    if progress.index + page_size < len(level_items):
        progress.index += page_size
        progress.save(update_fields=["index", "updated_at"])
    return starter_course(request)


def course_back(request):
    default_flow, _ = ensure_default_flows()
    progress = Progress.objects.get(flow=default_flow)
    page_size = 5
    if progress.index >= page_size:
        progress.index -= page_size
        progress.save(update_fields=["index", "updated_at"])
    return starter_course(request)


def starter_book(request):
    _, book_flow = ensure_default_flows()
    progress = Progress.objects.get(flow=book_flow)
    data = load_starter_book()
    level_items = data["paragraphs"]
    page_size = 2
    page_items = level_items[progress.index : progress.index + page_size]
    context = {
        "flow": book_flow,
        "progress": progress,
        "items": page_items,
        "has_prev": progress.index > 0,
        "has_next": progress.index + page_size < len(level_items),
        "level_label": "Starter Book",
        "page_size": page_size,
    }
    return render(request, "course.html", context)


def book_next(request):
    _, book_flow = ensure_default_flows()
    progress = Progress.objects.get(flow=book_flow)
    data = load_starter_book()
    level_items = data["paragraphs"]
    page_size = 2
    if progress.index + page_size < len(level_items):
        progress.index += page_size
        progress.save(update_fields=["index", "updated_at"])
    return starter_book(request)


def book_back(request):
    _, book_flow = ensure_default_flows()
    progress = Progress.objects.get(flow=book_flow)
    page_size = 2
    if progress.index >= page_size:
        progress.index -= page_size
        progress.save(update_fields=["index", "updated_at"])
    return starter_book(request)
