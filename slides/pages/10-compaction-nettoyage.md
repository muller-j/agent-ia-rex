---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# La compaction : <span class="text-[#4ade80]">Nettoyage & Résumé</span>
<div class="w-12 h-1 bg-[#4ade80] mt-2 mb-6"></div>

<div class="grid grid-cols-2 gap-8 items-start">
  <div class="border border-slate-800 bg-[#0f172a]/40 rounded-xl p-5 my-8">
    <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#22d3ee] mb-3">
      <div class="i-carbon-trash-can" />
      <span>1. Compaction par Suppression</span>
    </div>
    <p class="text-xs text-slate-300 leading-relaxed mb-4">
      La technique la plus radicale : éliminer l'historique obsolète de la session en cours.
    </p>
    <div class="bg-[#0b131f] border border-slate-800 rounded p-2.5 font-mono text-[11px] text-slate-400 mb-4">
      $ opencode /new
    </div>
    <div class="bg-[#fbbf24]/5 border border-[#fbbf24]/20 p-3 rounded-lg flex gap-3">
      <div class="i-carbon-warning text-[#fbbf24] text-lg shrink-0" />
      <p id="attention" class="text-[10px] text-slate-400 leading-tight">
        <span class="text-[#fbbf24] font-bold">Attention :</span> <code class="text-white">/new</code> vide la session de discussion mais <strong>ne supprime pas la mémoire à long terme</strong> (fichiers de notes, profils). Un tri manuel reste nécessaire.
      </p>
    </div>
  </div>
  <div class="border border-slate-800 bg-[#0f172a]/40 rounded-xl p-5 my-8">
    <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#4ade80] mb-3">
      <div class="i-carbon-document-import" />
      <span>2. Compaction par Résumé</span>
    </div>
    <p class="text-xs text-slate-300 leading-relaxed mb-4">
      L'agent (ou un modèle dédié) utilise son intelligence pour condenser la session (<code class="text-[#4ade80]">compact session</code>).
    </p>
    <div class="space-y-3 text-[11px]">
      <div class="flex items-start gap-2 text-slate-400">
        <div class="i-carbon-chevron-right text-[#f87171] mt-0.5 shrink-0" />
        <span><strong>Perte d'information :</strong> Le résumé peut omettre des détails jugés futiles sur le moment.</span>
      </div>
      <div class="flex items-start gap-2 text-slate-400">
        <div class="i-carbon-chevron-right text-[#fbbf24] mt-0.5 shrink-0" />
        <span><strong>Timing critique :</strong> À déclencher idéalement vers <strong>~60%</strong> du contexte. Plus le contexte est saturé, plus le résumé décline en qualité.</span>
      </div>
    </div>
    <div class="mt-4 p-2 bg-slate-800/40 border border-slate-700/50 rounded text-[10px] font-mono text-slate-400">
      <span class="text-[#4ade80]">Pro-tip (Claude Code) :</span><br/>
      /compact garde en priorité le schéma DB
    </div>
  </div>
</div>

<style>
  #attention { margin: 0 !important; }
</style>
