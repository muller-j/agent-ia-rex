---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# RAG : Connexion <span class="text-[#22d3ee]">Raisonnement & Données</span>
<div class="w-12 h-1 bg-[#22d3ee] mt-2 mb-6"></div>

<div class="grid grid-cols-[1fr_1.1fr] gap-6 items-start">
  
  <div class="flex flex-col gap-4">
    <p class="text-xs text-slate-300 leading-relaxed">
      Le RAG est une <strong>architecture d'orchestration</strong> qui isole la recherche documentaire du moteur de raisonnement (LLM).
    </p>
    <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-4">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#4ade80] mb-2">
        <div class="i-carbon-meter shrink-0" />
        <span>Économie massive de tokens :</span>
      </div>
      <p class="text-[11px] text-slate-400 leading-relaxed">
        L'agent délègue la fouille à un outil externe optimisé. Il ne reçoit que les <strong>extraits strictement nécessaires</strong> (ex: 5 lignes utiles), évitant d'engorger son contexte avec des fichiers entiers.
      </p>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-4">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#22d3ee] mb-2">
        <div class="i-carbon-layers shrink-0" />
        <span>Polyvalence des sources :</span>
      </div>
      <p class="text-[11px] text-slate-400 leading-relaxed">
        L'architecture n'est pas limitée au format texte. Elle s'applique nativement à la recherche <strong>vidéo, image ou audio</strong> via des bases vectorielles adaptées.
      </p>
    </div>
  </div>
  <div class="bg-[#0f172a]/30 border border-slate-800 rounded-2xl my-14 p-4 text-[10px]">
    <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-3">Flux d'orchestration</div>
```mermaid
sequenceDiagram
    autonumber
    actor User as Utilisateur
    participant Agent as Agent IA
    participant DB as Base Vectorielle

    User->>Agent: "Comment fonctionne l'auth ?"
    Note over Agent: Raisonnement :<br/>Info manquante dans mes poids.
    Agent->>DB: outil_recherche_code("auth")
    Note over DB: Filtre : Extrait uniquement<br/>les 5 lignes utiles
    DB-->>Agent: Extrait pertinent brut
    Note over Agent: Injection contexte<br/>+ Génération
    Agent-->>User: "Voici comment fonctionne l'auth..."
```
  </div>
</div>
