---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# Compaction par Sélection : <span class="text-[#22d3ee]">Le format TOON</span>
<div class="w-12 h-1 bg-[#22d3ee] mt-2 mb-6"></div>

<p class="text-sm text-slate-300 mb-6">
  Remplacer les formats verbeux par des structures de données <strong>hautement denses</strong>, conçues spécifiquement pour maximiser la bande passante des tokens d'entrée.
</p>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-6 items-start">
  <div class="grid grid-cols-1 gap-4">
    <div>
      <div class="text-[10px] font-mono text-slate-500 uppercase tracking-widest mb-1">Format standard (JSON)</div>
```json
{
  "context": { "task": "Hikes", "location": "Boulder" },
  "friends": ["ana", "luis", "sam"],
  "hikes": [
    { "id": 1, "name": "Blue Lake Trail", "distanceKm": 7.5 }
  ]
}
```
    </div>
    <div>
      <div class="text-[10px] font-mono text-[#22d3ee] uppercase tracking-widest mb-1">Format TOON (Token Oriented Object Notation)</div>
```yaml
context: { task: Hikes, location: Boulder }
friends[3]: ana,luis,sam
hikes[1]{id,name,distanceKm}:
  1,Blue Lake Trail,7.5
```
    </div>
  </div>
  <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-5 flex flex-col gap-4">
    <div>
      <h3 class="text-xs font-bold uppercase tracking-wider text-white mb-2">Pourquoi TOON fonctionne ?</h3>
      <p class="text-xs text-slate-400 leading-relaxed">
        Les accolades, guillemets et structures répétitives du JSON consomment énormément de tokens inutilement. TOON élimine le bruit syntaxique tout en restant parfaitement intelligible pour l'attention du LLM.
      </p>
    </div>
    <div class="space-y-2 border-t border-slate-800 pt-3 text-xs">
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-flash text-[#22d3ee] shrink-0" />
        <span>Gain massif en tokens d'entrée</span>
      </div>
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-chart-line text-[#22d3ee] shrink-0" />
        <span>Maintien total de la sémantique</span>
      </div>
      <div class="flex items-center gap-2 text-slate-300">
        <div class="i-carbon-arrows-horizontal text-[#22d3ee] shrink-0" />
        <span>Idéal pour les payloads de serveurs MCP</span>
      </div>
    </div>
  </div>
</div>

<style>
code { font-family: 'JetBrains Mono', monospace !important; }
</style>
