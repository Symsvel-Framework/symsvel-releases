# SymSvel · Annonces de versions

Un seul abonnement pour suivre la CLI, le socle, les interfaces et les modules publics.

**Sur GitHub**, ouvrez **Watch → Custom → Releases → Apply**. Pour recevoir les annonces par e-mail, activez les e-mails pour les dépôts suivis dans [vos préférences](https://github.com/settings/notifications).

[Consulter les annonces](https://github.com/Symsvel-Framework/symsvel-releases/releases) · [Flux Atom](https://github.com/Symsvel-Framework/symsvel-releases/releases.atom) · [Documentation](https://doc.symsvel.com/)

## Avant de mettre à jour

SymSvel est en développement actif. Des changements incompatibles restent possibles jusqu’à la validation du socle prévue avec Symfony 8.4 LTS en novembre 2027. Suivez les annonces, consultez les notes des composants concernés et testez les migrations sur une copie sauvegardée avant tout déploiement.

Les alertes signalent des versions disponibles. Elles ne déclenchent aucune installation.

## Fonctionnement

Chaque heure, GitHub Actions relève les tags stables X.Y.Z ou vX.Y.Z des dépôts publics listés dans `announce.py`. Le premier relevé initialise `versions.json` sans notification. Les suivants regroupent les progressions vers la dernière version de chaque composant. Une préversion, un retrait de tag ou une modification des notes seules ne déclenchent aucune annonce.

Mainteneurs, indiquez dans les notes du dépôt source les changements, le niveau d’urgence, les incompatibilités, les migrations et les commandes nécessaires. Publiez le tag stable uniquement lorsque la version est prête. Ajoutez les nouveaux composants dans `REPOS`. Pour vérifier hors ligne, lancez `python3 -m unittest -v`.

Les annonces reprennent un extrait (1 400 caractères et 60 lignes maximum) des notes publiques si la release correspondante figure parmi les 30 dernières lors du relevé. À défaut, le lien du tag reste disponible.
