from django.contrib import admin

from .models import Category, Edition, Nominee


class NomineeInline(admin.TabularInline):
    model = Nominee
    extra = 0
    fields = ("position", "entry_type", "name", "subtitle", "description", "left_ranking_at", "image", "is_winner")
    ordering = ("entry_type", "position")


@admin.register(Edition)
class EditionAdmin(admin.ModelAdmin):
    list_display = ("year", "title", "is_published")
    list_filter = ("is_published",)
    search_fields = ("title", "year")
    ordering = ("-year",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "edition", "kind", "position")
    list_filter = ("edition", "kind")
    search_fields = ("name",)
    ordering = ("edition__year", "position")
    inlines = (NomineeInline,)


@admin.register(Nominee)
class NomineeAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "entry_type", "position", "left_ranking_at", "is_winner")
    list_filter = ("entry_type", "is_winner", "category__edition")
    search_fields = ("name", "subtitle", "category__name")
    ordering = ("category", "entry_type", "position")
