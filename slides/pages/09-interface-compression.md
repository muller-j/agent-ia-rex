---
transition: slide-left
class: 'bg-slate-950 text-white p-12'
---

# L'Interface : <span class="text-[#4ade80]">Compression du système</span>
<div class="w-12 h-1 bg-[#4ade80] mt-2 mb-4"></div>

<div class="grid grid-cols-[1.1fr_0.9fr] gap-6">

  <div class="flex flex-col gap-3">
    <div class="text-[10px] font-mono text-[#f87171] uppercase tracking-widest flex items-center gap-2">
      <div class="i-carbon-close-filled" /> Implémentation : Bruit Décisionnel élevé
    </div>
    <div class="relative group">
      <div class="absolute inset-0 bg-[#f87171]/5 pointer-events-none rounded-lg"></div>
      <div class="text-[9px]">
```java
public class OrderRepository {
    // ❌ Bruit technique : Injection de dépendances
    private final EntityManager em;
    private final RedisTemplate redis;
    private final KafkaProducer kafka;
    private final MetricsRegistry metrics;

    public List<Order> findOrdersByUserId(String userId) {
        metrics.increment("orders.search"); // ❌ Bruit
        List<Order> cached = redis.get(key); // ❌ Bruit

        return retryExecutor.execute(() -> {
            // ... Requête SQL complexe ...
            kafka.publish("history.consulted", event); // ❌ Bruit
            return orders;
        });
    }
}
```
      </div>
    </div>
  </div>
  <div class="flex flex-col gap-4">
    <div class="text-[10px] font-mono text-[#4ade80] uppercase tracking-widest flex items-center gap-2">
      <div class="i-carbon-checkmark-filled" /> Interface : Représentation compressée
    </div>
    <div class="bg-slate-900/80 border border-[#4ade80]/30 p-4 rounded-xl shadow-lg shadow-[#4ade80]/5 text-[10px]">
```java
public interface OrderRepository {
    List<Order> findOrdersByUserId(String userId);
}
```
    </div>
    <div class="bg-[#f87171]/10 border border-[#f87171]/20 px-3 rounded-lg">
      <p class="text-[10px] text-slate-300 leading-relaxed italic">
        <span class="text-[#f87171] font-bold">Problème :</span> À gauche, l'agent doit "parser" Redis, Kafka et les métriques pour comprendre un besoin métier simple, saturant inutilement son attention.
      </p>
    </div>
    <div class="bg-[#0f172a]/60 border border-slate-800 rounded-xl p-4">
      <div class="text-[10px] font-bold text-slate-400 uppercase mb-3">Bénéfices immédiats :</div>
      <div class="space-y-2">
        <div class="flex items-center gap-2 text-xs">
          <div class="i-carbon-minimize text-[#4ade80] shrink-0" />
          <span>Réduction massive du contexte</span>
        </div>
        <div class="flex items-center gap-2 text-xs">
          <div class="i-carbon-volume-mute text-[#4ade80] shrink-0" />
          <span>Élimination du bruit décisionnel</span>
        </div>
        <div class="flex items-center gap-2 text-xs">
          <div class="i-carbon-meter text-[#4ade80] shrink-0" />
          <span>Économie de tokens & coûts</span>
        </div>
        <div class="flex items-center gap-2 text-xs">
          <div class="i-carbon-view text-[#4ade80] shrink-0" />
          <span>Lisibilité "Machine-Ready"</span>
        </div>
      </div>
    </div>
  </div>
</div>

<style>
code { font-family: 'JetBrains Mono', monospace !important; }
h1 { font-size: 2.2rem !important; }
</style>
