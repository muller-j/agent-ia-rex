---
background: '#0B131F'
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Anatomie du <span class="text-[#4ade80]">contexte</span>
<div class="w-12 h-1 bg-[#4ade80] mt-2 mb-6"></div>

<div class="flex items-center justify-between h-[300px] w-full max-w-5xl mx-auto">
  
  <div class="flex flex-col gap-2 w-64">
    <div class="border border-slate-800 bg-[#0f172a]/80 p-2.5 rounded-xl flex items-center gap-3 transition hover:border-[#4ade80]/50">
      <div class="i-carbon-user text-[#4ade80] text-xl" />
      <span class="text-xs font-bold uppercase tracking-wider">System Prompt</span>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/80 p-2.5 rounded-xl flex items-center gap-3 transition hover:border-[#22d3ee]/50">
      <div class="i-carbon-tools text-[#22d3ee] text-xl" />
      <span class="text-xs font-bold uppercase tracking-wider">Tools</span>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/80 p-2.5 rounded-xl flex items-center gap-3 transition hover:border-[#f472b6]/50">
      <div class="i-carbon-plug text-[#f472b6] text-xl" />
      <span class="text-xs font-bold uppercase tracking-wider">MCP</span>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/80 p-2.5 rounded-xl flex items-center gap-3 transition hover:border-[#f87171]/50">
      <div class="i-carbon-star text-[#f87171] text-xl" />
      <span class="text-xs font-bold uppercase tracking-wider">Skills</span>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/80 p-2.5 rounded-xl flex items-center gap-3 transition hover:border-[#fbbf24]/50">
      <div class="i-carbon-folder text-[#fbbf24] text-xl" />
      <span class="text-xs font-bold uppercase tracking-wider">Memory</span>
    </div>
    <div class="border border-slate-800 bg-[#0f172a]/80 p-2.5 rounded-xl flex items-center gap-3 transition hover:border-[#818cf8]/50">
      <div class="i-carbon-chat text-[#818cf8] text-xl" />
      <span class="text-xs font-bold uppercase tracking-wider">Messages</span>
    </div>
  </div>

  <div class="flex-grow h-full max-w-[150px] flex items-center justify-center opacity-40">
    <svg width="100" height="360" viewBox="0 0 100 360" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M0 55 C 55 55, 45 180, 100 180" stroke="#4ade80" stroke-width="2" />
      <path d="M0 105 C 55 105, 45 180, 100 180" stroke="#22d3ee" stroke-width="2" />
      <path d="M0 155 C 55 155, 45 180, 100 180" stroke="#f472b6" stroke-width="2" />
      <path d="M0 205 C 55 205, 45 180, 100 180" stroke="#f87171" stroke-width="2" />
      <path d="M0 255 C 55 255, 45 180, 100 180" stroke="#fbbf24" stroke-width="2" />
      <path d="M0 305 C 55 305, 45 180, 100 180" stroke="#818cf8" stroke-width="2" />
    </svg>
  </div>

  <div class="relative group">
    <div class="absolute -inset-2 bg-gradient-to-r from-[#4ade80] to-[#22d3ee] rounded-2xl blur opacity-10 group-hover:opacity-30 transition"></div>
    <div class="relative bg-[#0f172a] border-2 border-slate-700 w-44 h-44 rounded-2xl flex flex-col items-center justify-center shadow-2xl">
      <div class="text-[10px] text-slate-500 uppercase tracking-widest mb-2 font-mono">Process</div>
      <div class="text-2xl font-black text-white tracking-tighter">CONTEXTE</div>
      <div class="mt-4 flex gap-1.5">
        <div class="w-1.5 h-1.5 bg-[#4ade80] rounded-full animate-pulse" />
        <div class="w-1.5 h-1.5 bg-[#22d3ee] rounded-full animate-pulse delay-100" />
        <div class="w-1.5 h-1.5 bg-[#4ade80] rounded-full animate-pulse delay-200" />
      </div>
    </div>
  </div>

  <div class="flex-grow max-w-[100px] flex items-center justify-center">
    <div class="w-full h-0.5 bg-gradient-to-r from-slate-700 to-transparent relative">
    </div>
  </div>

  <div class="w-44 flex flex-col items-center">
    <div class="bg-[#4ade80] text-[#0B131F] w-28 h-28 rounded-full flex flex-col items-center justify-center shadow-lg shadow-[#4ade80]/20 hover:scale-110 transition duration-500">
      <div class="i-carbon-send-filled text-2xl mb-1" />
      <span class="text-[10px] font-black uppercase tracking-tighter">Réponse</span>
    </div>
  </div>

</div>

<div class="mt-4 px-4 bg-[#0f172a]/40 border border-slate-800 rounded-xl flex items-center gap-4">
  <div class="bg-slate-800 p-2 rounded-lg text-[#4ade80]">
    <div class="i-carbon-direction-straight-right" />
  </div>
  <p class="text-xs text-slate-400">
    Le diagramme illustre le flux de convergence : les différentes sources (directives, outils, compétences et historique) sont assemblées dans une <span class="text-white font-bold">fenêtre de contexte</span> unique avant l'inférence.
  </p>
</div>

<style>
h1 {
  font-size: 2.5rem !important;
  font-weight: 800 !important;
  letter-tight: -0.025em !important;
  margin-bottom: 0 !important;
}
</style>
