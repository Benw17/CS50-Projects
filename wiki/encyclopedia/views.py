from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest, Http404
from django.views.decorators.csrf import csrf_protect, CsrfViewMiddleware
import entries
import markdown2
import random
from . import util

@csrf_protect
def index(request):
    if request.method == "GET":

        if request.GET.get('q'):
            query = request.GET.get('q')
            similar = []

            for entry in util.list_entries():

                if query.lower() in entry.lower():
                    similar.append(entry)

                if query.lower() == entry.lower():
                    return load_page(request, entry)

            return render(request, "encyclopedia/index.html", {
                        "entries" : similar,
            })

        return render(request, "encyclopedia/index.html", {
            "entries": util.list_entries()
        })

@csrf_protect
def create(request): # Needs more checking.
    if request.method == "POST":
        entry_attempt = request.POST.get('title')
        description = request.POST.get('description')

        for entry in util.list_entries():
            if entry.lower() == entry_attempt.lower():
                return render(request, "encyclopedia/create.html",
                {
                    "message" : "Error, title already exists",
                })
        else:
            content = "#" + entry_attempt + "\n" + description # Bad Logic I think. TODO
            util.save_entry(entry_attempt, content)

            return redirect(f"/wiki/{ entry_attempt }")

    return render(request, "encyclopedia/create.html")

def load_page(request, title):

    if util.get_entry(title) is None:
        raise Http404("Page Not Found")

    md_file = util.get_entry(title)
    html = markdown2.markdown(md_file)

    return render(request, "encyclopedia/pages.html",{
        "get_wiki" : html,
        "title" : title,
    })

def random_entry(request):
    entries = util.list_entries()
    rand = random.choice(entries)

    return load_page(request, rand)

@csrf_protect
def edit_page(request, title):
    if request.method == "GET":
        md_file = util.get_entry(title)

        return render(request, "encyclopedia/edit.html",{
            "get_wiki" : md_file,
            "title" : title,
        })

    elif request.method == "POST":
        content = request.POST.get('content')
        util.save_entry(title, content)

        return redirect(f"/wiki/{title}")

    else:
        return Http404("Error Editing File")
