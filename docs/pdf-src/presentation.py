"""mPASTE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Une appli de barre de menus pour Mac : ⌘V colle le texte sans sa mise en forme.",
         "A Mac menu bar app: ⌘V pastes text without its formatting."))
d.toc(art="toc-presentation.jpg")

d.opener("1", ("Pourquoi mPASTE", "Why mPASTE"),
         ("Un texte copié sur une page web garde sa police, sa taille et ses couleurs. Les liens emportent souvent des paramètres de suivi. mPASTE nettoie tout cela au moment où vous collez.",
          "Text copied from a web page keeps its font, size and colors. Links often carry tracking parameters. mPASTE cleans all of that at the moment you paste."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mPASTE", "What mPASTE does")) +
      cards([("Texte brut sur ⌘V", "Vous gardez le raccourci habituel. La police, les couleurs et les styles restent derrière.",
              "Plain text on ⌘V", "You keep the usual shortcut. Fonts, colors and styles stay behind."),
             ("Liens sans pistage", "Les paramètres utm_*, fbclid, gclid et quelques autres sont retirés. Le reste de l'adresse est conservé.",
              "Links without tracking", "utm_*, fbclid, gclid and a few other parameters are removed. The rest of the address is kept."),
             ("Presse-papiers rendu", "Après le collage, mPASTE remet le contenu d'origine, mise en forme comprise.",
              "Clipboard restored", "After the paste, mPASTE puts the original content back, formatting included."),
             ("Applis exclues", "Pages, Keynote et Numbers gardent la mise en forme par défaut. La liste se modifie.",
              "Excluded apps", "Pages, Keynote and Numbers keep formatting by default. You can edit the list.")]) +
      stats([("4", ("règles de nettoyage", "cleaning rules")), ("3", ("applis exclues au départ", "apps excluded at first")), ("4", ("langues", "languages"))]),
      ("Présentation", "Overview"))

d.add(title(("Aperçu", "Overview"), ("Avant et après", "Before and after")) +
      shot("apercu", ("La page Aperçu montre le dernier collage (ici un texte d'exemple) et les règles actives.",
                      "The Overview page shows the last paste (sample text here) and the active rules.")),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Vous copiez, vous collez. mPASTE agit entre les deux.",
          "You copy, you paste. mPASTE acts in between."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("Un collage, pas à pas", "One paste, step by step")) +
      steps([("<b>Vous appuyez sur ⌘V.</b> mPASTE vérifie qu'il est actif et que l'appli au premier plan n'est pas exclue.",
              "<b>You press ⌘V.</b> mPASTE checks that it is active and that the front app is not excluded."),
             ("<b>Le texte est nettoyé.</b> Une copie en texte brut remplace un court instant le contenu du presse-papiers.",
              "<b>The text is cleaned.</b> A plain-text copy briefly takes the place of the clipboard content."),
             ("<b>L'appli colle.</b> Elle reçoit le ⌘V et lit cette copie.",
              "<b>The app pastes.</b> It receives ⌘V and reads that copy."),
             ("<b>L'original revient.</b> Moins d'une demi-seconde plus tard, sauf si vous avez copié autre chose entre-temps.",
              "<b>The original comes back.</b> Less than half a second later, unless you have copied something else meanwhile.")]) +
      note(("mPASTE n'écrit aucun contenu du presse-papiers sur le disque. Le dernier collage reste en mémoire pour l'aperçu et le menu, puis disparaît quand vous quittez l'appli.",
            "mPASTE writes no clipboard content to disk. The last paste stays in memory for the preview and the menu, and is gone when you quit the app.")),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites.", "Technical facts and limits."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.5 · licence MIT"], ["Version", "1.0.5 · MIT license"]),
             (["Système", "macOS 14 ou plus"], ["System", "macOS 14 or later"]),
             (["Autorisation", "Contrôle du Mac (pour voir passer ⌘V)"], ["Permission", "Control of the Mac (to see ⌘V)"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Apparence", "claire ou sombre, suit le système"], ["Appearance", "light or dark, follows the system"]),
             (["Origine", "inspiré de Pure Paste (Sindre Sorhus), sans code commun"], ["Origin", "inspired by Pure Paste (Sindre Sorhus), no shared code"])]) +
      h3(("Les limites", "The limits")) +
      bullets([("mPASTE agit sur le raccourci ⌘V. Un collage lancé depuis le menu Édition ou par clic droit n'est pas modifié.", "mPASTE acts on the ⌘V shortcut. Pasting from the Edit menu or by right-click is left as is."),
               ("Il ne garde pas d'historique du presse-papiers.", "It keeps no clipboard history."),
               ("Une image sans texte est collée telle quelle.", "An image with no text is pasted unchanged.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mPASTE fait partie du DESKTOP MAC TOOLKIT.", "mPASTE is part of the DESKTOP MAC TOOLKIT.") +
      text(["mPASTE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mPASTE</b>."],
           ["mPASTE is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mPASTE</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : c'est facultatif et aucune fonction n'est bloquée. github.com/sponsors/starbudweiser",
            "<b>♥ Support the project</b>: it is optional and no feature is locked. github.com/sponsors/starbudweiser")),
      ("Licence", "License"))
