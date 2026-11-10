# ⚡ PULSE (Reseau_Social) — Réseau Social Gamifié

> **Prototype interactif et maquette fonctionnelle d'un réseau social nouvelle génération ultra-gamifié**, intégrant mécaniques de RPG, boss coopératifs dans les conversations, mode satirique ("Mode Aigri"), quêtes quotidiennes et lootboxes cosmétiques.

---

## 🎯 Concept & Mécaniques de Gamification

PULSE transforme l'expérience des réseaux sociaux traditionnels en un jeu de rôle communautaire :
- 🎮 **Système de Progression RPG** :
  - Niveaux de compte, barres d'expérience (XP) gagnée à chaque interaction bienveillante ou création de contenu.
  - Séries de victoires (*Winstreaks*) récompensant l'assiduité.
  - Quêtes quotidiennes (ex: "Poster avec la double caméra", "Envoyer 3 encouragements", "Trouver un ami partageant la passion astro").
- 👹 **Combats de Boss Coopératifs en Messagerie** :
  - Déclenchement d'un événement de boss dans les fils de conversation privée ou de groupe : les participants doivent coopérer via des messages et mini-jeux pour vaincre le monstre et débloquer des récompenses partagées.
- 😈 **"Mode Aigri" (Fonctionnalité Signature)** :
  - Bascule visuelle instantanée : l'interface néon violette devient rouge sang et les boutons de réaction se transforment en commentaires sarcastiques et cyniques pour libérer la frustration avec humour.
- 🧘 **Baromètre Émotionnel (Check-in 6h)** :
  - L'application demande l'humeur de l'utilisateur toutes les 6 heures pour adapter le flux (vidéos apaisantes avec fonds ASMR ou défis dynamiques).
- 🛍️ **Social Shopping & Produits Épinglés** :
  - Détection et mise en avant des objets réels aperçus dans les vidéos pour achat direct.
- 🎁 **Lootboxes & Cosmétiques** :
  - Tirages de coffres pour débloquer des bordures d'avatars rares, bulles de chat personnalisées et animations de profil.

---

## 🏗️ Structure du Dossier

```
Reseau_Social/
├── pulse_r_seau_social_gamifi.html    # Prototype interactif complet (simulateur smartphone)
├── PROJET RESEAU SOCIAL.md            # Cahier des charges et liste initiale des fonctionnalités
└── README.md                          # Documentation technique
```

---

## 🛠️ Stack Technique

- **Format** : Prototype Web autonome monopage (Single Page App)
- **Styling** : Tailwind CSS (CDN), Google Fonts (*Space Grotesk* et *Inter*), FontAwesome 6.5
- **Moteur d'Animation** : CSS Keyframes (lueurs d'aura, barres de vie de boss, secousses d'impact)
- **Logique Client** : Vanilla JavaScript (gestionnaire d'état réactif, sonomètres, simulation de flux vidéo et messagerie dynamique)

---

## 🚀 Utilisation & Démonstration

1. Ouvrir directement `pulse_r_seau_social_gamifi.html` dans Google Chrome, Edge ou Safari.
2. L'interface s'affiche sous la forme d'un smartphone moderne :
   - Tester le **Bouton Mode Aigri** dans la barre supérieure pour voir la transformation visuelle et émotionnelle de l'application.
   - Naviguer entre le flux vidéo (*Feed*), l'espace Quêtes (*Quests*) et les conversations privées (*Chat avec Boss en direct*).
   - Ouvrir une Lootbox pour tester le tirage cosmétique aléatoire.

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| Rendu UI Simulateur | ✅ Validé | Cadre smartphone centré avec scroll tactile émulé |
| Bascule Mode Aigri | ✅ Validé | Changement dynamique des variables CSS et animations |
| Système de Quêtes | ✅ Validé | Compteurs d'XP et validation de tâches fonctionnels |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez développer la version de production de PULSE :
1. **Transition vers React Native / Expo** :
   - Adapter les composants du simulateur en vues mobiles natives (Expo SDK avec `react-native-reanimated`).
2. **Backend Temps Réel & WebSockets (Supabase)** :
   - Utiliser Supabase Realtime pour synchroniser en direct les points de vie (HP) du boss de conversation entre tous les participants du groupe.
3. **Moteur de Recommandation par Centres d'Intérêt** :
   - Utiliser des embeddings vectoriels (pgvector) pour matcher les profils d'utilisateurs selon leurs passions et proposer des mises en relation naturelles.
