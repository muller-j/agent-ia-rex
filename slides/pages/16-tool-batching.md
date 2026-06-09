---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Tool Batching : <span class="text-[#4ade80]">Éliminer le Chaining</span>
<div class="w-12 h-1 bg-[#4ade80] mt-2 mb-6"></div>

<div class="grid grid-cols-[1fr_1.2fr] gap-6 items-start">
  <div class="flex flex-col gap-4">
    <p class="text-xs text-slate-300 leading-relaxed">
      Appeler l'outil A, attendre, puis appeler l'outil B (ex: <code class="text-[10px]">lire_log</code> -> <code class="text-[10px]">extraire_erreur</code>) force l'agent à raisonner entre chaque étape.
    </p>
    <div class="border border-slate-800 bg-[#4ade80]/5 rounded-xl p-4 flex gap-3">
      <div class="i-carbon-box text-[#4ade80] text-lg shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white uppercase">La solution : Le Macro-Tool</div>
        <p class="text-[11px] text-slate-400 mt-1 leading-relaxed">
          Fusionner la chaîne prévisible dans un script unique (ex: <code class="text-[#4ade80]">diagnostiquer_erreur</code>). L'agent délègue l'ensemble de l'exécution, économisant des cycles de réflexion.
        </p>
      </div>
    </div>
    <div class="grid grid-cols-2 gap-3 mt-2">
      <div class="bg-[#0f172a] border border-slate-800 rounded-xl py-4 flex flex-col items-center justify-center gap-3">
        <div class="i-carbon-flash text-[#4ade80] text-2xl" />
        <span class="text-[9px] font-bold text-[#4ade80] uppercase tracking-widest text-center">Réponse + Rapide</span>
      </div>
      <div class="bg-[#0f172a] border border-slate-800 rounded-xl py-4 flex flex-col items-center justify-center gap-3">
        <div class="i-carbon-money text-[#4ade80] text-2xl" />
        <span class="text-[9px] font-bold text-[#4ade80] uppercase tracking-widest text-center">Économie Tokens</span>
      </div>
    </div>
  </div>
  <div class="grid grid-cols-2 gap-4">
    <div class="flex flex-col items-center">
      <div class="w-full text-[10px] font-bold text-[#f87171] uppercase border-b border-[#f87171]/30 pb-1 mb-4">Approche Naïve</div>
      <div class="w-full border border-slate-700 bg-[#1e293b]/30 py-2 rounded text-center text-[10px] font-mono">Question</div>
      <div class="i-carbon-arrow-down text-slate-600 my-1" />
      <div class="w-full border border-slate-700 bg-[#1e293b]/30 py-2 rounded text-center text-[10px] font-mono">Agent</div>
      <div class="i-carbon-arrow-down text-slate-600 my-1" />
      <div class="w-full border border-[#f87171]/50 bg-[#f87171]/5 py-2 rounded text-center text-[9px] font-mono leading-tight text-[#f87171]">Tool A: lire_logs<br/>(Appel LLM $)</div>
      <div class="i-carbon-arrow-down text-slate-600 my-1" />
      <div class="w-full border border-slate-700 bg-[#1e293b]/30 py-2 rounded text-center text-[10px] font-mono">Agent</div>
      <div class="i-carbon-arrow-down text-slate-600 my-1" />
      <div class="w-full border border-[#f87171]/50 bg-[#f87171]/5 py-2 rounded text-center text-[9px] font-mono leading-tight text-[#f87171]">Tool B: extraire_erreur<br/>(Appel LLM $)</div>
    </div>
    <div class="flex flex-col items-center">
      <div class="w-full text-[10px] font-bold text-[#4ade80] uppercase border-b border-[#4ade80]/30 pb-1 mb-4">Optimisé (Batching)</div>
      <div class="w-full border border-slate-700 bg-[#1e293b]/30 py-2 rounded text-center text-[10px] font-mono">Question</div>
      <div class="i-carbon-arrow-down text-slate-600 my-1" />
      <div class="w-full border border-slate-700 bg-[#1e293b]/30 py-2 rounded text-center text-[10px] font-mono">Agent</div>
      <div class="i-carbon-arrow-down text-slate-600 my-1" />
      <div class="w-full border border-[#4ade80] bg-[#4ade80]/10 py-4 rounded text-center text-[9px] font-mono leading-tight text-white font-bold">
        Macro-Tool:<br/>diagnostiquer_erreur<br/><span class="text-[#4ade80] font-normal">(Un seul appel $)</span>
      </div>
      <p class="mt-6 text-[9px] text-slate-500 italic leading-snug">
        Abstraction de la logique répétitive vers le code plutôt que le raisonnement.
      </p>
    </div>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
