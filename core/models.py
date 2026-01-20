from django.db import models


class Flow(models.Model):
    FLOW_TYPES = [
        ("default", "Default"),
        ("pdf", "PDF"),
    ]

    title = models.CharField(max_length=200)
    flow_type = models.CharField(max_length=20, choices=FLOW_TYPES, default="default")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.flow_type})"


class Progress(models.Model):
    LEVELS = [
        ("letters", "Letters"),
        ("words", "Words"),
        ("phrases", "Phrases"),
        ("sentences", "Sentences"),
        ("paragraphs", "Paragraphs"),
    ]

    flow = models.ForeignKey(Flow, on_delete=models.CASCADE)
    level = models.CharField(max_length=20, choices=LEVELS, default="letters")
    index = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.flow.title}: {self.level} @ {self.index}"


class Note(models.Model):
    flow = models.ForeignKey(Flow, on_delete=models.CASCADE, null=True, blank=True)
    word = models.CharField(max_length=100)
    note_text = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("flow", "word")

    def __str__(self):
        return f"{self.word}"
