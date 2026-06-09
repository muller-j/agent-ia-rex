# Architecture du Projet Frontend (React & TypeScript)

Ce document décrit l'architecture de l'application frontend, l'organisation des fichiers et les règles d'isolation du code. L'ensemble de la base de code repose sur une approche **Feature-Driven** (par domaine fonctionnel).

---

## 1. Principes Fondamentaux

1. **Screaming Architecture :** En observant la structure des dossiers, on doit immédiatement comprendre ce que fait l'application (ex: `features/billing`, `features/analytics`) et non pas la technologie utilisée (`components/`, `containers/`).
2. **Colocation :** Tout le code qui change ensemble doit rester ensemble. Les fichiers spécifiques à une fonctionnalité (composants, hooks, styles, types, tests) doivent vivre dans le dossier de cette fonctionnalité.
3. **Barrière d'Export Stricte :** Chaque module/feature expose une API publique via un fichier `index.ts`. Rien d'autre ne doit être importé de l'extérieur.

---

## 2. Structure Globale du Répertoire `/src`

```text
src/
├── assets/                 # Fichiers statiques (images, logos, polices globales)
├── components/             # Composants Génériques Partagés (UI atomique : Button, Input, Modal)
├── config/                 # Configurations (variables d'environnement, clients d'API)
├── context/                # Contextes React Globaux (ex: AuthContext, ThemeContext)
├── features/               # Modules Métier (Le cœur de l'application)
│   ├── <feature-name>/     # Exemple : dashboard, authentication, cart...
│   │   ├── components/     # Composants exclusifs à cette fonctionnalité
│   │   ├── hooks/          # Hooks et états exclusifs à cette fonctionnalité
│   │   ├── services/       # Appels API exclusifs à cette fonctionnalité
│   │   ├── types/          # Types et interfaces TS exclusifs à cette fonctionnalité
│   │   └── index.ts        # Point d'entrée unique (Public API de la feature)
├── hooks/                  # Hooks Réutilisables Globaux (useDebounce, useLocalStorage)
├── layouts/                # Squelettes de pages / Layouts (MainLayout, AuthLayout)
├── routes/                 # Configuration des routes (React Router / TanStack Router)
├── services/               # Clients et instances de transport globaux (axiosInstance, graphqlClient)
├── types/                  # Types globaux partagés (ex: API types communs)
├── utils/                  # Fonctions utilitaires pures (formatters de date, mathématiques)
├── App.tsx                 # Composant racine
└── main.tsx                # Point d'entrée Vite / React
```

---

## 3. Flux d'Architecture au sein d'une Feature

Pour garantir la séparation de la logique et de l'affichage (Separation of Concerns), chaque fonctionnalité doit respecter le flux suivant :

```text
[ API / Serveur ] 
       ▲
       │  (services/ - Axios / TanStack Query)
[ Custom Hooks ] ◄── (gère les états, useEffect, cache et Zod validation)
       ▲
       │  (expose uniquement l'état { data, isLoading, onSubmit })
[ UI Components ] ──► (Rendu pur : Tailwind / CSS, sans logique d'I/O directe)
```

### Règles de dépendance :
* Un composant dans `features/auth/components` **ne peut pas** importer un composant dans `features/dashboard/components`.
* Si un composant ou une logique doit être partagé entre deux features distinctes, il doit être extrait et déplacé dans le dossier global correspondant (`/src/components` ou `/src/hooks`).

---

## 4. La Règle d'Or de l'API Publique (`index.ts`)

Chaque fonctionnalité doit contenir un fichier `index.ts` à sa racine qui agit comme une barrière d'encapsulation.

**Exemple pour `src/features/authentication/index.ts` :**
```typescript
// On exporte uniquement ce dont le reste de l'application a besoin
export { LoginForm } from './components/LoginForm';
export { useAuth } from './hooks/useAuth';
export type { User } from './types/auth.types';
```

### Gestion des Imports :
* ❌ **INTERDIT (Violation d'encapsulation) :** `import { LoginForm } from '@/features/authentication/components/LoginForm';`
* ✅ **AUTORISÉ :** `import { LoginForm } from '@/features/authentication';`

---

## 5. Gestion des États

* **État Local (UI) :** Géré via `useState` dans le composant le plus bas possible de l'arbre.
* **État Serveur (Cache) :** Strictement délégué à **TanStack Query** (`useQuery`, `useMutation`). Aucun état de chargement global ou de données d'API ne doit être stocké manuellement dans un Contexte React.
* **État Global Rémanent :** Réservé à l'authentification ou aux préférences utilisateur de l'application. Géré via l'API Context native de React ou une bibliothèque légère comme **Zustand**.

---

## 6. Routage et Code Splitting

Toutes les routes de l'application sont déclarées dans le répertoire `/src/routes`. Pour optimiser les performances et réduire le poids du bundle initial :
* Chaque page majeure associée à une feature doit être chargée de manière asynchrone (*Lazy Loading*).
* Utilisez `React.lazy()` combiné avec un composant de secours `<Suspense />` au niveau de la définition des routes.