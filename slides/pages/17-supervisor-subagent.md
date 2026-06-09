---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# L'architecture <span class="text-[#22d3ee]">Supervisor / Sub-agent</span>
<div class="w-12 h-1 bg-[#22d3ee] mt-2 mb-6"></div>

<div class="grid grid-cols-[1fr_1.3fr] gap-6 items-start">
  <div class="flex flex-col gap-4">
    <p class="text-xs text-slate-300 leading-relaxed">
      Quand un système accumule trop de fonctionnalités, un agent unique s'effondre sous le poids de ses outils et de son contexte. 
    </p>
    <div class="border border-slate-800 bg-[#0f172a]/60 rounded-xl p-4">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#22d3ee] mb-2">
        <div class="i-carbon-layers shrink-0" />
        <span>Le partitionnement de contexte :</span>
      </div>
      <p class="text-[11px] text-slate-400 leading-relaxed">
        Ce pattern segmente les responsabilités. On passe d'un bloc monolithique à une constellation d'agents spécialisés pilotés par un chef d'orchestre.
      </p>
    </div>
    <div class="bg-[#22d3ee]/5 border border-[#22d3ee]/20 rounded-xl p-4 text-[11px] text-slate-300">
      <span class="font-bold text-white block mb-1">Moteur du système :</span>
      Le transfert d'exécution se fait proprement via le mécanisme de <strong class="text-[#22d3ee]">Tool Handoff</strong> (l'appel d'un sous-agent est vu comme un outil par le superviseur).
    </div>
  </div>
  <div class="bg-[#0f172a]/40 border border-slate-800 rounded-2xl p-5 my-18 flex flex-col items-center">
    <div class="w-full text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-6">Espace Cognitif Isolé</div>
    <div class="w-2/3 border border-slate-700 bg-[#1e293b]/20 py-1.5 rounded-full text-center text-[10px] font-mono text-slate-300">Utilisateur</div>
    <div class="i-carbon-arrow-down text-slate-600 my-1 text-xs" />
    <div class="w-5/6 border border-[#22d3ee] bg-[#22d3ee]/10 p-2.5 rounded-xl text-center">
      <div class="text-[11px] font-bold text-white">Agent Superviseur</div>
    </div>
    <div class="flex justify-between w-3/4 px-4 text-slate-600 text-xs my-1">
      <div class="i-carbon-arrow-down-left" />
      <div class="i-carbon-arrow-down-right" />
    </div>
    <div class="grid grid-cols-2 gap-4 w-full mt-1">
      <div class="border border-slate-800 bg-[#0b131f] p-3 rounded-xl text-center">
        <div class="text-[10px] font-bold text-white">Sous-Agent Dev</div>
        <div class="text-[9px] text-slate-500 font-mono mt-1">3 tools de code</div>
      </div>
      <div class="border border-slate-800 bg-[#0b131f] p-3 rounded-xl text-center">
        <div class="text-[10px] font-bold text-white">Sous-Agent Support</div>
        <div class="text-[9px] text-slate-500 font-mono mt-1">2 tools de ticketing</div>
      </div>
    </div>
    <div class="text-[9px] text-slate-500 font-mono mt-6 text-center">
      🔄 Les sous-agents exécutent et retournent le brut -> Le superviseur synthétise au user.
    </div>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
