---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
comark: true
---

# RAG : <span class="text-[#f87171]">Limites stratégiques</span> & Ingénierie
<div class="w-12 h-1 bg-[#f87171] mt-2 mb-6"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-8 items-start">
  <div class="flex flex-col gap-4">
    <div class="text-xs text-slate-400 font-medium">
      Le RAG n'est pas une solution miracle. Sa pertinence s'effondre sur deux types de scénarios :
    </div>
    <div class="bg-[#0f172a]/40 border border-slate-800 rounded-xl p-4 flex gap-3">
      <div class="i-carbon-zoom-out text-[#f87171] text-lg shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white uppercase">1. Les requêtes à large Scope (Synthèse)</div>
        <p class="text-[11px] text-slate-400 mt-1 leading-relaxed">
          <em>Exemple : "Résume les interactions des 500 fichiers du repo".</em> Le RAG est conçu pour extraire des morceaux de texte <strong>locaux</strong>, il est incapable d'avoir une vue d'ensemble holistique.
        </p>
      </div>
    </div>
    <div class="bg-[#0f172a]/40 border border-slate-800 rounded-xl p-4 flex gap-3">
      <div class="i-carbon-network-4 text-[#f87171] text-lg shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white uppercase">2. Le manque de réflexion logique</div>
        <p class="text-[11px] text-slate-400 mt-1 leading-relaxed">
          Indexation != Déduction. Si la solution nécessite de connecter des règles logiques éparpillées, l'agent devra appeler le RAG N fois, provoquant une explosion des coûts et une chute des performances.
        </p>
      </div>
    </div>
  </div>
  <div class="flex flex-col py-12">
    <div class="border border-[#fbbf24]/20 bg-[#fbbf24]/5 rounded-xl p-4">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#fbbf24] mb-2">
        <div class="i-carbon-tools shrink-0" />
        <span>L'équation du RAG performant</span>
      </div>
      <p class="text-[11px] text-slate-300 leading-relaxed">
        La qualité d'un RAG dépend du triptyque : <strong>Chunking intelligent</strong>, gestion des <strong>Embeddings</strong>, et <strong>Re-ranking</strong>. C'est un arbitrage permanent entre latence et coût financier.
      </p>
    </div>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
