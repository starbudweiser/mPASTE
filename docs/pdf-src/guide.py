"""mPASTE, document « Guide de l'utilisateur » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Installer mPASTE, régler les règles et l'utiliser au quotidien.",
         "Install mPASTE, set the rules and use it every day."))
d.toc(art="toc-guide.jpg")

d.opener("1", ("Prise en main", "Getting started"),
         ("L'installation, l'autorisation à accorder et l'icône de la barre de menus.",
          "Installation, the permission to grant and the menu bar icon."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Installer et autoriser", "Install and allow")) +
      steps([("Téléchargez <b>mPASTE.zip</b> depuis la page des versions sur GitHub, décompressez-le et placez l'appli dans Applications.",
              "Download <b>mPASTE.zip</b> from the releases page on GitHub, unzip it and move the app to Applications."),
             ("Ouvrez mPASTE. Un panneau donne les étapes pour autoriser le <b>contrôle du Mac</b>.",
              "Open mPASTE. A panel gives the steps to allow <b>control of the Mac</b>."),
             ("Suivez-les dans Réglages Système. Avant macOS 27.3 : Confidentialité et sécurité ▸ Accessibilité.",
              "Follow them in System Settings. Before macOS 27.3: Privacy & Security ▸ Accessibility."),
             ("Revenez dans l'appli. La carte Autorisation disparaît de l'Aperçu en quelques secondes et ⌘V colle en texte brut.",
              "Go back to the app. The Permission card leaves the Overview within a few seconds and ⌘V pastes plain text.")]) +
      note(("Sans cette autorisation, mPASTE ne voit pas ⌘V et ne change rien. La page Service système indique son état et propose <b>Ouvrir Réglages Système</b>.",
            "Without this permission, mPASTE cannot see ⌘V and changes nothing. The System service page shows its state and offers <b>Open System Settings</b>.")) +
      h3(("L'icône de la barre de menus", "The menu bar icon")) +
      text("Elle représente un « T » dans un cadre. Son menu affiche l'état et le début du dernier texte collé, puis <b>Mettre en pause</b> ou <b>Reprendre</b>, <b>Ouvrir mPASTE…</b>, <b>À propos</b> et <b>Quitter</b>.",
           "It is a “T” in a frame. Its menu shows the status and the start of the last pasted text, then <b>Pause</b> or <b>Resume</b>, <b>Open mPASTE…</b>, <b>About</b> and <b>Quit</b>."),
      ("Démarrer", "Start"))

d.add(title(("Fenêtre", "Window"), ("La page Aperçu", "The Overview page")) +
      shot_marked("apercu", [(41, 4), (92, 10), (20, 13), (62, 30), (83, 57)],
                  [("L'état et le nombre de collages nettoyés.", "Status and number of pastes cleaned."),
                   ("Mettre en pause ou reprendre.", "Pause or resume."),
                   ("Les pages : Aperçu, Règles, Applis, Raccourcis, Service système, À propos.", "Pages: Overview, Rules, Apps, Shortcuts, System service, About."),
                   ("Le dernier collage, avant et après (400 premiers caractères).", "The last paste, before and after (first 400 characters)."),
                   ("Les quatre règles.", "The four rules.")]),
      ("Démarrer", "Start"))

d.opener("2", ("Coller", "Pasting"),
         ("Les règles de nettoyage, les applis exclues et les raccourcis.",
          "Cleaning rules, excluded apps and shortcuts."),
         "rules.jpg", ("Utiliser", "Use"), right=True)

d.add(title(("Règles", "Rules"), ("Les quatre réglages", "The four settings")) +
      table((["Règle", "Effet"], ["Rule", "Effect"]),
            [(["Coller toujours en texte brut", "Interrupteur principal. Coupé, mPASTE laisse ⌘V intact et les autres règles ne s'appliquent plus."],
              ["Always paste as plain text", "Main switch. When off, mPASTE leaves ⌘V alone and the other rules no longer apply."]),
             (["Retirer le pistage des liens", "Enlève utm_*, fbclid, gclid, msclkid, mc_eid, igshid et d'autres."],
              ["Remove link tracking", "Removes utm_*, fbclid, gclid, msclkid, mc_eid, igshid and others."]),
             (["Supprimer les espaces en trop", "Enlève les espaces en fin de ligne et aux deux bouts du texte, garde au plus une ligne vide."],
              ["Remove extra spaces", "Removes spaces at the end of lines and around the text, keeps at most one blank line."]),
             (["Guillemets droits", "Change les guillemets et apostrophes courbes “ ” ‘ ’ en \" et '. Désactivé au départ."],
              ["Straight quotes", "Turns curly quotes and apostrophes “ ” ‘ ’ into \" and '. Off at first."])]) +
      note(("Les espaces insécables deviennent des espaces ordinaires dans le texte collé. Les guillemets français « » ne changent pas.",
            "Non-breaking spaces become ordinary spaces in the pasted text. French guillemets « » are not changed.")) +
      text("Exemple : <code>https://exemple.fr/atelier?date=juin&amp;utm_source=lettre</code> devient <code>https://exemple.fr/atelier?date=juin</code>.",
           "Example: <code>https://example.com/workshop?date=june&amp;utm_source=newsletter</code> becomes <code>https://example.com/workshop?date=june</code>."),
      ("Utiliser", "Use"))

d.add(title(("Applis", "Apps"), ("Garder la mise en forme", "Keep formatting")) +
      shot("applis", ("La liste de départ : Pages, Keynote et Numbers.", "The starting list: Pages, Keynote and Numbers."), width="100%") +
      bullets([("<b>+ Ajouter une appli</b> ouvre le dossier Applications ; choisissez l'appli à exclure.", "<b>+ Add an app</b> opens the Applications folder; pick the app to exclude."),
               ("Cliquez sur l'étiquette <b>Exclue</b> ou <b>Active</b> pour changer l'état sans retirer la ligne.", "Click the <b>Excluded</b> or <b>Active</b> tag to switch it without removing the row."),
               ("<b>Retirer</b> supprime la ligne.", "<b>Remove</b> deletes the row.")]),
      ("Utiliser", "Use"))

d.add(title(("Raccourcis", "Shortcuts"), ("Au clavier", "From the keyboard")) +
      shot("raccourcis", ("La page Raccourcis.", "The Shortcuts page."), width="88%") +
      table((["Touches", "Effet"], ["Keys", "Effect"]),
            [(["<kbd>⌘V</kbd>", "Collage nettoyé."], ["<kbd>⌘V</kbd>", "Cleaned paste."]),
             (["<kbd>⌃⌥P</kbd>", "Pause ou reprise, depuis n'importe quelle appli."], ["<kbd>⌃⌥P</kbd>", "Pause or resume, from any app."]),
             (["<kbd>⌥⌘V</kbd>", "mPASTE ne l'intercepte pas : l'effet dépend de l'appli."], ["<kbd>⌥⌘V</kbd>", "mPASTE does not intercept it: the effect depends on the app."])]) +
      note(("La page de l'appli nomme ⌥⌘V « Coller avec la mise en forme ». Pour l'obtenir à coup sûr, mettez en pause avec <kbd>⌃⌥P</kbd>, collez avec <kbd>⌘V</kbd>, puis reprenez.",
            "The app lists ⌥⌘V as “Paste with formatting”. To be sure of getting it, pause with <kbd>⌃⌥P</kbd>, paste with <kbd>⌘V</kbd>, then resume.")),
      ("Utiliser", "Use"))

d.opener("3", ("En arrière-plan", "In the background"),
         ("Lancer mPASTE à l'ouverture de session, les mises à jour et le dépannage.",
          "Start mPASTE at login, updates and troubleshooting."),
         "service.jpg", ("Service", "Service"))

d.add(title(("Service", "Service"), ("L'agent d'arrière-plan", "The background agent")) +
      shot_side("service",
                "<p><b>Installer le service</b> lance mPASTE à chaque ouverture de session, sans fenêtre et sans droits administrateur. <b>Désinstaller le service</b> l'arrête et retire son fichier.</p><p>Le fichier se trouve dans <code>~/Library/LaunchAgents</code> ; <b>Révéler le fichier</b> le montre dans le Finder.</p><p><b>Afficher l'icône dans le Dock</b> vaut pour l'appli ouverte à la main, pas pour l'agent.</p>",
                "<p><b>Install the service</b> starts mPASTE at every login, with no window and no administrator rights. <b>Uninstall the service</b> stops it and removes its file.</p><p>The file is in <code>~/Library/LaunchAgents</code>; <b>Reveal the file</b> shows it in the Finder.</p><p><b>Show the icon in the Dock</b> applies to the app opened by hand, not to the agent.</p>", width="70mm") +
      h3(("En ligne de commande", "From the command line")) +
      text("<code>mPASTE --service install</code>, <code>uninstall</code> ou <code>status</code>, avec l'exécutable situé dans <code>mPASTE.app/Contents/MacOS</code>.",
           "<code>mPASTE --service install</code>, <code>uninstall</code> or <code>status</code>, using the executable in <code>mPASTE.app/Contents/MacOS</code>."),
      ("Service", "Service"))

d.add(title(("Entretien", "Upkeep"), ("Mises à jour et dépannage", "Updates and troubleshooting")) +
      text("<b>Rechercher les mises à jour…</b> interroge les versions publiées sur GitHub. Avec <b>Installer automatiquement</b>, une nouvelle version s'installe seule. La recherche automatique a lieu quand mPASTE est ouvert à la main ; l'agent lancé à l'ouverture de session n'en fait pas.",
           "<b>Check for updates…</b> looks at the releases on GitHub. With <b>Install automatically</b>, a new version installs by itself. Automatic checks run when mPASTE is opened by hand; the agent started at login does not check.") +
      table((["Problème", "Que faire"], ["Problem", "What to do"]),
            [(["⌘V garde la mise en forme", "Vérifiez la pause, l'interrupteur « Coller toujours en texte brut », la liste des applis exclues et l'autorisation de contrôler le Mac."],
              ["⌘V keeps the formatting", "Check for pause, the “Always paste as plain text” switch, the excluded apps list and the permission to control the Mac."]),
             (["Autorisation accordée mais sans effet", "Retirez mPASTE de la liste dans Réglages Système, ajoutez-le de nouveau, puis relancez l'appli."],
              ["Permission granted but no effect", "Remove mPASTE from the list in System Settings, add it again, then reopen the app."]),
             (["Coller des fichiers dans le Finder", "mPASTE peut ne coller que leur nom. Mettez en pause avec ⌃⌥P avant de coller des fichiers."],
              ["Pasting files in the Finder", "mPASTE may paste only their name. Pause with ⌃⌥P before pasting files."]),
             (["L'installation du service échoue", "Le message d'erreur s'affiche à côté du bouton. Fermez puis rouvrez mPASTE et réessayez."],
              ["The service fails to install", "The error message appears next to the button. Quit, reopen mPASTE and try again."])]),
      ("Service", "Service"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mPASTE fait partie du DESKTOP MAC TOOLKIT.", "mPASTE is part of the DESKTOP MAC TOOLKIT.") +
      text(["mPASTE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Il est inspiré de Pure Paste de Sindre Sorhus, sans lien avec son auteur."],
           ["mPASTE is released under the <b>MIT license</b>, as is and without warranty. It is inspired by Pure Paste by Sindre Sorhus and is not affiliated with its author."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> (facultatif) : github.com/sponsors/starbudweiser",
            "<b>♥ Support the project</b> (optional): github.com/sponsors/starbudweiser")),
      ("Licence", "License"))
