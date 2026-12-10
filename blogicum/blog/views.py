from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


def index(request):
    template_name = 'blog/index.html'

    post_list = (
        Post.objects.select_related('category', 'author', 'location')
        .filter(
            pub_date__lte=timezone.now(),
            is_published=True,
            category__is_published=True,
        )
        .order_by('-pub_date')[:5]
    )

    context = {'post_list': post_list}

    return render(request, template_name, context)


def post_detail(request, id):
    template_name = 'blog/detail.html'

    post = get_object_or_404(
        Post.objects.select_related(
            'category',
            'author',
            'location',
        ).filter(
            pub_date__lte=timezone.now(),
            is_published=True,
            category__is_published=True,
        ),
        pk=id,
    )

    context = {'post': post}

    return render(request, template_name, context)


def category_posts(request, category_slug):
    template_name = 'blog/category.html'

    category = get_object_or_404(
        Category.objects.filter(is_published=True),
        slug=category_slug
    )

    post_list = (
        Post.objects.select_related('category', 'author', 'location')
        .filter(
            pub_date__lte=timezone.now(),
            is_published=True,
            category__slug=category_slug,
        )
    )

    context = {
        'category': category,
        'post_list': post_list,
    }

    return render(request, template_name, context)
