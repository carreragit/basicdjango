from django.shortcuts import redirect, render
from django.http import HttpResponse, JsonResponse
from .models import Proyectos
from .forms import CrearNuevoProyectoForm

# Create your views here.
def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')

def proyectos_list(request):
    proyectos = Proyectos.objects.all()
    return render(request, 'proyectos.html', {
        'proyectos': proyectos
    })



def crear_proyecto(request):
    if request.method == 'GET':
        return render(request, 'crear_proyecto.html', {
        'form': CrearNuevoProyectoForm()
    })
    else:
        Proyectos.objects.create( nombre=request.POST['nombre_proyecto'], # mapeo al form, no al modelo
                                 descripcion=request.POST['descripcion_proyecto']) # uso los nombre de las variables del form
        return redirect('proyectos_list')