---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Compaction de Sortie : <span class="text-[#fbbf24]">L'approche Caveman</span>
<div class="w-12 h-1 bg-[#fbbf24] mt-2 mb-4"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-6 items-start">
  <div class="flex flex-col gap-4">
    <div>
      <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-1 flex justify-between">
        <span>Réponse classique d'un agent</span>
        <span class="text-[#f87171]">💰 69 Tokens</span>
      </div>
      <div class="bg-[#0f172a]/40 border border-slate-800 p-3 rounded-lg text-[11px] text-slate-400 leading-relaxed">
        The reason your React component is re-rendering is likely because you're creating a new object reference on each render cycle. When you pass an inline object as a prop, React's shallow comparison sees it as a different object every time. Wrap it in useMemo.
      </div>
    </div>
    <div>
      <div class="text-[10px] font-mono text-[#4ade80] uppercase tracking-widest mb-1 flex justify-between">
        <span>Réponse optimisée (Caveman Skill)</span>
        <span class="text-[#4ade80]">💰 19 Tokens (-75%)</span>
      </div>
      <div class="bg-[#4ade80]/5 border border-[#4ade80]/30 p-3 rounded-lg text-[11px] text-white font-medium leading-relaxed">
        New object ref each render. Inline object prop = new ref = re-render. Wrap in useMemo.
      </div>
    </div>
  </div>
  <div class="flex flex-col gap-4">
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-4">
      <div class="text-[10px] font-bold text-slate-400 uppercase mb-3">Bénéfices majeurs :</div>
      <div class="space-y-2 text-xs">
        <div class="flex items-center gap-2">
          <div class="i-carbon-timer text-[#4ade80] shrink-0" />
          <span><strong>Vitesse :</strong> Sortie accélérée (moins de tokens à générer)</span>
        </div>
        <div class="flex items-center gap-2">
          <div class="i-carbon-money text-[#4ade80] shrink-0" />
          <span><strong>Économie :</strong> Les tokens de sortie sont les plus chers</span>
        </div>
        <div class="flex items-center gap-2">
          <div class="i-carbon-add-alt text-[#4ade80] shrink-0" />
          <span><strong>Persistance :</strong> Historique plus court = sessions plus longues</span>
        </div>
      </div>
    </div>
    <div class="bg-[#f87171]/10 border border-[#f87171]/20 p-4 rounded-xl">
      <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#f87171] mb-2">
        <div class="i-carbon-warning-alt shrink-0" />
        <span>Effet de bord majeur :</span>
      </div>
      <p class="text-[11px] text-slate-300 leading-relaxed">
        <strong>Dégradation du raisonnement complexe :</strong> Les LLM ont besoin de générer des tokens intermédiaires pour structurer leur logique (Chain of Thought). Forcer une compression immédiate détruit leur capacité de raisonnement et augmente le taux d'hallucinations.
      </p>
    </div>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
