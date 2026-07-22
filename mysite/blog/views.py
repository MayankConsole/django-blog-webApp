from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Post
from .forms import CommentForm
from django.views.generic import ListView
from .forms import EmailPostForm
# from django.core.mail import send_mail
from django.db.models import Count, Q
from django.conf import settings
from .models import Post
from django.urls import reverse



def post_list(request, category_slug=None):
    post_list = Post.published.all()
    category = None

    if category_slug:
        from .models import Category
        category = get_object_or_404(Category, slug=category_slug)
        post_list = post_list.filter(category=category)

    # pagination with 3 posts per page
    paginator = Paginator(post_list, 3)
    page_number = request.GET.get('page', 1)

    try:
        posts = paginator.page(page_number)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    latest_posts = Post.published.order_by('-publish')[:3] 

    return render(request, 'blog/post/list.html', {
        'posts': posts,
        'page_obj': posts,
        'category': category,
        'latest_posts': latest_posts,
    })

def post_detail(request, post):
    post = get_object_or_404(Post.published, slug=post)
    # List of active comments for this post
    comments = post.comments.filter(active=True)
    # Form for users to comment
    form = CommentForm()
    # List of similar posts (same category)
    similar_posts = Post.published.filter(
        category=post.category
    ).exclude(id=post.id).order_by('-publish')[:4]
    latest_posts = Post.published.order_by('-publish')[:3]
    return render(
        request, 'blog/post/detail.html',
        {
            'post': post,
            'comments': comments,
            'form': form,
            'similar_posts': similar_posts,
            'latest_posts': latest_posts,
            'post_url': request.build_absolute_uri(post.get_absolute_url()),
        }
    )


def post_search(request):
    query = request.GET.get('q', '').strip()
    posts = Post.published.all()

    if query:
        words = [w for w in query.split() if w]
        for word in words:
            posts = posts.filter(
                Q(title__icontains=word) |
                Q(body__icontains=word)
            )

    paginator = Paginator(posts, 3)
    page_number = request.GET.get('page', 1)

    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    latest_posts = Post.published.order_by('-publish')[:3]

    return render(
        request,
        'blog/post/search_results.html',
        {
            'query': query,
            'posts': page_obj,
            'page_obj': page_obj,
            'latest_posts': latest_posts,
        },
    )

class PostListView(ListView):
    """
    Alternative post list view
    """
    queryset = Post.published.all()
    context_object_name = 'posts'
    paginate_by = 3
    template_name = 'blog/post/list.html'


# Deprecated server-side email share kept for reference, not used
# def post_share_legacy(request, post_id):
#     post = get_object_or_404(Post, id=post_id, status=Post.Status.PUBLISHED)
#     sent = False
#     if request.method == 'POST':
#         form = EmailPostForm(request.POST)
#         if form.is_valid():
#             cd = form.cleaned_data
#             post_url = request.build_absolute_uri(post.get_absolute_url())
#             subject = f"{cd['name']} recommends you read {post.title}"
#             message = f"Read {post.title} at {post_url}\n\n{cd['name']}\'s comments: {cd['comments']}"
#             # send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [cd['to']])
#             sent = True
#     else:
#         form = EmailPostForm()
#     return render(request, 'blog/post/share.html', {
#         'post': post,
#         'form': form,
#         'sent': sent
#     })

def post_share(request, post_id):
    # Retrieve post by id
    post = get_object_or_404(
        Post,
        id=post_id,
        status=Post.Status.PUBLISHED
    )
    sent = False
    if request.method == 'POST':
        # Form was submitted
        form = EmailPostForm(request.POST)
        if form.is_valid():
        # Form fields passed validation
            cd = form.cleaned_data
            post_url = request.build_absolute_uri(
        post.get_absolute_url()
        )
        subject = (
            f"{cd['name']} ({cd['email']}) "
            f"recommends you read {post.title}"
        )
        message = (
            f"Read {post.title} at {post_url}\n\n"
            f"{cd['name']}\'s comments: {cd['comments']}"
        )
        send_mail(
            subject=subject,
            message=message,
            from_email=None,
            recipient_list=[cd['to']]
        )
        sent = True
        # ... send email
    else:
        form = EmailPostForm()
    return render(
        request,
        'blog/post/share.html',
        {
            'post': post,
            'form': form,
            'sent':sent
        }
    )

@require_POST
def post_comment(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        status=Post.Status.PUBLISHED
    )
    comment = None
    form = CommentForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
    return render(
        request,
        'blog/post/comment.html',
        {
            'post': post,
            'form': form,
            'comment': comment
        }
    )

def post_share(request, post_id):
    # Share view: renders social share links and mailto only.
    post = get_object_or_404(Post, id=post_id, status=Post.Status.PUBLISHED)
    post_url = request.build_absolute_uri(post.get_absolute_url())
    return render(request, 'blog/post/share.html', {
        'post': post,
        'post_url': post_url,
    })
