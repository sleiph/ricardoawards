from django.shortcuts import get_object_or_404, redirect, render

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
    if request.method == "POST":
        requested_reveal = request.POST.get("reveal_winner", "")
        if requested_reveal.isdecimal():
            has_winner = categories.filter(
                pk=int(requested_reveal),
                entries__entry_type="nominee",
                entries__is_winner=True,
            ).exists()
            if has_winner:
                revealed_categories = set(request.session.get("revealed_winner_categories", []))
                revealed_categories.add(int(requested_reveal))
                request.session["revealed_winner_categories"] = sorted(revealed_categories)
                return redirect(f"{selected_edition.get_absolute_url()}#category-{requested_reveal}")
        return redirect(selected_edition.get_absolute_url())

    revealed_categories = set(request.session.get("revealed_winner_categories", []))
    for category in categories:
        entries = list(category.entries.all())
        category.nominees = [entry for entry in entries if entry.entry_type == "nominee"]
        category.honorable_mentions = [entry for entry in entries if entry.entry_type == "honorable"]
        category.winner_defined = any(entry.is_winner for entry in category.nominees)
        category.revealed = category.winner_defined and category.pk in revealed_categories
    return render(request, "awards/edition.html", {"edition": selected_edition, "categories": categories})
