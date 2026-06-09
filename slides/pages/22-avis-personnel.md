---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Avis Personnel : <span class="text-[#f59e0b]">Le mirage de la "Magie" IA</span>
<div class="w-12 h-1 bg-[#f59e0b] mt-2 mb-6"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-8 items-start">
  <div class="flex flex-col gap-4">
    <p class="text-xs text-slate-300 leading-relaxed">
      L'intégration d'agents à grande échelle est moins magique que prévu. Les comportements étant <strong class="text-[#f59e0b]">probabilistes</strong>, deux exécutions identiques produisent des outputs, des coûts et des temps d'exécution variables.
    </p>
    <div class="bg-[#f87171]/5 border border-[#f87171]/20 rounded-xl p-4 flex gap-3">
      <div class="i-carbon-chart-evaluation text-[#f87171] text-xl shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white uppercase">L'enfer du Testing & du ROI</div>
        <p class="text-[11px] text-slate-400 mt-1 leading-relaxed">
          Garantir la stabilité dans le temps et prévoir la faisabilité d'une feature devient un investissement R&D lourd, souvent difficile à justifier face au ROI réel. Un simple switch de modèle peut briser un pipeline fonctionnel.
        </p>
      </div>
    </div>
  </div>
  <div class="flex flex-col gap-3">
    <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest">Le déplacement du code métier</div>
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-4">
      <p class="text-[11px] text-slate-300 mb-3">
        On ne supprime pas la complexité logicielle, <span class="text-[#f59e0b] font-semibold">on la déplace</span> du code classique vers une infrastructure parallèle :
      </p>
      <div class="grid grid-cols-1 gap-1.5 font-mono text-[10px] text-slate-400">
        <div class="flex items-center gap-2 bg-[#0b131f] p-1.5 rounded border border-slate-900">
          <div class="i-carbon-chart-network text-[#f59e0b]" /> Orchestration & Prompts
        </div>
        <div class="flex items-center gap-2 bg-[#0b131f] p-1.5 rounded border border-slate-900">
          <div class="i-carbon-zip text-[#f59e0b]" /> Gestion & Compaction du contexte
        </div>
        <div class="flex items-center gap-2 bg-[#0b131f] p-1.5 rounded border border-slate-900">
          <div class="i-carbon-settings-adjust text-[#f59e0b]" /> Rationalisation des outils
        </div>
        <div class="flex items-center gap-2 bg-[#0b131f] p-1.5 rounded border border-slate-900">
          <div class="i-carbon-activity text-[#f59e0b]" /> Monitoring des appels LLM
        </div>
      </div>
    </div>
    <div class="text-[9px] text-slate-500 italic text-center px-2">
      "On se retrouve à maintenir deux systèmes complexes en parallèle : l'application et l'infrastructure agentique."
    </div>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
