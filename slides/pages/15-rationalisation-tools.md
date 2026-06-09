---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Rationalisation : <span class="text-[#fbbf24]">L'efficience par les tools</span>
<div class="w-12 h-1 bg-[#fbbf24] mt-2 mb-6"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-8 items-start">
  <div class="flex flex-col gap-4">
    <p class="text-xs text-slate-300 leading-relaxed">
      Donner trop d'outils, des outils trop atomiques ou inutiles nuit gravement à l'agent. La <strong>complexité cognitive</strong> ralentit ses décisions, augmente le risque d'erreur/hallucination et fait exploser les coûts.
    </p>
    <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-4 flex gap-4 items-center">
      <div class="bg-[#fbbf24]/10 text-[#fbbf24] p-3 rounded-lg font-mono text-xl font-bold">~7</div>
      <div>
        <div class="text-xs font-bold text-white uppercase">Le seuil de dégradation</div>
        <p class="text-[11px] text-slate-400 mt-0.5 leading-relaxed">
          Au-delà de 7 outils, la capacité d'un LLM à sélectionner le bon outil chute significativement (<span class="text-slate-500 font-mono text-[10px]">arXiv:2605.24660v1</span>).
        </p>
      </div>
    </div>
  </div>
  <div class="bg-[#0f172a]/30 border border-slate-800 rounded-2xl p-5 flex flex-col gap-3">
    <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-1">Stratégies de réduction</div>
    <div class="bg-[#0b131f] border border-slate-800 p-3 rounded-xl flex gap-3">
      <div class="i-carbon-trash-can text-[#f87171] text-lg shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white">1. Suppression pure</div>
        <p class="text-[11px] text-slate-400 mt-0.5">Éliminer définitivement les outils non essentiels ou redondants.</p>
      </div>
    </div>
    <div class="bg-[#0b131f] border border-slate-800 p-3 rounded-xl flex gap-3">
      <div class="i-carbon-decision-tree text-[#22d3ee] text-lg shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white">2. Superviseur / Sous-agents</div>
        <p class="text-[11px] text-slate-400 mt-0.5">Déléguer des groupes de 6-7 outils spécifiques à des sous-agents spécialisés.</p>
      </div>
    </div>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
