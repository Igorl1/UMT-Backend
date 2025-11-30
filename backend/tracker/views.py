from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.conf import settings
import requests
from tracker.models import Media
from django.views.generic.base import View
from tracker.forms import MediaForm
from django.http.response import HttpResponseRedirect
from django.urls.base import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt


@method_decorator(login_required, name="dispatch")
class MediaListView(View):
    """
    Display a list of media items for the current user.

    This view retrieves only Media objects created by the logged-in user
    and renders them in a list format for the user to browse.
    """

    def get(self, request, *args, **kwargs):
        media = Media.objects.filter(user=request.user)
        context = {
            "media": media,
        }  # Dictionary to pass data to the template
        return render_frontend_template("tracker/media_list.html", context)


@method_decorator(login_required, name="dispatch")
class MediaAddView(View):
    """
    Handle creation of new media items for the current user.

    GET: Display an empty MediaForm for user input.
    POST: Process form submission and save new media to database with current user.
    """

    def get(self, request, *args, **kwargs):
        context = {
            "form": MediaForm(),
        }
        return render_frontend_template("tracker/add_media.html", context)

    @method_decorator(csrf_exempt)
    def post(self, request, *args, **kwargs):
        form = MediaForm(request.POST)
        if form.is_valid():
            media = form.save(commit=False)  # Don't save to database yet
            media.user = request.user  # Assign the current user
            media.save()  # Now save with user assigned
            return HttpResponseRedirect(reverse_lazy("tracker:tracker_home"))


@method_decorator(login_required, name="dispatch")
class MediaEditView(View):
    """
    Handle editing of existing media items.

    GET: Display a MediaForm pre-filled with the media's current data.
    POST: Process form submission and update media in database.
    """

    def get(self, request, pk, *args, **kwargs):
        media = get_object_or_404(Media, pk=pk)
        form = MediaForm(instance=media)
        context = {
            "form": form,
            "media": media,
        }
        return render_frontend_template("tracker/edit_media.html", context)

    @method_decorator(csrf_exempt)
    def post(self, request, pk, *args, **kwargs):
        media = get_object_or_404(Media, pk=pk)
        form = MediaForm(request.POST, instance=media)
        if form.is_valid():
            media = form.save()
            media.save()
            return HttpResponseRedirect(reverse_lazy("tracker:tracker_home"))


@method_decorator(login_required, name="dispatch")
class MediaDeleteView(View):
    """
    Handle deletion of media items.

    GET: Display confirmation page for media deletion.
    POST: Delete the specified media item from the database.
    """

    def get(self, request, pk, *args, **kwargs):
        media = Media.objects.get(pk=pk)
        context = {
            "media": media,
        }
        return render_frontend_template("tracker/delete_media.html", context)

    @method_decorator(csrf_exempt)
    def post(self, request, pk, *args, **kwargs):
        media = Media.objects.get(pk=pk)
        media.delete()
        return HttpResponseRedirect(reverse_lazy("tracker:tracker_home"))


# Helper to fetch and render HTML from the frontend server
def render_frontend_template(relative_path: str, context: dict):
    base = settings.FRONTEND_BASE_URL.rstrip("/")
    url = f"{base}/{relative_path}"
    try:
        resp = requests.get(url, timeout=settings.FRONTEND_TIMEOUT_SECONDS)
        resp.raise_for_status()
    except requests.RequestException:
        return HttpResponse("Frontend unavailable", status=502)

    # Basic server-side interpolation: inject minimal context keys if present
    html = resp.text
    # Simple replacements (optional). For real templating, the frontend should render.
    # Here we just return the HTML as-is.
    return HttpResponse(html)
