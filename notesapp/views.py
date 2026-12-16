from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import NoteForm


# Home Page
def home(request):
    notes = Note.objects.filter(
        is_archived=False
    ).order_by('-is_pinned', '-created_at')

    return render(request, 'notesapp/home.html', {
        'notes': notes
    })


# Add Note
def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm()

    return render(request, 'notesapp/add_note.html', {
        'form': form
    })


# Edit Note
def edit_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notesapp/edit_note.html', {
        'form': form,
        'note': note
    })


# Delete Note
def delete_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        note.delete()
        return redirect('home')

    return render(request, 'notesapp/delete_note.html', {
        'note': note
    })


# Favourite Note
def favourite_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_favourite = not note.is_favourite
    note.save()
    return redirect('home')


# Pin Note
def pin_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_pinned = not note.is_pinned
    note.save()
    return redirect('home')


# Archive Note
def archive_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_archived = True
    note.save()
    return redirect('home')