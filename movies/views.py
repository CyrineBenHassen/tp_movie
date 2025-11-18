from django.shortcuts import render

from movies.models import Movie

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies':movies})


def movie_detail(request, pk):
    

