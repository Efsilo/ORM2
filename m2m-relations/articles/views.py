from django.shortcuts import render
from .models import Article


def articles_list(request):
    template = 'articles/news.html'

    articles = Article.objects.all().prefetch_related(
        'articlesection_set__section'
    ).order_by('-published_at')

    context = {
        'articles': articles,
    }

    return render(request, template, context)