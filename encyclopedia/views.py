from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.utils.text import slugify
import markdown2,random
from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def show_entry(request,title):
    content = util.get_entry(title)
    if content is  None:
        return render(request,"encyclopedia/error.html",{
            "title" : title
        })
    html_content = markdown2.markdown(content)
    return render(request,"encyclopedia/entry.html", {
            "title" : title,
            "content" : html_content
        })
def search(request):
    q = request.GET.get("q","")
    for entry in util.list_entries():
        if q.lower() == entry.lower():
            return redirect("show_entry",entry)
    
    results = []
    for entry in util.list_entries():
        if q.lower() in entry.lower():
            results.append(entry)
    if q and  not results:
        return render(request,"encyclopedia/error.html",{
            "title" : q
        })

    return render(request,"encyclopedia/search.html",{
        "results" : results,
        "q" : q
    })
        
def create_new(request):
    if request.method == "POST":
        title = request.POST.get("title","").strip()
        content = request.POST.get("content","").strip()
        if not title:
            return render(request,"encyclopedia/new.html",{
                "message" : "Title cannot be empty  ",
                "title" : title,
                "content" :content
            })
        
        if util.get_entry(title) is not None:
            return render(request,"encyclopedia/new.html",{
                "message" :"An entry with these title Already exists. ",
                "title" : title,
                "content" : content
            })
        
        util.save_entry(title,content)
        return redirect("show_entry",title)
    return render(request,"encyclopedia/new.html")

def edit_entry(request,title):
    content = util.get_entry(title)
    if content is None:
        return render(request,"encyclopedia/error.html",{
            "title" : title
        })
    
    if request.method == "POST":
        new_content = request.POST.get("content","").strip()
        util.save_entry(title,new_content)
        return redirect("show_entry",title)

    return render(request,"encyclopedia/edit.html",{
        "title" : title,
        "content" : content
    })

def random_view(request):
    entries = util.list_entries()
    if not entries:
        return render(request,"encylopedia/error.html",{
            "title" : title
        })
    title = random.choice(entries)
    return redirect("show_entry",title)

