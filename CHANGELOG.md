# Changelog

## v1.14.2

- „Keine Abfahrtsdaten“ nutzt in beiden Abfahrtsmodi das breite Zeitfeld. Beide Zeilen haben dieselbe Schriftgröße.

## v1.14.1

- Bei der Ersteinrichtung wechselt ein kurzer Druck auf die Spitze zwischen Bimsi und den aktuellen Zugangsdaten. Nach der WLAN-Verbindung erscheint automatisch die Adresse im Heimnetz.
- Kompaktere Willkommensgrafik, weniger Bildschirmzugriffe und weniger Arbeit bei inaktivem Taster.

## v1.14.0

- Bimsi begrüßt dich mit einem QR-Code zur GitHub-Anleitung und einem Pfeil zum Taster. Während der Einrichtung beträgt die Helligkeit 100 Prozent.
- Neun Schriftstufen von 80 bis 120 Prozent in Schritten von fünf Prozent. Bestehende Größen werden übernommen.
- Nach automatischen Updates ab dieser Version erscheint eine Meldung mit QR-Code zum Changelog, im Schlafmodus erst beim Aufwachen. Kurzes Drücken schließt die Meldung.

## v1.13.3

- Pro Verbindung eine oder zwei Abfahrtszeiten auswählen. Bestehende Verbindungen übernehmen die bisherige Auswahl, auch beim Import älterer Sicherungen.
- Unter „Meine Tafel“ stehen „Anzeige:“ und „Abfahrten:“ direkt unter der Gehzeit. Die Fahrtrichtung nutzt den verfügbaren Platz jeder Zeile.

## v1.13.2

- Linien linksbündig und Rollstuhlsymbol auf 70 Prozent der Linien-Schrifthöhe vergrößert.
- Optionale Trennlinien zwischen belegten Zeilen in der Anzeigefarbe.
- Zweizeilige Ziele werden nur an Leerzeichen umgebrochen. Passt kein vollständiger Umbruch, läuft der Name durch.

## v1.13.1

- Bei leerer S-Bahn-Anzeige sucht die Tafel in weiteren ÖBB-Fahrplanabfragen nach der nächsten passenden Fahrt. Gehzeit und gemeldete Ausfälle werden berücksichtigt.
- Die Badner Bahn nutzt den GTFS-Sollfahrplan auch bei fehlgeschlagener Monitorabfrage.
- Anleitung zum Sollfahrplan ergänzt.

## v1.13.0

- Bei leerer Abfahrtsliste der Wiener Linien nutzt die Tafel den GTFS-Sollfahrplan einschließlich Verkehrstagen und Gehzeit.
- Pro Verbindung lassen sich Laufschrift und zweizeilige Fahrtrichtung wählen. Das Gehzeitfeld ist schmaler und die Kästchen haben mehr Abstand.
- Linienlogos stehen direkt neben der Nummer. Das Rollstuhlsymbol ist etwas größer.
- Die Anleitung enthält den Link zum GitHub-Projekt.

## v1.12.0

- Logos von U-Bahn, S-Bahn, Wiener Linien und Badner Bahn in Anzeigefarbe mit drei Vierteln der Linien-Schrifthöhe.
- Das Rollstuhlsymbol lässt sich pro Verbindung über „Barrierefrei“ ein- und ausblenden. Bei zwei Abfahrtszeiten wächst der Abstand zum Trennstrich mit der Schriftgröße.
- Der Browser merkt sich die Anmeldung bis zu 24 Stunden. Nach einer Änderung von Name oder Passwort öffnet sich die aktuelle Webadresse automatisch.
- Mehr Platz für WLAN-Status, Nachtmodus und Passwortfelder, größerer Farbpfeil und Teilstriche beim Schriftgrößenregler.

## v1.11.3

- Die linke Spalte richtet sich auf jeder Seite nach der breitesten sichtbaren Linienbezeichnung samt Logo, falls eines angezeigt wird. Bei kurzen Linien beginnt das Ziel dadurch weiter links.
- Liniennummern stehen rechtsbündig. Für als barrierefrei gemeldete Fahrzeuge der Wiener Linien erscheint ein Rollstuhlsymbol von der Grundlinie bis zur halben Schrifthöhe.

## v1.11.2

