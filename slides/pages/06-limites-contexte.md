---
background: '#0B131F'
class: 'bg-slate-950 text-white p-12'
highlighter: shiki
lineNumbers: false
drawings:
  persist: false
transition: slide-left
---
 
# Limites et <span class="text-[#f87171]">dégradation du contexte</span>
<div class="w-12 h-1 bg-[#f87171] mt-2 mb-6"></div>

<div class="grid grid-cols-2 gap-8 items-start">
  <div>
    <p class="text-sm mb-6 leading-relaxed pb-8">
      Plus le contexte est saturé, plus la "densité d'attention" diminue. L'agent ne traite plus l'information de manière uniforme, entraînant :
    </p>
    <div class="grid grid-cols-2 gap-6">
      <div class="bg-[#0f172a]/80 border border-slate-800 p-3 rounded-xl flex items-start gap-3">
        <div class="i-carbon-warning-alt text-[#f87171] mt-1"></div>
        <div>
          <div class="text-[10px] font-bold uppercase text-slate-400">Précision</div>
          <div class="text-xs text-white">Perte de détails</div>
        </div>
      </div>
      <div class="bg-[#0f172a]/80 border border-slate-800 p-3 rounded-xl flex items-start gap-3">
        <div class="i-carbon-haze text-[#f87171] mt-1"></div>
        <div>
          <div class="text-[10px] font-bold uppercase text-slate-400">Fiabilité</div>
          <div class="text-xs text-white">Hallucinations</div>
        </div>
      </div>
      <div class="bg-[#0f172a]/80 border border-slate-800 p-3 rounded-xl flex items-start gap-3">
        <div class="i-carbon-document-blank text-[#f87171] mt-1"></div>
        <div>
          <div class="text-[10px] font-bold uppercase text-slate-400">Système</div>
          <div class="text-xs text-white">Oubli des consignes</div>
        </div>
      </div>
      <div class="bg-[#0f172a]/80 border border-slate-800 p-3 rounded-xl flex items-start gap-3">
        <div class="i-carbon-activity text-[#f87171] mt-1"></div>
        <div>
          <div class="text-[10px] font-bold uppercase text-slate-400">Logique</div>
          <div class="text-xs text-white">Raisonnement faible</div>
        </div>
      </div>
      <div class="bg-[#0f172a]/80 border border-slate-800 p-3 rounded-xl flex items-start gap-3">
        <div class="i-carbon-money text-[#f87171] mt-1"></div>
        <div>
          <div class="text-[10px] font-bold uppercase text-slate-400">Coûts</div>
          <div class="text-xs text-white">Explosion des tokens</div>
        </div>
      </div>
      <div class="bg-[#0f172a]/80 border border-slate-800 p-3 rounded-xl flex items-start gap-3">
        <div class="i-carbon-timer text-[#f87171] mt-1"></div>
        <div>
          <div class="text-[10px] font-bold uppercase text-slate-400">Latence</div>
          <div class="text-xs text-white">Temps de réponse</div>
        </div>
      </div>
    </div>
  </div>

  <div class="flex flex-col gap-4">
    <div class="bg-[#0f172a]/50 border border-slate-800 rounded-2xl p-4 relative overflow-hidden">
      <div class="text-xs font-bold uppercase tracking-widest text-slate-500 mb-6 flex justify-between">
        <span>Performance du modèle</span>
        <span class="text-[#f87171]">Attention recall (%)</span>
      </div>
      <div class="relative h-32 w-full mb-8">
        <svg viewBox="0 0 400 100" class="w-full h-full overflow-visible">
          <rect x="200" y="0" width="80" height="100" fill="#f87171" fill-opacity="0.1" />
          <line x1="220" y1="0" x2="220" y2="100" stroke="#f87171" stroke-dasharray="4" stroke-opacity="0.5" />
          <path d="M 0 10 Q 200 95, 400 10" fill="none" stroke="#4ade80" stroke-width="3" stroke-linecap="round" />
          <path d="M 0 10 Q 200 95, 400 10" fill="none" stroke="#4ade80" stroke-width="10" stroke-opacity="0.1" />
        </svg>
        <div class="absolute top-0 left-0 text-[9px] text-[#4ade80] font-mono uppercase">
          Début (Fort)
        </div>
        <div class="absolute top-20 left-1/2 -translate-x-1/2 text-[9px] text-[#f87171] font-mono uppercase text-center font-bold">
          Middle Loss<br/>
          (Perte d'attention)
        </div>
        <div class="absolute top-0 right-0 text-[9px] text-[#4ade80] font-mono uppercase">
          Fin (Fort)
        </div>
      </div>
      <div class="flex flex-col gap-2">
        <div class="h-2 w-full bg-slate-800 rounded-full overflow-hidden flex">
          <div class="h-full bg-gradient-to-r from-[#4ade80] to-[#f87171]" style="width: 55%"></div>
        </div>
        <div class="flex justify-between text-[10px] font-mono text-slate-500">
          <span>0 tokens</span>
          <span class="text-[#f87171] font-bold">Seuil critique</span>
          <span>Max Window</span>
        </div>
      </div>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/70 rounded-xl px-4 py-2">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#4ade80] mb-3">
        <div class="i-carbon-clean" />
        <span>Réduire la charge cognitive :</span>
      </div>
      <ul class="space-y-2 text-xs text-slate-300">
        <li class="flex items-center gap-2">
          <div class="i-carbon-checkmark text-[#4ade80] text-sm shrink-0" />
          <span>Supprimer le contexte obsolète</span>
        </li>
        <li class="flex items-center gap-2">
          <div class="i-carbon-checkmark text-[#4ade80] text-sm shrink-0" />
          <span>Résumer les échanges longs</span>
        </li>
        <li class="flex items-center gap-2">
          <div class="i-carbon-checkmark text-[#4ade80] text-sm shrink-0" />
          <span>Conserver <span class="text-white font-medium">uniquement</span> l'information utile</span>
        </li>
      </ul>
    </div>
  </div>
</div>

<style>
h1 {
  font-size: 2.5rem !important;
  font-weight: 800 !important;
  letter-spacing: -0.025em !important;
  margin-bottom: 0 !important;
}
</style>
