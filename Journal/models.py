from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
class Categorie(models.Model):
    nom_categorie = models.CharField(max_length=100, unique=True)
    
    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="categorie"
    )
    
    
    def __str__(self):
        return self.nom_categorie
    
    class Meta:
        verbose_name ="Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ["nom_categorie"]
        
        
class Article(models.Model):
    Categorie = models.ForeignKey(
        Categorie,
        on_delete=models.PROTECT,
        related_name="article"
    )
    
    titre =  models.CharField(max_length=100)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    publier = models.BooleanField(default=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    
    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="article"
    )
    def __str__(self):
        return self.titre
    
    class Meta:
        verbose_name = "Article"
        ordering = ["-date_creation"]
        
        
class Commentaire(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="Commentaires"
    )
    
    messages = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    
    def __str__(self):
        return f"Commentaire de {self.article}"
    
    class Meta:
        verbose_name = "Commentaire"
        ordering =["date_creation"]
        