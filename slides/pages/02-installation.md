---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
comark: true
---

# Installation : <span class="text-[#22d3ee]">Multi-Platform Setup</span>
<div class="w-12 h-1 bg-[#22d3ee] mt-1 mb-4"></div>

<div class="grid grid-cols-2 gap-4 items-start">
  <div class="flex flex-col gap-3">
    <div class="bg-[#22d3ee]/5 border border-[#22d3ee]/20 rounded-xl p-3">
      <div class="flex items-center gap-2 text-[10px] font-bold text-white uppercase mb-2">
        <div class="i-carbon-star-filled text-[#fbbf24]" /> Méthode Recommandée (Script)
      </div>
      <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[10px]">
        <span class="text-[#22d3ee]">$</span> curl -fsSL https://opencode.ai/install | bash
      </div>
    </div>
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-3">
      <div class="flex items-center gap-2 text-[10px] font-bold text-slate-400 uppercase mb-2">
        <div class="i-carbon-apple text-xs" /> macOS & Linux (Homebrew)
      </div>
      <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[10px]">
        <span class="text-[#4ade80]">$</span> brew install anomalyco/tap/opencode
      </div>
      <p class="text-[8px] text-slate-500 mt-1 italic">Utilisez le tap officiel pour les versions les plus récentes.</p>
    </div>
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-3">
      <div class="flex items-center gap-2 text-[10px] font-bold text-slate-400 uppercase mb-2">
        <div class="i-carbon-linux text-xs" /> Arch Linux
      </div>
      <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[9px] space-y-1">
        <div><span class="text-slate-500"># Stable</span> : sudo pacman -S opencode</div>
        <div><span class="text-slate-500"># AUR</span> : paru -S opencode-bin</div>
      </div>
    </div>
  </div>
  <div class="flex flex-col gap-3">
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-3">
      <div class="flex items-center gap-2 text-[10px] font-bold text-slate-400 uppercase mb-2">
        <div class="i-carbon-logo-nodejs text-xs" /> Écosystème Node.js
      </div>
      <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[10px]">
        <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[9px] space-y-1">
          <div class="flex items-center gap-2">
            <div class="i-carbon-logo-npm text-[#cb3837] text-xs min-w-[20px]" />
            <span><span class="text-[#4ade80]">$</span> npm install -g opencode-ai</span>
          </div>
          <div class="flex items-center gap-2">
            <div class="i-logos-pnpm text-[#f9ad00] text-xs min-w-[20px]" />
            <span><span class="text-[#4ade80]">$</span> pnpm add -g opencode-ai</span>
          </div>
          <div class="flex items-center gap-2">
            <div class="i-logos-yarn text-[#2c8ebb] text-xs min-w-[20px]" />
            <span><span class="text-[#4ade80]">$</span> yarn global add opencode-ai</span>
          </div>
          <div class="flex items-center gap-2">
            <div class="i-logos-bun text-[#fbf0df] text-xs min-w-[20px]" />
            <span><span class="text-[#4ade80]">$</span> bun add -g opencode-ai</span>
          </div>
        </div>
      </div>
    </div>
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-3">
      <div class="flex items-center gap-2 text-[10px] font-bold text-slate-400 uppercase mb-2">
        <div class="i-carbon-logo-windows text-xs" /> Windows
      </div>
      <div class="grid grid-cols-2 gap-2">
        <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[9px]">
          <span class="text-slate-500"># Scoop</span><br>scoop install opencode
        </div>
        <div class="bg-[#0b131f] p-2 rounded border border-slate-900 font-mono text-[9px]">
          <span class="text-slate-500"># Choco</span><br>choco install opencode
        </div>
      </div>
      <div class="mt-2 bg-blue-500/5 border border-blue-500/20 p-1.5 rounded text-[8px] text-blue-200/70">
        💡 <strong>Note :</strong> WSL est vivement recommandé pour une expérience optimale.
      </div>
    </div>
    <div class="grid grid-cols-2 gap-3">
      <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-2.5">
        <div class="text-[9px] font-bold text-slate-500 uppercase mb-1">Mise / Tool manager</div>
        <div class="bg-[#0b131f] p-1.5 rounded font-mono text-[8px] text-slate-400 leading-tight text-center">
          mise use -g github:anomalyco/opencode
        </div>
      </div>
      <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-2.5">
        <div class="text-[9px] font-bold text-slate-500 uppercase mb-1">Docker / Container</div>
        <div class="bg-[#0b131f] p-1.5 rounded font-mono text-[8px] text-slate-400 leading-tight text-center">
          docker run -it --rm ghcr.io/anomalyco/opencode
        </div>
      </div>
    </div>
  </div>

</div>

<style>
h1 { font-size: 2rem !important; }
.slidev-code-group { margin: 0 !important; font-size: 10px !important; }
.slidev-code-group-tabs { font-size: 8px !important; background: #0b131f !important; border-bottom: 1px solid #1e293b !important; }
.slidev-code-group-content pre { padding: 8px !important; }
</style>
