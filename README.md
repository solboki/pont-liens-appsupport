# pont-liens-appsupport

Sur Sailfish OS, quand une application Android (AppSupport) ouvre un lien et
qu'aucun navigateur Android n'est installé, AppSupport appelle directement le
navigateur Sailfish. Ce pont fait passer ces liens par le menu de choix
d'application de Sailfish, pour pouvoir utiliser n'importe quel navigateur natif.

## Fonctionnement

AppSupport ouvre les liens selon la règle `NativeCalls=*;…` de
`/opt/appsupport/etc/appsupport.conf.d/10-hybris.conf`, qui appelle
`org.sailfishos.browser.ui.openUrl` (argument `as`).

- `96-pont-liens.conf` redéfinit la règle `*` vers le service `fr.solodki.PontLiens`.
- `pont-liens` est ce service : il relaie chaque adresse à
  `org.sailfishos.fileservice.openUrl` (argument `s`), le service de Lipstick qui
  affiche le menu de choix. Il démarre à la demande par D-Bus et s'arrête après
  une minute d'inactivité.

## Prérequis

- Aucun navigateur Android installé (sinon Android lui remet les liens).
- Testé sur Sailfish OS 5.2.0.22 avec AppSupport Android 15.

## Installation manuelle

```sh
devel-su install -D -m 0755 pont-liens /usr/libexec/pont-liens-appsupport/pont-liens
devel-su install -D -m 0644 fr.solodki.PontLiens.service /usr/share/dbus-1/services/fr.solodki.PontLiens.service
devel-su install -D -m 0644 96-pont-liens.conf /etc/appsupport.conf.d/96-pont-liens.conf
```

Puis redémarrer AppSupport (Réglages → Android AppSupport → Arrêter, Démarrer).

Pour désinstaller, supprimer ces trois fichiers et redémarrer AppSupport.

## Limites connues

- Les retours vers l'application Android après une connexion ou un paiement dans
  le navigateur natif ne sont pas traités.
- Un navigateur n'apparaît dans le menu que si son lanceur déclare
  `x-scheme-handler/http` et `x-scheme-handler/https`.
- Les applications qui affichent les pages dans leur propre vue web ne sont pas concernées.
