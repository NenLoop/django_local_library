from django.contrib import admin
from .models import Book, BookInstance, Genre, Author

# Register your models here.

#admin.site.register(Book)
#admin.site.register(BookInstance)
#admin.site.register(Author)

admin.site.register(Genre)

class BooksInline(admin.TabularInline):
    model = Book

    def get_extra(self, request, obj=None, **kwargs):
        return 0 if obj else 1

class BooksInstanceInline(admin.TabularInline):
    model = BookInstance

    def get_extra(self, request, obj=None, **kwargs):
        return 0 if obj else 1

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'display_genre')

    inlines = [BooksInstanceInline]
    pass

@admin.register(BookInstance)
class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ('book', 'status', 'due_back', 'id')
    list_filter = ('status', 'due_back')

    fieldsets = (
        (None, {
            'fields': ('book', 'imprint', 'id')
        }),
        ('Availability', {
            'fields': ('status', 'due_back')
        }),
    )
    pass

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'date_of_birth', 'date_of_death')

    inlines = [BooksInline]

    fields = ['last_name', 'first_name', ('date_of_birth', 'date_of_death')]
    pass