from django.shortcuts import render, redirect, get_object_or_404
from .models import NewsArticle
from .forms import NewsArticleForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.urls import reverse

def create_article(request):
    if request.method == 'POST':
        form = NewsArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.save()
            return redirect('news_detail', article_id=article.id)
    else:
        form = NewsArticleForm()
    return render(request, 'news/article_form.html', {'form': form})

def edit_article(request, article_id):
    article = get_object_or_404(NewsArticle, pk=article_id)
    if request.method == 'POST':
        form = NewsArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('news_detail', article_id=article.id)
    else:
        form = NewsArticleForm(instance=article)
    return render(request, 'news/article_form.html', {'form': form})

def delete_article(request, article_id):
    article = get_object_or_404(NewsArticle, pk=article_id)
    if request.method == 'POST':
        article.delete()
        return HttpResponseRedirect(reverse('news_list'))
    return render(request, 'news/article_confirm_delete.html', {'article': article})

def news_list(request):
    articles = NewsArticle.objects.all().order_by('-created_at')  # Sort articles by creation date
    return render(request, 'news/news_list.html', {'articles': articles})

def news_detail(request, article_id):
    article = get_object_or_404(NewsArticle, pk=article_id)
    return render(request, 'news/news_detail.html', {'article': article})

def home(request):
    # Optionally, display the latest news article or redirect to news list
    articles = NewsArticle.objects.all().order_by('-created_at')[:5]  # Display the 5 latest articles
    return render(request, 'news/home.html', {'articles': articles})
