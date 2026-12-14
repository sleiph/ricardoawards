from django.shortcuts import get_object_or_404, render

from .models import Edition


def home(request):
    editions = Edition.objects.filter(is_published=True).prefetch_related("categories")
    return render(request, "awards/home.html", {"editions": editions})


def edition(request, year):
    selected_edition = get_object_or_404(
        Edition.objects.filter(is_published=True).prefetch_related("categories__entries"),
        year=year,
    )
    categories = selected_edition.categories.all()
    for category in categories:
        entries = list(category.entries.all())
        category.nominees = [entry for entry in entries if entry.entry_type == "nominee"]
        category.honorable_mentions = [entry for entry in entries if entry.entry_type == "honorable"]
        category.left_ranking_entries = [entry for entry in entries if entry.entry_type == "left_ranking"]
        category.winner_defined = any(entry.is_winner for entry in category.nominees)
    return render(request, "awards/edition.html", {"edition": selected_edition, "categories": categories})
