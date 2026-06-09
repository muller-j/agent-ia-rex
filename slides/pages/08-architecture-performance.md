---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# L'Architecture : <span class="text-[#818cf8]">un levier de performance</span>
<div class="w-12 h-1 bg-[#818cf8] mt-2 mb-6"></div>

<div class="grid grid-cols-[1.2fr_1fr] gap-10 items-center">
  <div>
    <p class="text-sm text-slate-300 mb-6">
      L'IA ne lit pas le code comme un humain ; elle tente de construire un <strong>modèle mental</strong> du système. Une architecture prévisible réduit la charge cognitive de l'agent.
    </p>
    <div class="space-y-4">
      <div class="flex items-start gap-4 p-3 bg-[#0f172a]/50 border border-slate-800 rounded-xl">
        <div class="i-carbon-idea text-[#4ade80] text-xl shrink-0 mt-1" />
        <div>
          <div class="text-xs font-bold uppercase text-white">Compréhension facilitée</div>
          <div class="text-[11px] text-slate-400">Moins d'efforts pour situer les responsabilités et les frontières métier.</div>
        </div>
      </div>
      <div class="flex items-start gap-4 p-3 bg-[#0f172a]/50 border border-slate-800 rounded-xl">
        <div class="i-carbon-search text-[#22d3ee] text-xl shrink-0 mt-1" />
        <div>
          <div class="text-xs font-bold uppercase text-white">Récupération précise</div>
          <div class="text-[11px] text-slate-400">Le RAG et les outils de recherche trouvent plus facilement les fichiers pertinents.</div>
        </div>
      </div>
      <div class="flex items-start gap-4 p-3 bg-[#0f172a]/50 border border-slate-800 rounded-xl">
        <div class="i-carbon-flash text-[#fbbf24] text-xl shrink-0 mt-1" />
        <div>
          <div class="text-xs font-bold uppercase text-white">Modifications isolées</div>
          <div class="text-[11px] text-slate-400">Évite de charger des dépendances inutiles et limite la propagation d'erreurs.</div>
        </div>
      </div>
    </div>
  </div>
  <div class="bg-slate-900/40 border border-slate-800 rounded-2xl p-6">
    <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-4">Patterns "AI-Friendly"</div>
    <div class="grid grid-cols-1 gap-2">
      <div class="p-3 bg-[#0b131f] border-l-2 border-[#818cf8] rounded flex justify-between items-center group hover:bg-[#818cf8]/5 transition">
        <span class="text-xs font-bold">Architecture Hexagonale</span>
        <div class="i-carbon-arrow-right text-slate-700 group-hover:text-[#818cf8]" />
      </div>
      <div class="p-3 bg-[#0b131f] border-l-2 border-[#818cf8] rounded flex justify-between items-center group hover:bg-[#818cf8]/5 transition">
        <span class="text-xs font-bold">Clean Architecture</span>
        <div class="i-carbon-arrow-right text-slate-700 group-hover:text-[#818cf8]" />
      </div>
      <div class="p-3 bg-[#0b131f] border-l-2 border-[#818cf8] rounded flex justify-between items-center group hover:bg-[#818cf8]/5 transition">
        <span class="text-xs font-bold">Domain-Driven Design (DDD)</span>
        <div class="i-carbon-arrow-right text-slate-700 group-hover:text-[#818cf8]" />
      </div>
      <div class="p-3 bg-[#0b131f] border-l-2 border-[#818cf8] rounded flex justify-between items-center group hover:bg-[#818cf8]/5 transition">
        <span class="text-xs font-bold">Microservices & Frontières métier</span>
        <div class="i-carbon-arrow-right text-slate-700 group-hover:text-[#818cf8]" />
      </div>
    </div>
    <div class="mt-6 flex items-center gap-2 text-[#818cf8]">
       <div class="i-carbon-information text-sm" />
       <p class="text-[10px] italic">L'inversion de dépendance est la clé de la compression de contexte.</p>
    </div>
  </div>
</div>
