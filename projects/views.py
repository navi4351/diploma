from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponseNotFound
from .models import Project, ContactPerson, PlacingPerson, ProjectStatus, Tag, ProjectTag
from django.views.generic import DeleteView
  
def index(request):
    project = Project.objects.all()
    return render(request, "index.html", {"project": project})

def createp(request):
    project = Project()
    return render(request, "create.html", {"project": project})

def create(request):
    project = Project()
    if request.method == 'POST':

        project.Name = request.POST.get('name')
        project.Objective = request.POST.get('objective')
        project.Description = request.POST.get('description')
        project.CreationDate = request.POST.get('creation_date')
        project.save()
    return HttpResponseRedirect('/')
    
        
def delete(request, id):
    try:
        project = Project.objects.get(id=id)
        project.delete()
        return HttpResponseRedirect("/")
    except Project.DoesNotExist:
        return HttpResponseNotFound("<h2>Project not found</h2>")

class ProjectDetailView(DeleteView):
    model = Project
    template_name = 'details_view.html'
    context_object_name = 'project'
