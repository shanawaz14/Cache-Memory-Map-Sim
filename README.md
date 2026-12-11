# Cache Memory Mapping Simulator

A small Python desktop application for comparing direct-mapped, fully associative, and set-associative caches against the same byte-address trace. The simulator is written in Python and uses Tkinter from the standard library for its interface.

## Requirements and launch

- Python 3.10 or later
- Tkinter enabled in the Python installation (included with the standard Windows Python installer)
- No third-party Python packages are required

From this folder, launch the desktop app:

~~~text
python -m cache_simulator
~~~

To print the acceptance example in the terminal:

~~~text
python run_sample.py
~~~

Run the automated checks:

~~~text
python -m unittest discover -s tests -v
~~~

## Using the app

The default settings are a 16-bit byte address, 16-byte cache, 4-byte block, two ways for the set-associative run, and LRU. The acceptance trace is loaded when the app opens.

1. Set the address width, cache capacity, block size, set-associative ways, and replacement policy.
2. Paste a trace, click **Load sample**, or use **Open trace file…**.
3. Click **Run comparison**. Each mapping starts from an empty cache and receives the same references.
4. Select a mapping in the results table or the detail selector to inspect its per-reference rows.

The summary reports access count, hits, misses, hit/miss rates, evictions, and measured simulation-loop time. The detail table reports operation, address and its binary form, block number, tag, index/set, block offset, each binary field, hit/miss, and an evicted block when applicable. Use the horizontal scrollbar for all columns.

## Trace input

Addresses are **byte addresses** and may be decimal or hexadecimal with a 0x prefix. Separate addresses with commas, spaces, or newlines. Lines beginning with # or // and trailing comments are ignored. A line can optionally start with R/READ or W/WRITE; a single address may also have the operation after it. A prefix applies to all addresses on that line. Addresses without an operation are reads.

Example:

~~~text
# The final reference is a write
0x00, 0x10, 0x00
W 24
32 R
~~~

Malformed addresses, addresses outside the selected address width, and invalid cache geometries produce an error message instead of being silently adjusted.

## Cache model

The cache is byte-addressed, has fixed-size blocks, and begins empty for every mapping. For a block size B, cache capacity C, and associativity A:

- **block_number = address // B**
- **block_offset = address % B**
- **number_of_sets = C // (B * A)**
- **index = block_number % number_of_sets**
- **tag = block_number // number_of_sets**

Direct mapping has A = 1. Fully associative mapping has one set and A = C // B cache lines. Set-associative mapping uses the selected way count. Block sizes and set counts must be powers of two so fields can be shown as binary bit slices; capacity must divide evenly into blocks and ways, and the address width must leave room for tag, index, and offset bits. A fully associative cache has zero index bits, shown as —, and one set (index = 0).

Replacement applies on a full set. LRU evicts the line whose most recent access is oldest. FIFO evicts the line that entered the set first. Direct mapping always uses its single natural line for that set; its selected replacement policy has no choice to make.

Reads and writes affect cache hits and replacement in the same way. The documented write policy is **write-through with write-allocate**: a write updates backing memory immediately, and a write miss allocates the addressed block. This teaching simulator tracks tags and replacement state, not actual bytes, dirty bits, or memory contents.

## Acceptance example

Configuration: 16-byte capacity, 4-byte blocks, 16-bit addresses, LRU, two-way set-associative mode. Trace: 0x00, 0x10, 0x00, 0x20, 0x00.

| Mapping | Accesses | Hits | Misses | Hit rate | Miss rate | Evictions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct-mapped | 5 | 0 | 5 | 0% | 100% | 4 |
| Fully associative | 5 | 2 | 3 | 40% | 60% | 0 |
| 2-way set-associative | 5 | 2 | 3 | 40% | 60% | 1 |

This short trace maps all five accesses to one direct-mapped line and one set in the two-way cache. The fully associative cache has room for all three distinct blocks. Deterministic expected results are also in [expected_results.json](docs/expected_results.json).

## Project files

- cache_simulator/core.py — geometry validation, address breakdown, replacement, simulation, statistics.
- cache_simulator/trace_parser.py — pasted/file trace parsing and validation.
- cache_simulator/app.py — Tkinter interface.
- sample_traces/ — acceptance and mixed read/write examples.
- tests/ — automated tests using Python unittest.
- docs/architecture.svg — architecture/block diagram.
- docs/FINAL_REPORT.md — project report, functional analysis, and limitations.
- docs/Cache_Memory_Mapping_Simulator_Report.docx — Word version of the rubric-aligned report.
- docs/VIVA_GUIDE.md — individual viva preparation.
- docs/DEMONSTRATION_GUIDE.md — timed presentation walkthrough and practice trace.
- docs/SCREENSHOTS.md — capture status and exact manual screenshot steps.
- screenshots/ — captured interface images, if available in the run environment.

## Limitations

The model is single-level and sequential. It does not model virtual-to-physical address translation, page tables, TLBs, multilevel caches, write-back, dirty bits, coherence, prefetching, contention, or cycle-accurate memory latency. Runtime is the measured host-side simulation-loop time for a particular run, not a hardware performance result. The selected address width is a validation and display limit for byte addresses.
