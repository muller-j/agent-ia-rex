# Guide des Bonnes Pratiques React & TypeScript pour les Agents

Ce document définit les standards de développement, l'architecture logicielle et les règles de typage strictes à appliquer sur l'ensemble de la base de code **React (v18+)** avec **TypeScript**. Il sert de référence absolue pour les agents de génération de code et l'équipe technique.

---

### La règle d'or de l'index.ts (Barrière d'export)
Chaque sous-dossier de `features/` doit avoir un fichier `index.ts` qui agit comme une barrière. **Seuls** les éléments exportés dans cet index peuvent être importés ailleurs dans le projet.
* **Interdit :** `import { LoginForm } from '@/features/authentication/components/LoginForm'`
* **Autorisé :** `import { LoginForm } from '@/features/authentication'`

---

## 2. Typage TypeScript Strict

### Déclaration des Composants
Utilisez le typage standard de fonction avec inférence ou définissez explicitement les types des propriétés (`Props`). Évitez l'utilisation systématique de `React.FC` ou `React.FunctionComponent` sauf si vous avez explicitement besoin de manipuler les métadonnées de React.

```tsx
// src/components/Button.tsx
import { ButtonHTMLAttributes, ReactNode } from 'react';

// Toujours étendre les attributs HTML natifs lorsque c'est pertinent
interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  children: ReactNode;
  variant?: 'primary' | 'secondary' | 'danger';
  isLoading?: boolean;
}

export function Button({ 
  children, 
  variant = 'primary', 
  isLoading = false, 
  ...rest 
}: ButtonProps) {
  return (
    <button disabled={isLoading} className={`btn btn-${variant}`} {...rest}>
      {isLoading ? 'Chargement...' : children}
    </button>
  );
}
```

### Interdictions Strictes en TypeScript
* **`any` est strictement interdit.** Si un type est inconnu ou dynamique, utilisez `unknown` et effectuez un rétrécissement de type (*type narrowing*).
* **Pas de `ts-ignore` ou `ts-expect-error`** sans une justification majeure documentée par un commentaire.
* Préférez les `interface` pour la structure des objets et les composants, et les `type` pour les unions, intersections ou alias complexes.

---

## 3. Gestion de l'État & Hooks Personnalisés

### Séparation des Préoccupations (Separation of Concerns)
La logique métier, l'état complexe et les effets (`useEffect`) ne doivent pas polluer l'affichage du composant. **Isolez-les dans des Hooks personnalisés.**

```tsx
// ❌ À ÉVITER : Logique mélangée à la vue
export function UserProfile({ userId }: { userId: string }) {
  const [user, setUser] = useState<User | null>(null);
  useEffect(() => { /* fetch API */ }, [userId]);
  return <div>{user?.name}</div>;
}

// ✅ RECOMMANDÉ : Utilisation d'un Hook dédié
// src/features/users/hooks/useFetchUser.ts
import { useState, useEffect } from 'react';
import { User } from '../types';

export function useFetchUser(userId: string) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Logique d'appel API...
  }, [userId]);

  return { user, isLoading };
}
```

---

## 4. Gestion des Effets (`useEffect`)

L'utilisation abusive de `useEffect` est la cause principale des bugs et des baisses de performance en React.
* Ne pas utiliser `useEffect` pour **transformer des données**. Faites-le directement pendant le rendu (ou encapsulez le calcul avec `useMemo` si l'opération est lourde).
* Ne pas utiliser `useEffect` pour gérer les **événements utilisateur** (soumission de formulaire, clics). Utilisez des fonctions de rappel (`onClick`, `onSubmit`).
* Toujours retourner une **fonction de nettoyage (cleanup function)** si vous configurez un écouteur d'événements, un intervalle ou un abonnement.

---

## 5. Gestion des Requêtes HTTP et du Cache

N'écrivez pas vos propres systèmes de cache avec `useEffect` et `useState`. Utilisez une bibliothèque de gestion d'état asynchrone éprouvée comme **TanStack Query (React Query)**.

```tsx
// src/features/dashboard/hooks/useDashboardStats.ts
import { useQuery } from '@tanstack/react-query';
import { fetchDashboardStats } from '../services/dashboardApi';

export function useDashboardStats() {
  return useQuery({
    queryKey: ['dashboard', 'stats'],
    queryFn: fetchDashboardStats,
    staleTime: 1000 * 60 * 5, // Les données restent fraîches pendant 5 minutes
    retry: 2,
  });
}
```

---

## 6. Composants Contrôlés vs Incontrôlés (Formulaires)

* Pour les petits formulaires simples : Utilisez l'état React standard avec des composants contrôlés.
* Pour les formulaires complexes, volumineux ou contenant de nombreuses validations : Utilisez **React Hook Form** combiné à un validateur de schéma comme **Zod** pour garantir un typage de bout en bout.

```tsx
// Exemple d'intégration React Hook Form + Zod
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

const loginSchema = z.object({
  email: z.string().email("Format d'email invalide"),
  password: z.string().min(6, "Le mot de passe doit contenir au moins 6 caractères"),
});

type LoginFormValues = z.infer<typeof loginSchema>;

export function LoginForm() {
  const { register, handleSubmit, formState: { errors } } = useForm<LoginFormValues>({
    resolver: zodResolver(loginSchema)
  });

  const onSubmit = (data: LoginFormValues) => console.log(data);

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register('email')} />
      {errors.email && <p>{errors.email.message}</p>}
    </form>
  );
}
```

---

## 7. Performances & Optimisation

1. **Imports Dynamiques (Code Splitting) :** Découpez vos routes principales en utilisant `React.lazy()` et `Suspense` pour alléger le bundle initial chargé par l'utilisateur.
2. **Gestion des Rendus (Rerenders) :** Ne placez pas d'états globaux à la racine si seule une petite branche de l'application en a besoin (évitez les contextes géants pour tout faire).
3. **Optimisation Spécifique :** N'utilisez `useCallback` et `useMemo` que si vous passez des fonctions/objets à des composants enfants optimisés avec `React.memo` ou s'ils servent de dépendances à d'autres hooks. Une utilisation prématurée nuit à la lisibilité et parfois aux performances.

---

## 8. Conventions de Nommage Strictes

* **Composants :** Toujours en `PascalCase` (`UserProfile.tsx`).
* **Hooks :** Toujours préfixés par `use` en `camelCase` (`useAuth.ts`).
* **Fichiers de types :** Toujours au format `nom.types.ts`.
* **Dossiers :** Toujours en `kebab-case` ou `camelCase` de manière cohérente (`user-profile/` ou `userProfile/`).

---

## 9. Stratégie de Tests

* **Tests de Composants :** Utilisez **Vitest** et **React Testing Library**.
* **Approche :** Testez le comportement visible par l'utilisateur final plutôt que les détails d'implémentation internes (ex: tester qu'un message d'erreur s'affiche au clic sur le bouton, plutôt que de vérifier si l'état interne `hasError` est passé à `true`).