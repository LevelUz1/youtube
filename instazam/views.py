
from django.shortcuts import render, redirect
from django.db.models import Q

from .models import Video, Photo, Music, File


def home(request):
    return render(request, 'home.html')


# VIDEO
def video_list(request):
    search = request.GET.get('search', '')

    videos = Video.objects.all()

    if search:
        videos = videos.filter(title__icontains=search)

    return render(request, 'video.html', {
        'videos': videos,
        'search': search
    })


def create_video(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        video = request.FILES.get('video')

        if title and video:
            Video.objects.create(title=title, video=video)
            return redirect('videos')

    return render(request, 'create_video.html')


# MUSIC
def music_list(request):
    search = request.GET.get('search', '')

    music = Music.objects.all()

    if search:
        music = music.filter(title__icontains=search)

    return render(request, 'music.html', {
        'music': music,
        'search': search
    })


def create_music(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        music = request.FILES.get('music')

        if title and music:
            Music.objects.create(title=title, music=music)
            return redirect('music')

    return render(request, 'create_music.html')


# PHOTO
def photo_list(request):
    search = request.GET.get('search', '')

    photos = Photo.objects.all()

    if search:
        photos = photos.filter(title__icontains=search)

    return render(request, 'photo.html', {
        'photos': photos,
        'search': search
    })


def create_photo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        photo = request.FILES.get('photo')

        if title and photo:
            Photo.objects.create(title=title, photo=photo)
            return redirect('photos')

    return render(request, 'create_photo.html')


# FILE
def file_list(request):
    search = request.GET.get('search', '')

    files = File.objects.all()

    if search:
        files = files.filter(title__icontains=search)

    return render(request, 'file.html', {
        'files': files,
        'search': search
    })


def create_file(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        file = request.FILES.get('file')

        if title and file:
            File.objects.create(title=title, file=file)
            return redirect('files')

    return render(request, 'create_file.html')