- Liniennummern werden rechtsbündig angezeigt. Die Fahrtrichtung beginnt in jeder Zeile an derselben Stelle.
- Für als barrierefrei gemeldete Fahrzeuge der Wiener Linien erscheint ein Rollstuhlsymbol neben der Linie. Es behält seine Proportionen und reicht von der Grundlinie bis zur halben Schrifthöhe.

## v1.11.1

- Normale Displayschrift bei jeder Zeilenzahl um rund zehn Prozent vergrößert. Die anderen Stufen passen sich daran an.

## v1.11.0

- Einstellbar sind zwei bis fünf Linien pro Seite und fünf Schriftgrößen in 10-Prozent-Schritten. Die Schrift passt sich der Zeilenzahl an.
- Zeilen ohne horizontale Trennstriche und engerer Abstand zwischen den Abfahrtszeiten.

## v1.10.0

- Die Badner Bahn erscheint als WLB. Pro Verbindung lässt sich zwischen Liniennummer, Logo oder beidem wählen.
- Vier Schriftgrößen für Abfahrtszeit, Linie und Ziel. Die Stufe Normal ist etwas größer als die bisherige Displayschrift.

## v1.9.4

- Die Abfahrtsanzeige der Wiener Linien berechnet die Restzeit mit derselben über WLAN synchronisierten Uhr wie Nachtmodus, Schlafmodus und Wartung.

## v1.9.3

- Die Uhr kann den per DHCP angebotenen Zeitserver im Heim-WLAN verwenden.
- Hellgrüne Rahmen um die Einstellungsgruppen. Tageshelligkeit und Nachtmodus sowie Tafelname und Web-Passwort sind zusammengefasst.

## v1.9.2

- „Web Interface“ steht im Hinweisrahmen in einer eigenen Zeile. Die Firmware-Version bleibt auch unter dem Hinweisrahmen sichtbar.

## v1.9.1

- Firmware-Version unter dem WLAN-QR-Code und automatische Einrichtungsseite für Geräte mit Hotspot-Erkennung.
- Sicherungen enthalten den Tafelnamen nur zur Zuordnung im Dateinamen. Name und Passwort werden beim Import nicht übernommen.

## v1.9.0

- Individueller Hotspot- und Web-Benutzername, einstellbares Web-Passwort und dynamischer WLAN-QR-Code.
- Zugangsdaten am Display bleiben bis zu fünf Minuten sichtbar. Überarbeitete Zeilenabstände, eigener Hinweis nach WLAN-Verbindung und abgesetzte Kategorien in den Einstellungen.

## v1.8.9

- Bestätigungen erscheinen am jeweiligen Button. Beim Import nennt die Rückfrage abweichende Tafelnamen.

## v1.8.8

- Der Seitenwechsel erfolgt standardmäßig alle vier Sekunden.

## v1.8.7

- Neue Standardwerte für die nächste Abfahrt, 80 Prozent Helligkeit und 30 Prozent im Nachtmodus. Der Schlafmodus ist von 01:00 bis 05:00 Uhr aktiviert.

## v1.8.6

- Der allgemeine Hinweis zur Adresse im Heimnetz ist am Einrichtungs-Hotspot ausgeblendet.

## v1.8.5

- Taster-Rückfragen vertikal zentriert. Die Rückfrage zum WLAN-Reset erscheint nach acht Sekunden, die zum Werksreset nach 15 Sekunden.
- Nach dem Wechsel ins Heim-WLAN zeigt der QR-Rahmen „Konfiguriere die WL-Tafel im Web Interface“.

## v1.8.4

- Am Einrichtungs-Hotspot zeigt die Webseite die WLAN-Einrichtung und unten die Anleitung. Der vollständige Konfigurator ist im Heimnetz verfügbar.

## v1.8.3

- Rückfragen am Taster erfordern nach dem Loslassen einen zweiten kurzen Druck innerhalb von fünf Sekunden. Ein kurzer Druck schließt die Zugangsdaten.

## v1.8.2

- Die Spitze zeigt nach 3, 10 und 20 Sekunden Rückfragen für WLAN-Zugangsdaten, WLAN-Reset und Werksreset. Loslassen bestätigt die angezeigte Aktion.

## v1.8.1

- WLAN-Suche mit längerer Kanalprüfung und automatischer Wiederholung bei leerem Ergebnis oder Scanfehler.
- Nach erfolgreicher WLAN-Verbindung fordert die Einrichtung zum Wechsel ins Heimnetz auf und schließt den Hotspot. Bis zum ersten Speichern zeigt das Display einen eingerahmten Hinweis zum Abschluss der Einrichtung im Web.

