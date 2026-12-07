from django.shortcuts import get_object_or_404, redirect, render
from .models import Note
from .forms import NoteForm

# Create your views here.
def note_list(request):
    '''View to display a list of all notes.
    
    :param request: The HTTP request object.
    :return: Rendered template with a list of notes.
    '''
    notes = Note.objects.all()

    # Create a context dictionary to pass to the template
    context = {
        'notes': notes,
        'page_title': 'All Notes',  # Add a page title to the context
    }
    return render(request, 'notes/note_list.html', context)

# Create note_detail view to display a single note
def note_detail(request, pk):
    '''View to display the details of a single note.
    
    :param request: The HTTP request object.
    :param pk: Primary key of the note to be displayed.
    :return: Rendered template with the note details.
    '''
    note = get_object_or_404(Note, pk=pk)

    # Create a context dictionary to pass to the template
    context = {
        'note': note,
        'page_title': f'Note Details - {note.title}',  # Add a page title to the context
    }
    return render(request, 'notes/note_detail.html', context)

def note_create(request):
    '''View to create a new note.
    
    :param request: The HTTP request object.
    :return: Rendered template with the note creation form or redirect after successful creation.
    '''
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.save()
            return redirect('note_list')  # Redirect to the note list view after successful creation
    else:
        form = NoteForm()

    # Create a context dictionary to pass to the template
    context = {
        'form': form,
        'page_title': 'Create New Note',  # Add a page title to the context
    }
    return render(request, 'notes/note_form.html', context)

def note_update(request, pk):
    '''View to update an existing note.
    
    :param request: The HTTP request object.
    :param pk: Primary key of the note to be updated.
    :return: Rendered template with the note update form or redirect after successful update.
    '''
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            post = form.save(commit=False)
            post.save()
            return redirect('note_list')  # Redirect to the note list view after successful update
    else:
        form = NoteForm(instance=note)

    # Create a context dictionary to pass to the template
    context = {
        'form': form,
        'page_title': f'Update Note - {note.title}',  # Add a page title to the context
    }
    return render(request, 'notes/note_form.html', context)

def note_delete(request, pk):
    '''View to delete an existing note.
    
    :param request: The HTTP request object.
    :param pk: Primary key of the note to be deleted.
    :return: Redirect to the note list view after successful deletion.
    '''
    note = get_object_or_404(Note, pk=pk)
    note.delete()
    return redirect('note_list')  # Redirect to the note list view after successful deletion