# mPASTE, guide utilisateur

Version 1.0.5 · macOS 14 ou plus · DESKTOP MAC TOOLKIT

mPASTE est une appli de barre de menus. Quand vous appuyez sur ⌘V, elle colle le texte sans sa mise en forme.

## Installation et autorisation

1. Téléchargez `mPASTE.zip` depuis [les versions publiées](https://github.com/starbudweiser/mPASTE/releases), décompressez-le et placez l'appli dans Applications.
2. Ouvrez mPASTE et donnez-lui l'autorisation de contrôler le Mac (voir ci-dessous).

Sans cette autorisation, mPASTE ne voit pas ⌘V et ne change rien.

### Autoriser le contrôle du Mac

Avec macOS 27.3 ou plus récent, un petit panneau affiche les étapes. Cliquez sur « Ouvrir Réglages Système » : le volet « Ignorer les protections du système et des apps » s'ouvre et le panneau reste à côté.

1. Cliquez sur +, puis sur mPASTE sous « Demande récente ».
2. Choisissez « Ignorer les protections système ». « Choisir des apps » ne suffit pas : mPASTE ne verrait pas ⌘V.
3. Validez chaque avertissement rouge, puis cliquez sur « Permettre d'ignorer les protections du système et des apps ».
4. Entrez votre mot de passe si macOS le demande.

Avant macOS 27.3, activez mPASTE dans Réglages Système ▸ Confidentialité et sécurité ▸ Accessibilité. Une autorisation donnée avant la mise à jour vers macOS 27.3 reste valable.

## La fenêtre et le menu

![La page Aperçu avec un texte d'exemple](img/apercu-fr.png)

L'en-tête donne l'état, le nombre de collages nettoyés et le bouton de pause. La page Aperçu montre le dernier collage avant et après nettoyage (400 premiers caractères) et les règles.

L'icône de la barre de menus est un « T » dans un cadre. Son menu affiche l'état et le début du dernier texte collé, puis Mettre en pause ou Reprendre, Ouvrir mPASTE…, À propos et Quitter.

## Ce qui se passe quand vous collez

mPASTE place un court instant une copie en texte brut nettoyé dans le presse-papiers, laisse l'appli la coller, puis remet le contenu d'origine, mise en forme comprise. Si vous copiez autre chose entre-temps, il n'écrase rien. Une image sans texte est collée telle quelle. Un collage lancé depuis le menu Édition ou par clic droit n'est pas modifié.

Aucun contenu du presse-papiers n'est écrit sur le disque. Le dernier collage reste en mémoire jusqu'à ce que vous quittiez l'appli. Il n'y a pas d'historique.

## Règles

| Règle | Effet |
|---|---|
| Coller toujours en texte brut | Interrupteur principal. Coupé, mPASTE laisse ⌘V intact et les autres règles ne s'appliquent plus. |
| Retirer le pistage des liens | Enlève `utm_*`, `fbclid`, `gclid`, `msclkid`, `mc_eid`, `igshid` et d'autres. Le reste de l'adresse est conservé. |
| Supprimer les espaces en trop | Enlève les espaces en fin de ligne et aux deux bouts du texte, garde au plus une ligne vide. |
| Guillemets droits | Change `“ ” ‘ ’` en `"` et `'`. Désactivé au départ. |

Les espaces insécables deviennent des espaces ordinaires. Les guillemets « » ne changent pas.

## Applis exclues

![La liste des applis exclues](img/applis-fr.png)

Pages, Keynote et Numbers gardent la mise en forme au départ. « + Ajouter une appli » en ajoute une. Un clic sur l'étiquette Exclue ou Active change son état, « Retirer » supprime la ligne.

## Raccourcis

| Touches | Effet |
|---|---|
| ⌘V | Collage nettoyé |
| ⌃⌥P | Pause ou reprise, depuis n'importe quelle appli |
| ⌥⌘V | mPASTE ne l'intercepte pas : l'effet dépend de l'appli |

La page Raccourcis nomme ⌥⌘V « Coller avec la mise en forme ». Pour l'obtenir à coup sûr, mettez en pause avec ⌃⌥P, collez avec ⌘V, puis reprenez.

## Service système

![La page Service système](img/service-fr.png)

« Installer le service » lance mPASTE à chaque ouverture de session, sans fenêtre et sans droits administrateur. « Désinstaller le service » l'arrête et retire son fichier de `~/Library/LaunchAgents`. « Afficher l'icône dans le Dock » vaut pour l'appli ouverte à la main, pas pour l'agent.

En ligne de commande, avec l'exécutable de `mPASTE.app/Contents/MacOS` : `mPASTE --service install|uninstall|status`.

## Mises à jour

« Rechercher les mises à jour… » interroge les versions publiées sur GitHub. « Installer automatiquement » installe les nouvelles versions sans intervention. La recherche automatique a lieu quand mPASTE est ouvert à la main ; l'agent lancé à l'ouverture de session n'en fait pas.

## Dépannage

- ⌘V garde la mise en forme : vérifiez la pause, l'interrupteur principal, les applis exclues et l'autorisation de contrôler le Mac.
- L'autorisation est accordée mais rien ne change : retirez mPASTE de la liste dans Réglages Système, ajoutez-le de nouveau et relancez-le.
- Coller des fichiers dans le Finder : mPASTE peut ne coller que leur nom. Mettez en pause (⌃⌥P) avant.

## Licence et soutien

Licence MIT, © 2026 Starbudweiser. Fourni en l'état, sans garantie. Inspiré de Pure Paste de Sindre Sorhus, sans lien avec son auteur. Interface en français, anglais, espagnol et italien. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
