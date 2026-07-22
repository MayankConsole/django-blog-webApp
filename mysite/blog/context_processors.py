def account_summary(request):
    """
    Simplified context processor - no auth dependency.
    Returns empty dict for anonymous blog.
    """
    return {}
