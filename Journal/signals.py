from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Commentaire


@receiver(post_save, sender=Commentaire)
def notification_action_nouveau_commentaire(sender, instance, created, **kwargs):
    if created:
        #titre de l'article lié
        titre_article = instance.article.titre
        auteur = instance.auteur.username
        contenu_commentaire = instance.messages
        
        #Email à l'admin(dans dev, affiche console)
        send_mail(
            subject=f"Nouveau commentaire sur ('{titre_article}')",
            message=f"Le commentaire suivant a été ajouté par {auteur}: \n\n{contenu_commentaire}",
            from_email='webmaster@jojnews.com',
            recipient_list=['sambi7999@gmail.com'],
        )