## v1.8.0

- Individuelle, umbenennbare Tafelnamen mit eigener .local-Adresse. Die Ersteinrichtung zeigt die Adresse an.
- Sicherungen enthalten Tafelnamen, Datum und Uhrzeit im Dateinamen. Beim Import einer fremden Sicherung erscheint ein Hinweis.

## v1.7.8

- Schlafmodus mit voreingestellter Zeit von 01:00 bis 05:00 Uhr. Gespeicherte Schlafzeiten bleiben erhalten.
- Animierte Fortschrittshinweise bei der WLAN-Suche und der Aktualisierung der Stationen.
- Bei einer Störung wechseln Meldung und verfügbare Abfahrtszeiten im Sekundentakt.
- Größere Statuspunkte für WLAN- und Datenfehler.

## v1.7.7

- Nachtmodus-Regler unter den Uhrzeiten. Die Skala endet bei 100 Prozent, der Regler stoppt bei der normalen Helligkeit.

## v1.7.6

- Die Ersteinrichtung zeigt WLAN- und Web-Anmeldung getrennt auf dem Display, inklusive Ersatzadresse 10.77.0.1. Die Web-Zugangsdaten stehen weiterhin in der Anleitung.

## v1.7.5

- WLAN-Einrichtung und Anleitung nennen die Zugangsdaten für die Web-Anmeldung im Heimnetz.

## v1.7.4

- Einstellbare Nachtmodus-Helligkeit mit der normalen Helligkeit als Obergrenze.

## v1.7.3

- Anleitung zur Update-Prüfung beim Neustart und zum Zurücksetzen eigener Anzeigenamen ergänzt.

## v1.7.2

- Bei aktivierten automatischen Updates prüft die Tafel auch nach einem Neustart auf neue Firmware.

## v1.7.1

- Eigene Anzeigenamen stehen beim Bearbeiten fett, der Originalname ist durchgestrichen. Standardnamen erscheinen im Eingabefeld hellgrau.

## v1.7.0

- Um 03:00 Uhr Wiener Zeit prüft die Tafel in allen Betriebsarten die Firmware und lädt den Stationskatalog. Im Schlafmodus bleibt das Display dabei dunkel. Die automatische Installation ist optional. Die Stationssuche bietet bei fehlendem aktuellem Katalog eine Aktualisierung an.
- Text im Abfahrtsfeld erhält geglättete Bitmap-Schriften. Buchstaben und Ziffern in Liniennummern werden auf dieselbe Höhe ausgerichtet.
- S-Bahn-Linien bekommen ihr Symbol. Konfigurator und Anleitung nennen die Abfahrtsquellen.

 
## v1.6.0

- S‑Bahn-Stationen und Endziele lassen sich im Konfigurator auswählen. Die Tafel zeigt ÖBB-SCOTTY-Abfahrten mit Echtzeit, wenn verfügbar, sonst nach Fahrplan. Die Gehzeit gilt auch für S‑Bahnen.

 
## v1.5.3

- Alle Bereiche starten geschlossen. Der WLAN-Status steht in Klammern.
- Fünf Sekunden Druck auf die Spitze löschen das gespeicherte WLAN und starten die Einrichtung. Verbindungen und übrige Einstellungen bleiben erhalten.
- Die Anzeigepalette umfasst jetzt 20 Farben mit kräftigeren Signalfarben und sanfteren Farbtönen. Die Farbauswahl ist nach Farbfamilien sortiert.

 
## v1.5.2

- Reguläre Firmware ohne Testmeldungen. Bei einer betroffenen Verbindung steht im Zeitfeld „Störung“. Fehlende Abfahrtsdaten werden zweizeilig angezeigt. WLAN-Probleme bleiben am blauen Punkt erkennbar.

 
## v1.5.1

- Der Web-Konfigurator hat einen Button „Anleitung“. Die Tafel stellt die eigene, auch am Einrichtungs-Hotspot verfügbare Anleitungsseite bereit.

 
## v1.5.0

