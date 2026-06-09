---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Multi-Agents : <span class="text-[#f87171]">Limites & Coûts cachés</span>
<div class="w-12 h-1 bg-[#f87171] mt-2 mb-4"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-6 items-start">
  <div class="flex flex-col gap-3">
    <div class="bg-[#f87171]/5 border border-[#f87171]/10 rounded-xl p-3">
      <div class="text-[11px] font-bold text-white uppercase flex items-center gap-2">
        <div class="i-carbon-warning text-[#f87171]" /> Displacement of Complexity
      </div>
      <p class="text-[10px] text-slate-400 mt-0.5">La charge mentale des sous-agents est allégée, mais la complexité globale est déplacée vers le Superviseur. Il devient le <span class="text-[#f87171] font-semibold">point de saturation unique</span> du système.</p>
    </div>
    <div class="bg-[#f87171]/5 border border-[#f87171]/10 rounded-xl p-3">
      <div class="text-[11px] font-bold text-white uppercase flex items-center gap-2">
        <div class="i-carbon-data-share text-[#f87171]" /> Perte de contexte & Cascades
      </div>
      <p class="text-[10px] text-slate-400 mt-0.5">Pour garder les sous-agents légers, on remplace l'historique brut par des résumés. Conséquence : Perte de finesse sémantique. De plus, une hallucination initiale se propage en cascade.</p>
    </div>
    <div class="border border-amber-500/20 bg-amber-500/5 rounded-xl p-3 text-[10px] text-amber-200/80">
      ⚠️ <strong>Alerte Boucle Infinie :</strong> Les échanges d'agents peuvent boucler à l'infini. Protections obligatoires : <span class="font-mono text-white">TTL</span> et <span class="font-mono text-white">Tool Call Limits</span>.
    </div>
  </div>
  <div class="flex flex-col gap-3">
    <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest">Le prix de la cascade</div>
    <div class="bg-[#0f172a] border border-slate-800 p-3 rounded-xl font-mono text-[10px] text-center text-slate-300">
      <div class="flex items-center justify-center gap-3 font-mono my-4">
        <div class="px-4 py-2 bg-blue-500/10 border border-blue-500/50 rounded-lg text-blue-400 font-bold shadow-lg">
          Appel
        </div>
        <div class="text-2xl text-slate-500">=</div>
        <div class="flex items-center gap-2">
          <div class="flex items-center gap-2 px-3 py-1.5 bg-slate-800 border border-slate-700 rounded-md">
            <span class="text-white">LLM</span>
            <span class="text-[10px] text-slate-500 uppercase font-bold tracking-wider mt-1">Routage</span>
          </div>
          <div class="text-xl text-slate-600">+</div>
          <div class="flex items-center gap-2 px-3 py-1.5 bg-slate-800 border border-slate-700 rounded-md">
            <span class="text-white">LLM</span>
            <span class="text-[10px] text-slate-500 uppercase font-bold tracking-wider mt-1">Exécution</span>
          </div>
          <div class="text-xl text-slate-600">+</div>
          <div class="flex items-center gap-2 px-3 py-1.5 bg-slate-800 border border-slate-700 rounded-md">
            <span class="text-white">LLM</span>
            <span class="text-[10px] text-slate-500 uppercase font-bold tracking-wider mt-1">Synthèse</span>
          </div>
        </div>
      </div>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/30 p-3 rounded-xl flex flex-col gap-2 items-center text-[9px] font-mono">
      <div class="flex items-center gap-2 w-full justify-between bg-slate-900/60 p-1.5 rounded border border-slate-800">
        <span class="text-purple-400 font-bold">1. Router</span>
        <span class="text-slate-500">Analyse de la demande</span>
      </div>
      <div class="i-carbon-chevron-down text-slate-700" />
      <div class="grid grid-cols-3 gap-1 w-full text-center">
        <div class="border border-red-900 bg-red-950/20 p-1 rounded text-red-400">Agent A</div>
        <div class="border border-red-900 bg-red-950/20 p-1 rounded text-red-400">Agent B</div>
        <div class="border border-red-900 bg-red-950/20 p-1 rounded text-red-400">Agent C</div>
      </div>
      <div class="i-carbon-chevron-down text-slate-700" />
      <div class="flex items-center gap-2 w-full justify-between bg-slate-900/60 p-1.5 rounded border border-slate-800">
        <span class="text-purple-400 font-bold">2. Synthesizer</span>
        <span class="text-slate-500">Rapport final unifié</span>
      </div>
    </div>
    <p class="text-[9px] text-slate-500 text-center leading-snug">
      Chaque choix d'architecture multi-agent (<span class="italic">cf. documentation LangChain</span>) est un arbitrage strict entre autonomie, latence et volume de requêtes API.
    </p>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
