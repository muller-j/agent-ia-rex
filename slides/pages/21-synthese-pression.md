---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Synthèse : Maîtriser la <span class="text-[#22d3ee]">Pression Contextuelle</span>
<div class="w-12 h-1 bg-[#22d3ee] mt-2 mb-6"></div>

<div class="grid grid-cols-2 gap-8 items-start">
  <div class="flex flex-col gap-3">
    <div class="text-[10px] font-mono text-[#4ade80] uppercase tracking-widest mb-1">Leviers d'Optimisation</div>
    <div class="bg-[#0f172a]/50 border border-slate-800 rounded-xl p-4 flex gap-4">
      <div class="i-carbon-flow text-[#4ade80] text-2xl shrink-0" />
      <div class="text-[11px] text-slate-300">
        <strong class="text-white">Modularité & Scope :</strong> Concevoir des architectures lisibles et limiter les capacités aux stricts besoins métiers.
      </div>
    </div>
    <div class="bg-[#0f172a]/50 border border-slate-800 rounded-xl p-4 flex gap-4">
      <div class="i-carbon-zip text-[#22d3ee] text-2xl shrink-0" />
      <div class="text-[11px] text-slate-300">
        <strong class="text-white">Compaction & Rationalisation :</strong> Réduire la taille sémantique du contexte et l'atomicité des outils (Batching).
      </div>
    </div>
    <div class="bg-[#0f172a]/50 border border-slate-800 rounded-xl p-4 flex gap-4">
      <div class="i-carbon-network-4 text-[#fbbf24] text-2xl shrink-0" />
      <div class="text-[11px] text-slate-300">
        <strong class="text-white">Multi-Agents :</strong> Partitionner le contexte via des superviseurs dès que la complexité devient critique.
      </div>
    </div>
  </div>

  <div class="flex flex-col gap-3">
    <div class="text-[10px] font-mono text-[#f87171] uppercase tracking-widest mb-1">Le prix de la performance</div>
    <div class="bg-[#f87171]/5 border border-[#f87171]/20 rounded-2xl p-6">
      <ul class="space-y-4 text-xs">
        <li class="flex items-start gap-3">
          <div class="i-carbon-misuse text-[#f87171] mt-1" />
          <span class="text-slate-300"><strong>Pertes d'information :</strong> Les résumés et la compaction omettent fatalement des détails.</span>
        </li>
        <li class="flex items-start gap-3">
          <div class="i-carbon-chart-network text-[#f87171] mt-1" />
          <span class="text-slate-300"><strong>Complexité Système :</strong> L'orchestration multi-agents est difficile à déboguer.</span>
        </li>
        <li class="flex items-start gap-3">
          <div class="i-carbon-money text-[#f87171] mt-1" />
          <span class="text-slate-300"><strong>Inflation des coûts :</strong> Multiplication des appels LLM pour une seule requête.</span>
        </li>
        <li class="flex items-start gap-3">
          <div class="i-carbon-error text-[#f87171] mt-1" />
          <span class="text-slate-300"><strong>Propagation d'erreurs :</strong> Risque de boucles infinies et d'hallucinations en cascade.</span>
        </li>
      </ul>
    </div>
  </div>
</div>

<div class="mt-8 text-center border-t border-slate-800 pt-6">
  <p class="text-[10px] text-slate-500 font-mono uppercase tracking-widest">
    Vers une ingénierie de l'attention artificielle.
  </p>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
