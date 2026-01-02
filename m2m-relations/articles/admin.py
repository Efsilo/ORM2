from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Section, ArticleSection


class ArticleSectionInlineFormset(BaseInlineFormSet):
    def clean(self):
        main_sections_count = 0

        for form in self.forms:
            if form.cleaned_data.get('DELETE') != True:
                if form.cleaned_data.get('is_main'):
                    main_sections_count += 1

        if main_sections_count == 0:
            raise ValidationError('Необходимо указать один основной раздел')
        elif main_sections_count > 1:
            raise ValidationError('Может быть только один основной раздел')

        return super().clean()


class ArticleSectionInline(admin.TabularInline):
    model = ArticleSection
    formset = ArticleSectionInlineFormset
    extra = 1


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_at']
    list_filter = ['published_at']
    search_fields = ['title', 'text']
    inlines = [ArticleSectionInline]

    def get_sections_display(self, obj):
        return ", ".join([section.name for section in obj.sections.all()])
    get_sections_display.short_description = "Разделы"