- Pro Verbindung lässt sich eine Gehzeit einstellen. Die Tafel zeigt nur Abfahrten ab dieser Mindestzeit.
- Original-Zielnamen und „Gehzeit“ stehen fett. Der Abstand unter der WLAN-Suche ist vor der ersten Suche kleiner. Die Fußzeile enthält © Dominik Kovacs.
- Die Firmware nutzt Antworten für mehrere Verbindungen am selben Haltepunkt gemeinsam. Beim Ändern der Anzeigeeinstellungen bleiben die zuletzt geladenen Abfahrtsdaten erhalten.

 
## v1.4.7

- Einheitliche Abstände und fett hervorgehobene Feldnamen in der WLAN-Einrichtung, beim Hinzufügen von Verbindungen und in den Einstellungen.
- Der Suchstatus steht direkt am WLAN-Suchbutton. Das WLAN-Namensfeld bleibt beim Suchen an seiner Position. Das Dropdown zeigt „Netzwerk wählen“ ohne zusätzliche Überschrift.

 
## v1.4.6

- Einstellungsnamen stehen fett. Unterpunkte und Skalenbeschriftungen bleiben normal. Der Laufschriftregler zeigt wieder sieben Strichmarkierungen.

 
## v1.4.5

- Die Tafel sortiert innerhalb jeder Favoritengruppe nach der nächsten Abfahrt. Bei gleicher angezeigter Minute gilt die alphabetische Reihenfolge. Im Web bleiben die Gruppen alphabetisch sortiert.

 
## v1.4.4

- Schieber reagieren auf waagerechtes Ziehen ab dem Griff. Kontrollkästchen reagieren auf direktes Antippen. Senkrechtes Wischen bleibt zum Scrollen verfügbar.
- Innerhalb jeder Favoritengruppe sind die Verbindungen auf dem Display und im Web alphabetisch nach Stationsnamen geordnet.

 
## v1.4.3

- Kurz auf den Taster GPIO 14 drücken, um tagsüber und im Nachtmodus zur nächsten Seite zu blättern. Langes Drücken öffnet weiterhin den Hotspot.

 
## v1.4.2

- Die WLAN-Auswahlliste erscheint nach der ersten Suche, sobald Netze gefunden wurden. Der Konfigurator zeigt den Suchstatus und die Trefferzahl an. Nach der ersten Suche startet „WLAN-Netze aktualisieren“ eine neue Suche.
- „Netzwerk wählen“ bleibt als Hinweis im geschlossenen Menü und ist kein auswählbarer Eintrag.

 
## v1.4.1

- Aktive Störungsmeldungen ersetzen die Abfahrtszeiten. Die Richtung bleibt sichtbar. Längere Texte erscheinen auf bis zu zwei Zeilen mit Laufschrift.
- Der Einrichtungs-Hotspot heißt WL-Tafel. Der Einrichtungsbildschirm zeigt größere Zugangsdaten und unterstützt wl-tafel.local auch am Hotspot.

 
## v1.4.0

- Der Einrichtungsbildschirm zeigt die WLAN-Zugangsdaten als QR-Code und als Text. Im Web stehen gefundene 2,4-GHz-Netze in einer Auswahlliste.
- Der optionale Schlafmodus schaltet Display und WLAN in einem einstellbaren Zeitfenster aus. Beide Taster wecken die Tafel für fünf Minuten. Bei aktivem Nachtmodus bleibt die Helligkeit reduziert.

 
## v1.3.8

- Nachtmodus bleibt bei der Ersteinrichtung und nach dem Zurücksetzen standardmäßig von 00:00 bis 07:00 Uhr Wiener Zeit aktiv. Beim Speichern ohne Nachtmodus-Angaben bleibt die aktuelle Einstellung erhalten.

 
## v1.3.7

- Das Quadrat für „Abfahrt jetzt“ wechselt jede Sekunde zwischen unten links und oben rechts.

 
## v1.3.6

- Der Richtungstext hat links und rechts denselben Spaltenabstand.
- Die Personalisierung zeigt zusätzlich die tatsächlichen Fahrtziele aus den Abfahrtsdaten, einschließlich Zusätzen wie „U“ und abweichenden Endstationen.

 
## v1.3.5

- „Abfahrt jetzt“ zeigt im Zahlenfeld abwechselnd ein Quadrat unten links und oben rechts. Jede Position bleibt zwei Sekunden sichtbar.

 
## v1.3.4

