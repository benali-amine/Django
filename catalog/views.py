from django.shortcuts import render, get_object_or_404, redirect
from .models import Author, Book
from .forms import AuthorForm

# --- READ OPERATIONS ---

# 1. List all authors (The Home Page)
def author_list(request):
    authors = Author.objects.all()
    return render(request, 'catalog/author_list.html', {'authors': authors})

# 2. List books for a specific author (Master-Detail View)
def author_books(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    books = author.book_set.all() 
    return render(request, 'catalog/author_books.html', {
        'author': author, 
        'books': books
    })

# --- CREATE OPERATION ---

# 3. Add a new author
def add_author(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('author_list')
    else:
        form = AuthorForm()
    return render(request, 'catalog/author_form.html', {'form': form, 'title': 'Add New Author'})

# --- UPDATE OPERATION ---

# 4. Modify an existing author
def edit_author(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    if request.method == "POST":
        # 'instance=author' tells Django to update this specific record, not create a new one
        form = AuthorForm(request.POST, instance=author)
        if form.is_valid():
            form.save()
            return redirect('author_list')
    else:
        form = AuthorForm(instance=author)
    return render(request, 'catalog/author_form.html', {'form': form, 'author': author, 'title': 'Edit Author'})

# --- DELETE OPERATION ---

# 5. Delete an author
def delete_author(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    if request.method == "POST":
        author.delete()
        return redirect('author_list')
    return render(request, 'catalog/author_confirm_delete.html', {'author': author})