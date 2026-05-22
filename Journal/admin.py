from django.contrib import admin
from .models import Categorie, Commentaire, Article

# Register your models here.
@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nom_categorie',)
    search_fields = ('nom_categorie', )
    
    
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('titre',)
    search_fields = ('titre', )
    list_filter = ('titre', 'date_creation', 'publier')
    
@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    search_fields = ('date_creation', )
    list_filter = ('date_creation', 'date_modification')
# Register your models here.
