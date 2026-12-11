"""Print expected acceptance-trace results and measured loop times."""

from pathlib import Path

from cache_simulator import (
    CacheConfig,
    MappingType,
    ReplacementPolicy,
    compare_mappings,
    parse_trace,
)


ROOT = Path(__file__).resolve().parent
config = CacheConfig(
    address_width_bits=16,
    cache_capacity_bytes=16,
    block_size_bytes=4,
    set_associative_ways=2,
)
trace = parse_trace(
    (ROOT / "sample_traces" / "acceptance_trace.txt").read_text(encoding="utf-8"),
    config,
)
results = compare_mappings(config, trace, ReplacementPolicy.LRU)

print("Mapping              Accesses  Hits  Misses  Hit rate  Miss rate  Evictions  Run time")
for mapping in MappingType:
    result = results[mapping]
    print(
        f"{mapping.value:<21}{result.access_count:>5}  {result.hits:>4}  "
        f"{result.misses:>6}  {result.hit_rate:>7.1%}  {result.miss_rate:>8.1%}  "
        f"{result.evictions:>9}  {result.elapsed_seconds * 1000:.3f} ms"
    )
