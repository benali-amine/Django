from django.contrib import admin
from django.contrib.auth.models import User, Group
from .models import Author, Book

# 1. Clean up the dashboard
admin.site.unregister(User)
admin.site.unregister(Group)

# 2. Advanced Author Configuration
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email') # Now you see all 3 columns
    search_fields = ('name', 'email')

# 3. Advanced Book Configuration
class BookAdmin(admin.ModelAdmin):
    # This creates a table view with columns
    list_display = ('title', 'author')
    # Adds a sidebar filter by Author (very modern/useful)
    list_filter = ('author',)
    # Allows you to search books by title
    search_fields = ('title',)

# 4. Register with the custom classes
admin.site.register(Author, AuthorAdmin)
admin.site.register(Book, BookAdmin)

# 5. UI Customization
admin.site.site_header = "LIB_TECH Administration"
admin.site.site_title = "Library Portal"
admin.site.index_title = "Manage Authors & Books"