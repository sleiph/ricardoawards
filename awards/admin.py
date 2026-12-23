from django import forms
from django.contrib import admin, messages
from django.db import transaction
from django.db.models import Max
from django.template.response import TemplateResponse
from django.http import HttpResponseRedirect

from .models import Category, Edition, Nominee


class CopyCategoriesForm(forms.Form):
    target_year = forms.IntegerField(label="Ano de destino", min_value=1900, max_value=9999)


class NomineeInline(admin.TabularInline):
    model = Nominee
    extra = 0
    fields = ("position", "entry_type", "name", "subtitle", "description", "added_at", "left_ranking_at", "image", "is_winner")
    ordering = ("entry_type", "position")


@admin.register(Edition)
class EditionAdmin(admin.ModelAdmin):
    list_display = ("year", "title", "is_published")
    list_filter = ("is_published",)
    search_fields = ("title", "year")
    ordering = ("-year",)
    actions = ("copy_categories",)

    def has_add_category_permission(self, request):
        return request.user.has_perm("awards.add_category")

    @admin.action(description="Copiar categorias para outro ano", permissions=["add_category"])
    def copy_categories(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Selecione exatamente uma edição de origem.", messages.ERROR)
            return None
        source = queryset.get()

        if "apply" in request.POST:
            form = CopyCategoriesForm(request.POST)
            if form.is_valid():
                year = form.cleaned_data["target_year"]
                if year == source.year:
                    form.add_error("target_year", "O ano de destino deve ser diferente do ano de origem.")
                else:
                    created, skipped = self._copy_categories(source, year)
                    msg = f"{created} categoria(s) copiada(s) de {source.year} para {year}."
                    if skipped:
                        msg += f" {skipped} já existia(m) no destino e foi(ram) ignorada(s)."
                    self.message_user(request, msg, messages.SUCCESS)
                    return HttpResponseRedirect(request.get_full_path())
        else:
            form = CopyCategoriesForm(initial={"target_year": source.year + 1})

        context = {
            **self.admin_site.each_context(request),
            "title": "Copiar categorias para outro ano",
            "opts": self.model._meta,
            "source": source,
            "category_count": source.categories.count(),
            "form": form,
            "action_checkbox_name": admin.helpers.ACTION_CHECKBOX_NAME,
        }
        return TemplateResponse(request, "admin/awards/copy_categories.html", context)

    @staticmethod
    @transaction.atomic
    def _copy_categories(source, year):
        target, _ = Edition.objects.get_or_create(year=year)
        existing = set(target.categories.values_list("name", flat=True))
        next_position = (target.categories.aggregate(m=Max("position"))["m"] or 0) + 1
        created = skipped = 0
        for category in source.categories.order_by("position", "name"):
            if category.name in existing:
                skipped += 1
                continue
            Category.objects.create(edition=target, name=category.name, kind=category.kind, position=next_position)
            next_position += 1
            created += 1
        return created, skipped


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
