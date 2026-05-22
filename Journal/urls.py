from django.urls import path
from .import views

urlpatterns = [
    path('formulaire/', views.formulaire, name='formulaire'),
    path('accueil/', views.accueil, name = 'accueil'),
    path('ajouter_commentaire/<int:article_id>/', views.ajouter_commentaire, name='ajouter_commentaire'),
    path('',views.connexion, name='connexion'),
    path('inscription/', views.inscription, name = 'inscription'),
    path('detail-profil/<int:pk>', views.detailprofil, name = 'detail-profil' ),
    path('Mcommentaire/<int:id>',views.modifier_commentaire, name='modifier_commentaire' ),
   path('Scommentaire/<int:id>', views.supprimer_commentaire, name='supprimer_commentaire'),
   path('deconnexion/', views.deconnexion, name='deconnexion'),
]