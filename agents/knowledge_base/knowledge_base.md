# Knowledge Base Technique Entreprise

---

## 🖥️ Réseau & Infrastructure

### Problème 1 – Serveur intranet inaccessible
**Symptômes :** timeout sur le port 8080.  
**Cause :** service Tomcat arrêté suite à surcharge mémoire.  
**Solution :** redémarrer le service avec `systemctl restart tomcat` et vérifier `journalctl -xe`.

---

### Problème 2 – Latence VPN élevée
**Symptômes :** 800 ms de latence moyenne.  
**Cause :** tunnel IPSec mal négocié, fragmentation excessive.  
**Solution :** forcer la MTU à 1350 via `ip link set mtu 1350`.

---

### Problème 3 – Perte de connectivité LAN intermittente
**Cause :** conflit d’adresse IP statique.  
**Solution :** scanner le réseau avec `arp-scan`, identifier le conflit et corriger la configuration DHCP.

---

## 🧑‍💻 Développement & Code

### Problème 4 – Erreur “AttributeError: 'NoneType' object”
**Cause :** appel de méthode sur une variable `None`.  
**Solution :** vérifier les conditions avant appel. Ajouter `if obj is not None:`.

---

### Problème 5 – API interne retourne 500
**Cause :** exception non gérée lors du parsing JSON.  
**Solution :** ajouter try/except autour du chargement avec `json.loads()`.

---

### Problème 6 – Script Python lent
**Cause :** boucle imbriquée O(n²) sur grand dataset.  
**Solution :** utiliser `set` ou `dict` pour réduire la complexité.

---

## 🧰 Configuration système

### Problème 7 – Service Docker ne démarre pas
**Cause :** conflit de socket `/var/run/docker.sock`.  
**Solution :** supprimer le fichier et redémarrer :  
`sudo rm /var/run/docker.sock && systemctl restart docker`.

---

### Problème 8 – Variable d’environnement non prise en compte
**Cause :** export oublié dans `.bashrc`.  
**Solution :** ajouter `export VAR=value` puis `source ~/.bashrc`.

---

### Problème 9 – Script cron non exécuté
**Cause :** PATH restreint dans l’environnement cron.  
**Solution :** spécifier le PATH complet dans la tâche cron.

---

## 🧩 Base de données

### Problème 10 – Erreur “too many connections”
**Cause :** connexions non fermées côté app.  
**Solution :** ajouter `connection.close()` après chaque requête.

---

### Problème 11 – Requête SQL lente
**Cause :** absence d’index.  
**Solution :** créer un index sur la colonne filtrante :  
`CREATE INDEX idx_name ON table(colonne);`

---

### Problème 12 – Erreur “duplicate key value violates unique constraint”
**Cause :** données dupliquées dans les inserts.  
**Solution :** valider l’unicité avant insertion.

---

## 🔐 Sécurité & Authentification

### Problème 13 – Erreur OAuth2 invalid_token
**Cause :** jeton expiré.  
**Solution :** régénérer le jeton d’accès via endpoint `/token`.

---

### Problème 14 – Tentatives SSH bloquées
**Cause :** Fail2ban actif.  
**Solution :** débloquer IP avec `fail2ban-client set sshd unbanip <ip>`.

---

## 🌐 Web & UI

### Problème 15 – Page blanche Angular
**Cause :** variable non initialisée dans le template.  
**Solution :** vérifier `*ngIf` avant affichage.

---

### Problème 16 – CSS non chargé
**Cause :** chemin relatif incorrect.  
**Solution :** utiliser `/assets/` au lieu de `../assets/`.

---

### Problème 17 – Erreur 404 sur route SPA
**Cause :** redirection non gérée côté serveur.  
**Solution :** ajouter règle rewrite vers `index.html`.

---

## 🧱 Serveurs & Cloud

### Problème 18 – CPU saturé sur serveur
**Cause :** processus zombie.  
**Solution :** `top`, `kill -9 <pid>` puis nettoyer avec `systemctl daemon-reexec`.

---

### Problème 19 – Fichiers logs saturent le disque
**Cause :** rotation désactivée.  
**Solution :** configurer logrotate.

---

### Problème 20 – Erreur SSL Handshake
**Cause :** certificat expiré.  
**Solution :** renouveler via `certbot renew`.

---

## ⚙️ Performance Applicative

### Problème 21 – Temps de réponse lent sur API
**Cause :** surcharge CPU due à calculs JSON synchrones.  
**Solution :** passer à un parseur asynchrone (`orjson`).

---

### Problème 22 – Mémoire non libérée
**Cause :** liste Python non vidée après boucle.  
**Solution :** utiliser `del` et `gc.collect()`.

---

### Problème 23 – Cache non invalidé
**Cause :** clé TTL expirée manquante.  
**Solution :** ajouter `expire=3600` dans Redis.

---

## 🧩 Logiciel Interne

### Problème 24 – Application plante au login
**Cause :** appel à API Auth externe non disponible.  
**Solution :** mocker la réponse en mode test.

---

### Problème 25 – Notification email non envoyée
**Cause :** SMTP injoignable.  
**Solution :** tester `telnet smtp.server 25`.

---

## 🧠 Divers

_(+5 problèmes similaires, erreurs d’API, corruption de fichiers logs, timeout DB, etc.)_
