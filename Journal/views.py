from django.shortcuts import render, redirect
from .form import CategorieForm, ArticleForm, CommentaireForm, InscriptionFrom
from .models import Categorie, Article, Commentaire
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import UpdateView
from django.views.generic import DeleteView
from django.urls import reverse_lazy

# Create your views here.
def connexion(request):
    erreur = None
    if request.method == 'POST':
        email = request.POST.get("Email")
        mot_de_passe = request.POST.get('mot_de_passe')
        
        user = authenticate(request, username = email, password=mot_de_passe)
        
        if user is not None:
            login(request, user)
            return redirect('accueil')
        else:
            erreur = "Email ou mot de passe incrorrect"
            
    context = {'erreur':erreur}
    return render(request, 'authentification.html', context)

def deconnexion(request):
    logout(request)
    return redirect('connexion')



def formulaire(request):
    if request.method == 'POST':
        form_article = ArticleForm(request.POST, request.FILES)
        form_cat = CategorieForm(request.POST)

        # ✅ Ajouter catégorie
        if 'add_categorie' in request.POST:
            if form_cat.is_valid():
                categorie = form_cat.save(commit=False)
                categorie.auteur = request.user
                categorie.save()
                return redirect('formulaire')

        # ✅ Ajouter article
        elif 'add_article' in request.POST:
            if form_article.is_valid():
                article = form_article.save(commit=False)
                article.auteur = request.user
                article.save()
                return redirect('accueil')

    else:
        form_article = ArticleForm()
        form_cat = CategorieForm()

    context = {
        'form_article': form_article,
        'form_cat': form_cat
    }

    return render(request, 'formulaire.html', context)

def accueil(request):
    articles = Article.objects.all()
    
    context = {
        'articles':articles
    }
    return render(request, 'accueil.html', context)

# views.py

def inscription(request):
    if request.method == 'POST':
        form = InscriptionFrom(request.POST)
        if form.is_valid():
            form.save()
            return redirect('connexion')
    else:
        form = InscriptionFrom()  # ← le form doit être passé au template
    
    return render(request, 'inscription.html', {'form': form})


def ajouter_commentaire(request, article_id):
    if request.method == "POST":
        article = get_object_or_404(Article, id=article_id)
        contenu_commentaire = request.POST.get("contenu_commentaire")
        if contenu_commentaire:
            commentaire =Commentaire.objects.create(
                article=article,
                auteur=request.user,
                messages=contenu_commentaire
            )
            commentaire.save()
            
            # print(f"💬 Nouveau commentaire de '{request.user}' sur l'article '{article.titre}' : {contenu_commentaire}")
            
    return redirect('detail-profil', pk = article_id)


def detailprofil(request, pk):
    article = get_object_or_404(Article, pk=pk)
    context= {
        'article':article
    }
    return render(request, 'detail-profil.html', context)


def modifier_commentaire(request, id):
    commentaire = get_object_or_404(Commentaire, id=id)

    # sécurité : seul l’auteur peut modifier
    if commentaire.auteur != request.user:
        return redirect('accueil')

    if request.method == "POST":
        nouveau_message = request.POST.get("messages")
        if nouveau_message:
            commentaire.messages = nouveau_message
            commentaire.save()
            return redirect('detail-profil', commentaire.article.id)

    context = {
        'commentaire': commentaire
    }
    return render(request, 'modifier_commentaire.html', context)

def supprimer_commentaire(request, id):
    commentaire = get_object_or_404(Commentaire, id=id)

    # sécurité
    if commentaire.auteur != request.user:
        return redirect('accueil')

    article_id = commentaire.article.id
    commentaire.delete()

    return redirect('detail-profil', article_id)