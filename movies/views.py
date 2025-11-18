from django.shortcuts import get_object_or_404, redirect, render

from movies.forms import MovieForm
from movies.models import Movie

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies':movies})


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    
    return render(request, 'movie_detail.html', {'movie':movie})
    

def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
        
    else:
        form = MovieForm()
    return render(request, 'add_movie.html', {'form': form})

def update_movie(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm(instance=movie)
    return render(request, 'update_movie.html', {'form': form, 'movie': movie})

