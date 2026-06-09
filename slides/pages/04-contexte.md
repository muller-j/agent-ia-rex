---
class: 'bg-slate-950 text-white p-12'
transition: slide-left
---

# Le contexte : <span class="text-[#4ade80]">mémoire volatile de l'agent</span>
<div class="w-12 h-1 bg-[#4ade80] mt-2 mb-2"></div>

Le contexte est une <span class="text-[#4ade80]">mémoire volatile</span> — comme la <span class="text-[#22d3ee]">RAM</span> d'un ordinateur — qui contient tout ce que l'agent sait à l'instant T.

<div class="grid grid-cols-4 gap-2 my-4">

  <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-3 flex flex-col justify-between min-h-[170px]">
    <div class="flex justify-between items-start">
      <div class="text-2xl text-[#22d3ee]">
        <div class="i-carbon-user font-light" />
      </div>
      <span class="text-xl font-bold text-[#1e293b] text-opacity-80 font-mono">01</span>
    </div>
    <div class="mt-2">
      <h4 class="text-sm font-bold mb-1">Identité & Instructions</h4>
      <p class="text-sm text-slate-400 leading-relaxed">Rôle de l'agent, objectifs, contraintes et règles à suivre.</p>
    </div>
  </div>

  <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-3 flex flex-col justify-between min-h-[170px]">
    <div class="flex justify-between items-start">
      <div class="text-2xl text-[#38bdf8]">
        <div class="i-carbon-tools" />
      </div>
      <span class="text-xl font-bold text-[#1e293b] text-opacity-80 font-mono">02</span>
    </div>
    <div class="mt-2">
      <h4 class="text-sm font-bold mb-1">Outils système</h4>
      <p class="text-sm text-slate-400 leading-relaxed">Fonctions, APIs, plugins et capacités disponibles pour agir.</p>
    </div>
  </div>

  <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-3 flex flex-col justify-between min-h-[170px]">
    <div class="flex justify-between items-start">
      <div class="text-2xl text-[#818cf8]">
        <div class="i-carbon-chat" />
      </div>
      <span class="text-xl font-bold text-[#1e293b] text-opacity-80 font-mono">03</span>
    </div>
    <div class="mt-2">
      <h4 class="text-sm font-bold mb-1">Conversations passées</h4>
      <p class="text-sm text-slate-400 leading-relaxed">Historique des échanges et décisions précédentes.</p>
    </div>
  </div>

  <div class="border border-slate-800 bg-[#0f172a]/50 rounded-xl p-3 flex flex-col justify-between min-h-[170px]">
    <div class="flex justify-between items-start">
      <div class="text-2xl text-[#fbbf24]">
        <div class="i-carbon-folder" />
      </div>
      <span class="text-xl font-bold text-[#1e293b] text-opacity-80 font-mono">04</span>
    </div>
    <div class="mt-2">
      <h4 class="text-sm font-bold mb-1">Fichiers de mémoire</h4>
      <p class="text-sm text-slate-400 leading-relaxed">Documents, notes et ressources accessibles à l'agent.</p>
    </div>
  </div>

</div>

<div class="border border-slate-800 bg-[#0f172a]/30 rounded-xl px-4 flex items-center gap-4 mt-6">
  <div class="text-2xl text-[#4ade80] bg-[#0f172a] p-2 rounded-full border border-slate-800">
    <div class="i-carbon-idea" />
  </div>
  <p class="text-sm text-slate-300">
    C'est dans ce contexte que l'agent puise les <span class="text-[#4ade80] font-semibold">informations nécessaires</span> pour répondre aux questions ou accomplir les tâches demandées.
  </p>
</div>

<style>
h1 {
  font-size: 2.5rem !important;
  font-weight: 800 !important;
  letter-tight: -0.025em !important;
  margin-bottom: 0 !important;
}
p {
  color: #94a3b8;
}
</style>
