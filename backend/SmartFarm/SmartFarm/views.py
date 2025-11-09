from django.shortcuts import redirect


def home(request):
    """Redirect to dashboard."""
    return redirect('farm:dashboard')

