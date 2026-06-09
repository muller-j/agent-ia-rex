---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Multi-Agents : <span class="text-[#4ade80]">Spécialisation & Gains</span>
<div class="w-12 h-1 bg-[#4ade80] mt-2 mb-6"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-8 items-start">
  <div class="flex flex-col gap-4">
    <div class="bg-[#0f172a]/50 border border-slate-800 rounded-xl p-4 flex gap-3">
      <div class="i-carbon-gateway text-[#4ade80] text-xl shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white uppercase">Isolation cognitive totale</div>
        <p class="text-[11px] text-slate-400 mt-1 leading-relaxed">
          Chaque sous-agent évolue dans une bulle étanche. Il n'est pas pollué par les instructions des autres métiers, ce qui supprime le <span class="text-[#f87171]">bruit cognitif</span>.
        </p>
      </div>
    </div>
    <div class="bg-[#0f172a]/50 border border-slate-800 rounded-xl p-4 flex gap-3">
      <div class="i-carbon-chart-cluster text-[#22d3ee] text-xl shrink-0 mt-0.5" />
      <div>
        <div class="text-xs font-bold text-white uppercase">Asymétrie & Spécialisation des modèles</div>
        <p class="text-[11px] text-slate-400 mt-1 leading-relaxed">
          Possibilité d'allouer un modèle haut de gamme (<span class="text-white font-semibold">LLM Fort</span>) pour la logique du Superviseur, et des modèles ultra-rapides, distillés ou fins-tunés (<span class="text-white font-semibold">LLM Légers</span>) pour les tâches des sous-agents.
        </p>
      </div>
    </div>
  </div>
  <div class="flex flex-col gap-2">
    <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-1">Arbitrage de structure</div>
    <div class="border border-slate-800 bg-[#0f172a]/30 rounded-xl overflow-hidden">
      <table class="w-full text-left border-collapse text-[11px]">
        <thead>
          <tr class="bg-slate-900/80 border-b border-slate-800 text-slate-400 font-mono uppercase tracking-wider text-[9px]">
            <th class="p-3">Architecture</th>
            <th class="p-3 text-center">Avantage</th>
            <th class="p-3 text-center">Inconvénient</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-900">
          <tr>
            <td class="p-3 font-semibold text-slate-300">Agent Générique</td>
            <td class="p-3 text-center text-slate-400">Flexible</td>
            <td class="p-3 text-center text-[#f87171] font-medium bg-[#f87171]/5">Bruit cognitif</td>
          </tr>
          <tr>
            <td class="p-3 font-semibold text-[#4ade80]">Agent Spécialisé</td>
            <td class="p-3 text-center text-[#4ade80] font-medium bg-[#4ade80]/5">Ultra-Efficace</td>
            <td class="p-3 text-center text-slate-400">Moins adaptable</td>
          </tr>
        </tbody>
      </table>
    </div>
    <p class="text-[10px] text-slate-500 italic mt-2 px-1">
      💡 "Chaque agent dispose d'une fenêtre de contexte réduite, mieux encadrée, minimisant drastiquement le taux de déchets en production."
    </p>
  </div>
</div>

<style>
h1 { font-size: 2.2rem !important; }
</style>