- Abfahrtsabfragen richten sich pro Verbindung nach der nächsten bekannten Fahrt: bis zu 30 Minuten Abstand bei mehr als einer Stunde Wartezeit, bis zu eine Minute innerhalb der nächsten Stunde und 30 Sekunden in den letzten zehn Minuten. Im Nachtmodus sind die Abfragen mindestens eine Minute auseinander.
- Fehlt eine Abfahrtszeit, wird nach einer Minute erneut geprüft. Bei langen Abständen bleibt die zuletzt gemeldete Fahrt auf der Tafel sichtbar.

 
## v1.3.3

- Beschriftungen und Pfeile in einklappbaren Bereichen sind vertikal ausgerichtet. Das Kästchen für den Nachtmodus steht direkt neben dem Text. Die Favoriten und die Anpassung von Zielnamen werden unter „Meine Tafel“ erklärt.
- Weniger Hintergrundabfragen: größere Abfahrtsgruppen, längere Pausen zwischen den Abfragezyklen, seltenerer Abruf von Störungen und Zeitsynchronisation alle sechs Stunden. Nachts bleiben Abfahrtsabfragen im Minutentakt.
- Das Display wartet länger zwischen Prüfungen, wenn keine Laufschrift aktiv ist. Unveränderte Einstellungen und regelmäßige Abfragen verursachen weiterhin keine Flash-Schreibzugriffe.
- Enthält die zweizeilige Uhrzeit der ersten bekannten Fahrt bei mehr als 60 Minuten Wartezeit.

 
## v1.3.2

- Liegt die nächste bekannte Fahrt mehr als 60 Minuten entfernt, erscheint ihre Uhrzeit zweizeilig im vorhandenen Zeitfeld. Ab 60 Minuten zeigt die Tafel wieder die regulären Abfahrtswerte.

 
## v1.3.1

- „Verbindung hinzufügen“ und „Meine Tafel“ lassen sich einklappen. Der Pfeil der Farbauswahl sitzt auf Höhe des Farbfelds.
- „Alles zurücksetzen“ löscht auch das gespeicherte WLAN. Die Tafel startet danach mit dem Einrichtungs-Hotspot.
- Das Display zeigt während der Firmware-Installation die Zielversion und den Fortschritt an.

 
## v1.3.0

- Einstellungen und Verbindungen lassen sich als JSON sichern, importieren und nach Bestätigung zurücksetzen. Die WLAN-Verbindung bleibt erhalten.
- Neue Standardwerte mit 67 Prozent Helligkeit, 3 Sekunden Seitenwechsel und Nachtmodus von 00:00 bis 07:00 Uhr.
- Die letzte Trennlinie und der Seitenbalken bilden eine Fußzeile.
- Identische Einstellungen und tägliche Update-Prüfungen lösen keinen Schreibzugriff auf den Flash-Speicher mehr aus.

 
## v1.2.1

- Die horizontalen Trennlinien auf dem Display übernehmen die eingestellte Anzeigefarbe.

 
## v1.2.0

- Drei farbige Favoritengruppen lassen sich als gemeinsame Kacheln zwischen einzelnen Verbindungen verschieben. In jeder Gruppe steht die nächste Abfahrt zuerst.
- Beim Hinzufügen oder Speichern erscheint eine kurze Bestätigung.

 
## v1.1.2

- Sehr kurze Laufschriften laufen langsamer. Mit zunehmendem Textüberhang steigt die Geschwindigkeit linear bis zur eingestellten Geschwindigkeit.
- Der Button im Konfigurator heißt „Update suchen“.

## v1.1.1

- Die Tafel lädt GitHub-Releaseinformationen über HTTP 1.1. Die Suche verarbeitet auch Antworten, die GitHub in mehreren Blöcken sendet.
- Enthält die Update-Funktionen, die verbesserte Laufschrift und die getrennten Statuspunkte aus v1.1.0.

## v1.1.0

- Die Tafel prüft ab Mitternacht Wiener Ortszeit auf neue stabile GitHub-Releases und installiert sie automatisch. Die Funktion lässt sich im Web-Konfigurator abschalten.
- „Updates suchen“ zeigt die Änderungen vor einer manuellen Installation. Zur Auswahl stehen „Jetzt updaten“ und „Jetzt nicht“.
- Die Laufschrift kehrt am rechten Ende direkt um. Bei knappen Überhängen bewegt sie sich noch langsamer und pausiert links länger.
- Die blaue WLAN- und die rote Daten- oder Synchronisationsanzeige können nebeneinander erscheinen.
