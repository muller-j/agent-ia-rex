---
background: '#0B131F'
class: 'bg-slate-950 text-white p-12'
highlighter: shiki
lineNumbers: false
drawings:
  persist: false
transition: slide-left
---

# <span class="text-[#fbbf24]">Capacités globales</span> & bruit décisionnel
<div class="w-12 h-1 bg-[#fbbf24] mt-2 mb-6"></div>

<div class="grid grid-cols-[1fr_1.1fr] gap-8 items-start">
  <div class="flex flex-col gap-6">
    <div>
      <div class="text-[10px] font-bold uppercase text-slate-400 mb-1 font-mono">Définition & Stockage</div>
      <p class="text-xs text-slate-300 leading-relaxed">
        Outils, compétences et serveurs MCP partagés, souvent injectés automatiquement depuis le répertoire utilisateur (<code class="text-[#22d3ee] bg-slate-800/50 px-1 rounded">~/.opencode/</code>).
      </p>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-4">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#f87171] mb-3">
        <div class="i-carbon-warning-alt shrink-0" />
        <span>L'effet "Injection Fantôme" :</span>
      </div>
      <p class="text-xs text-slate-400 mb-3 leading-relaxed">
        Même si un outil global n'est <strong>jamais utilisé</strong>, sa description et son schéma JSON sont systématiquement poussés dans le contexte.
      </p>
      <div class="flex flex-col gap-2">
        <div class="flex items-center gap-2 text-xs text-slate-300">
          <div class="i-carbon-add-alt text-[#f87171] shrink-0" />
          <span>Surcharge inutile du contexte (Context Rot)</span>
        </div>
        <div class="flex items-center gap-2 text-xs text-slate-300">
          <div class="i-carbon-add-alt text-[#f87171] shrink-0" />
          <span>Création d'un <span class="text-[#fbbf24] font-bold">Bruit Décisionnel</span></span>
        </div>
      </div>
    </div>
  </div>

  <div class="bg-[#0f172a]/40 border border-slate-800 rounded-2xl p-5 flex flex-col gap-4">
    <div>
      <div class="text-[10px] font-bold uppercase text-[#fbbf24] font-mono mb-1">Mécanique cognitive</div>
      <h3 class="text-sm font-bold text-white mb-2">Qu'est-ce que le bruit décisionnel ?</h3>
      <p class="text-xs text-slate-400 leading-relaxed">
        Plus l'agent a de choix redondants, plus il consomme d'attention pour comparer, hésiter et décider, au détriment de l'action.
      </p>
    </div>
    <div class="bg-[#0b131f] border border-slate-800 rounded-xl p-3">
      <div class="text-[10px] font-mono text-slate-500 mb-2">EXEMPLE : "Trouve la classe UserService"</div>
      <div class="grid grid-cols-4 gap-1.5 mb-3">
        <div class="bg-slate-900 border border-slate-800 p-1.5 rounded text-center text-[10px] font-mono text-slate-400">search_code</div>
        <div class="bg-slate-900 border border-slate-800 p-1.5 rounded text-center text-[10px] font-mono text-slate-400">grep_code</div>
        <div class="bg-slate-900 border border-slate-800 p-1.5 rounded text-center text-[10px] font-mono text-slate-400">find_in_files</div>
        <div class="bg-slate-900 border border-slate-800 p-1.5 rounded text-center text-[10px] font-mono text-slate-400">semantic_...</div>
      </div>
      <div class="flex gap-2 items-center justify-center text-xs text-[#fbbf24] bg-[#fbbf24]/5 py-2 border border-dashed border-[#fbbf24]/20 rounded-lg">
        <div class="i-carbon-arrows-horizontal animate-pulse" />
        <span class="font-medium">Surcharge d'évaluation : 4 outils pour 1 besoin identique</span>
      </div>
    </div>
    <div class="grid grid-cols-2 gap-2 text-xs">
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-time text-[#f87171] shrink-0" />
        <span>+ Latence (Hésitation)</span>
      </div>
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-misuse text-[#f87171] shrink-0" />
        <span>Risque d'erreur d'outil</span>
      </div>
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-chart-evaluation text-[#f87171] shrink-0" />
        <span>Baisse de perf globale</span>
      </div>
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-close-outline text-[#f87171] shrink-0" />
        <span>Déviation des consignes</span>
      </div>
    </div>
  </div>
</div>

<style>
h1 {
  font-size: 2.5rem !important;
  font-weight: 800 !important;
  letter-tight: -0.025em !important;
  margin-bottom: 0 !important;
}
</style>
