from django.shortcuts import render
from . import util
from markdown2 import markdown
from django.http import HttpResponseRedirect
from django.urls import reverse
from random import choice
from markdown2 import markdown



def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    entryContent = util.get_entry(title)
    if entryContent is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Entry not found."
        })
    
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": markdown(entryContent)
    })
    
    

def search(request):
    query = request.GET.get("q", "")
    if not query:
        return render(request, "encyclopedia/error.html", {
            "message": "Search query cannot be empty."
        })
        
    entries = util.list_entries()
    for entry in entries:
        if entry.lower() == query.lower():
            content = util.get_entry(entry)
            if content:
                return render(request, "encyclopedia/entry.html", {
                "title": entry,
                "content": markdown(content)
            })
    substring = [entry for entry in entries if query.lower() in entry.lower()]
    if substring: 
        return render(request, "encyclopedia/search.html", {
            "entries": substring,
            "query": query
        })
     
    return render(request, "encyclopedia/error.html", {
        "message": "No entries found."
    })
        

def create(request):
    if request.method == "GET":
        return render(request, "encyclopedia/create.html")

    title = request.POST.get("title", "").strip()
    content = request.POST.get("content", "").strip()

   
    if not title or not content:
        return render(request, "encyclopedia/error.html", {
            "message": "Both title and content are required."
        })


    if util.get_entry(title):
        return render(request, "encyclopedia/error.html", {
            "message": f"The page '{title}' already exists."
        })

    util.save_entry(title, content)
    return HttpResponseRedirect(reverse("entry", args=[title]))

def edit(request, title):
    
    if request.method =="GET":
        return render(request, "encyclopedia/edit.html", {
            "title": title,
            "content": util.get_entry(title)
        })
    elif request.method == "POST":
        content = request.POST.get("content")
        util.save_entry(title, content)
        return HttpResponseRedirect(reverse("entry", args=[title]))
    
def random(request):
    entries = util.list_entries()
    entry = choice(entries)
    content = util.get_entry(entry)

    return render(request, "encyclopedia/entry.html", {
        "title": entry,
        "content": markdown(content)
    })

