# Genesis hardware development roadmap (directive §17)

Measured 2026-12-31 by lane L9-dotgithub. **Every "current limitation" below is a measured state, not a
guess, and is cited.** No row claims compatibility with equipment that has not been evaluated, and no row
names a partner, supplier, institution, funding commitment or delivery date — none exists in any record
this lane read. Where a dependency is an owner decision, it says so.

## Baseline: what the estate has actually run on

| Fact | Measured source |
|---|---|
| The only execution-verified platform in the whole estate is **linux-x64** | Studio `platform-support-declaration.json` (v1.0.0 asset, 2468 B, `sha256:075c9f54…`); five of six targets `PENDING` with `"evidence": []` |
| Even that verified target disclaims hardware work | same file: "Installation, signing, upgrade and qualification remain unassessed"; `refusal`: "no target is QUALIFIED by this document. Architecture-level portability is never offered as evidence." |
| The published SDK bundles contain no binaries | `portable-sdk-release-windows-2025.zip` = 4,587 B / 7 text files; `scope.txt`: "no desktop installer, signing or physical acceptance" |
| Physical readiness is an open item the estate tracks itself | ZARC ships `.github/workflows/verify-physical-readiness-inventory.yml` (referenced at `main`), i.e. the question is already a first-class gate rather than a claim |
| The verifier needs a native C toolchain to do its real work | `source-lock.json` files include `tests/peers/arrow_observation.c`, `automotive_abi.c`, `fmi_observation.c` and a 28,757-byte `requirements-verification.txt` |
| Recorded build host facts are text, not hardware | `python.txt` = `Python 3.12.10`, `runner.txt` = `Runner: Windows X64`, `BUILD_SHA` = 41 bytes |
| The review host itself is not qualified for hardware work | No native toolchains, no GPU/accelerator stack, no browser engine present; suites are host-conditional |

Consequence for this roadmap: **the estate is a software-rendered engineering environment that has never
been shown against a physical instrument.** That is the true starting line, and every category below is
written from it. Software-rendered measurement is not hardware-accelerated qualification.

---

## 1. Laboratory measurement instruments (oscilloscope, logic analyzer, bench DMM/signal source)

| Field | Assessment |
|---|---|
| Engineering purpose | Replace the synthetic signal source in the Studio/ZARC loop with an instrument-observed waveform, so a signal in the evidence record has a physical referent instead of a generator. |
| Current limitation | **None measured.** Signals in these trees are synthetic, fixture, simulated or host-reference — the estate says so explicitly in Studio's release record and in OAIF's "runtime evidence … is synthetic, fixture, simulated or host-reference only". No instrument model, calibration certificate or capture exists in any repository. |
| Planned activity | Define a capture contract (one instrument channel → one OAIF-described signal sample set) and prove correlation on a single controlled waveform before any second instrument or vendor is touched. |
| Expected deliverable | A bench-correlation example: instrument model, settings, calibration date, raw capture, the derived OAIF signal, and a recorded delta between simulated and measured. |
| Integration effort | **Medium.** The contract work is specification-sized; the risk is timebase and unit alignment, not code volume. |
| Validation method | Repeat the same capture ≥3 times; publish raw plus derived with digests; a second reviewer reproduces the correlation from the archive alone. Compatibility is claimed only after this exists. |
| Dependencies | Access to a named instrument; a calibration status; owner decision on publishing vendor/model identifiers. |
| Sponsor relevance | Highest scientific value per unit of effort — an evidence chain that terminates in a measurement rather than a generator is what distinguishes engineering evidence from simulation output. |
| Public benefit | A reproducible open bench-correlation recipe, with raw data, that anyone with the same instrument can re-run. |

## 2. Embedded development boards

| Field | Assessment |
|---|---|
| Engineering purpose | Exercise the portable C/C++ contract against a real target so "portable" is a tested property rather than a directory name. |
| Current limitation | The published "portable SDK" is a provenance bundle (see baseline), and its own `scope.txt` disclaims installer and signing. `ZARC:src` carries embedded contract material but **no board build, no toolchain pin and no target artifact** was located by this lane. |
| Planned activity | One named board, one sample interface, one reproducible build command; the SDK bundle should either ship the artifacts its name implies or be renamed. |
| Expected deliverable | Board-specific build log, the flashed binary's digest, observed behaviour against the contract, and a written statement of what did *not* work. |
| Integration effort | **Medium-high.** Cross-compilation and debugger access are environment work, and the artifact-naming defect must be fixed in the distribution lane first. |
| Validation method | Clean-room rebuild from recorded toolchain versions; digest equality of the resulting binary; observed interface behaviour recorded against expected. |
| Dependencies | Board acquisition (owner); ZARC distribution lane resolving the 1.0.0-vs-6.0.0 artifact split; a documented toolchain pin. |
| Sponsor relevance | Direct — a supplier or semiconductor vendor evaluating portability can test this claim in an afternoon, which is rare in a specification. |
| Public benefit | An open, reproducible port recipe instead of a portability adjective. |

## 3. Automotive reference platforms (ECU-class targets)

| Field | Assessment |
|---|---|
| Engineering purpose | Show that a vehicle-grade target can consume the interface contract without a bespoke shim. |
| Current limitation | **Nothing is qualified.** ZARC's release record names "Target ECU, board, host and production hardware qualification remains open" as an outstanding item; OAIF's register carries `hardware_and_runtime_qualification: NOT_RUN` and `external_binding_qualification: NOT_RUN` among its 7 `NOT_RUN` gates. |
| Planned activity | Treat this as the *last* hardware category, after 1, 2 and 5 have produced a method. Any earlier claim would be marketing. |
| Expected deliverable | A conformance-vector execution report on one named reference platform, or an explicit written statement of why a chosen platform was rejected. |
| Integration effort | **High.** Toolchain, licensing, safety classification and possibly a legal instrument all attach here. |
| Validation method | The OAIF conformance vectors, executed on-target, with the verifier pinned to the same revision as the specification — which today it is not (`source-lock.json` pins OAIF 260 commits behind). |
| Dependencies | Platform access; rights clearance (`rights_clearance: NOT_RECORDED`); verifier release identity; a reconciled carried `release.json`. |
| Sponsor relevance | Highest commercial salience and the least defensible today; say so rather than implying reachability. |
| Public benefit | One honest on-target report would be the first public evidence of its kind for this contract family. |

## 4. Communication laboratory interfaces (bus analysers, transceiver/harness interfaces)

| Field | Assessment |
|---|---|
| Engineering purpose | Observe real bus traffic described by the interface contract, so "vendor-neutral interchange" is checked against a wire rather than a file. |
| Current limitation | Bindings are declared, not externally qualified: OAIF's register reads `global_binding_completion: BLOCKED`, `bindings.completion: BLOCKED`, and `120` catalog entries with `unqualified_entries 120` and `fully_qualified 0`. No analyser capture exists in any repository. |
| Planned activity | Pick exactly one binding, define an isolated lab scope (two nodes, no vehicle, no public network), and capture one exchange end-to-end. |
| Expected deliverable | Capture file, decode, the OAIF records produced from it, and a written list of the semantic gaps the capture exposed. |
| Integration effort | **Medium**, dominated by capture format work rather than by the contract. |
| Validation method | Independent re-decode of the same capture by a second person using only published tooling; agreement on the resulting record set. |
| Dependencies | Analyser hardware and its export format; an isolated bench; the OAIF bindings lane reaching a testable surface. |
| Sponsor relevance | Strong for suppliers, because this is where interoperability actually breaks and where a neutral record has procurement value. |
| Public benefit | Open capture fixtures with decoders — reusable test material for anyone implementing the same binding. |

## 5. GPU / accelerator platforms

| Field | Assessment |
|---|---|
| Engineering purpose | Determine whether simulation and Studio visualisation retain fidelity and responsiveness at realistic model sizes, and whether accelerator-backed evidence differs materially from software-rendered evidence. |
| Current limitation | **No accelerator evidence exists, and its absence is stated.** No PyTorch or native accelerator stack is present on the review host; the platform declaration's `local-probe` evidence names only Node and Python on a CPU host (`7.0.0-1020-azure`); Studio's verification is functional rather than graphical. |
| Planned activity | Profile the visualization and simulation load on one named GPU and one CPU-only host under an identical recorded workload, before drawing any accelerator conclusion. |
| Expected deliverable | Frame-time, startup, memory and VRAM series for a named workload on named hardware, plus an explicit statement of which measurements software rendering cannot substitute for. |
| Integration effort | **Medium.** The instrumentation is a harness, and Studio already has a performance harness in scope on the quality lane to attach to. |
| Validation method | Repeat each run ≥5 times; publish raw series and the harness commit, not a summary chart; report variance rather than a mean alone. |
| Dependencies | A machine with a documented GPU; a named workload; the Studio performance harness landing; browser-engine availability on the test host (currently absent). |
| Sponsor relevance | The most legible demonstration for workstation and hardware sponsors, and the easiest to overstate — worth pairing with the "no target is QUALIFIED" language already in the estate. |
| Public benefit | A published profiling method and dataset for vehicle-model rendering, which does not currently exist openly. |

## 6. Controlled virtual + physical integration equipment

| Field | Assessment |
|---|---|
| Engineering purpose | Prove the specific claim Genesis rests on: that a virtual model and a permitted physical counterpart produce reconcilable evidence for the same scenario. |
| Current limitation | The virtual side exists and is advancing — the ZARC candidate commit adds a virtual-lab snapshot option (`simulation/virtual-lab/surface_report.py` plus a new test file, both confirmed in that commit's `changed_paths`) — but the physical side has **no counterpart at all**. The `reference-source-comparison.json` record already flags that a snapshot option is not an integration verdict. |
| Planned activity | Define one narrow scenario, run it in the virtual lab and once against a permitted physical input, and write down every point where they fail to agree. |
| Expected deliverable | A virtual/physical reconciliation report for one scenario: inputs, outputs, deltas, and unresolved disagreements. |
| Integration effort | **High** — this is the first category that requires both halves to be simultaneously true. |
| Validation method | Same-scenario, same-revision replay: the virtual run is reproducible from its snapshot, and the physical run is reproducible from its capture; disagreement beyond a stated tolerance is a finding, not a rounding error. |
| Dependencies | Categories 1 and 4 complete; a reconciled verifier pin; a documented supported scope for the virtual lab. |
| Sponsor relevance | This is the capability the initiative is actually selling; it is also the least demonstrated, and the package must present it that way. |
| Public benefit | A published method for showing where a digital twin stops matching the bench — arguably the most useful artifact in the whole roadmap. |

## 7. Engineering workstations

| Field | Assessment |
|---|---|
| Engineering purpose | Establish what hardware a working installation actually requires, so a contributor or evaluator can decide in one step whether they can participate. |
| Current limitation | **Undocumented and unmeasured.** No minimum or recommended specification is published for any component; five of six Studio platform targets are `PENDING` with zero evidence; the estate's only verified execution record is a CI runner and one Azure VM probe. |
| Planned activity | Publish a measured baseline: install and run the supported workflow on one Linux and one Windows machine, recording CPU, RAM, GPU, disk and wall-clock timings. |
| Expected deliverable | A requirements table with an evidence link per cell, and an explicit list of platforms where the numbers were never taken. |
| Integration effort | **Low** — the cheapest category here and the one most likely to be skipped, because it is unglamorous. |
| Validation method | A third party follows only the published table on a machine they own and reports whether it held. |
| Dependencies | Nothing external; blocked only by the installation evidence missing from the installation gate. |
| Sponsor relevance | Directly useful to workstation vendors and to any sponsor evaluating adoption cost; low promotional value, high practical value — keep it that way round. |
| Public benefit | Honest system requirements, which for a simulation tool is a genuinely scarce artifact. |

## 8. Hardware-in-the-loop (HIL)

| Field | Assessment |
|---|---|
| Engineering purpose | Close the loop between model and real-time physical plant, and measure the estate against a timing regime it has never been asked to meet. |
| Current limitation | **Absent, and not approached.** No HIL rig, no real-time target, no latency or determinism measurement exists; `hardware_and_runtime_qualification: NOT_RUN`; the SDK bundle disclaims physical acceptance; and the estate's own safety posture is stated as "informed by, but not certified against, ISO 26262 / ASPICE". |
| Planned activity | Do not begin here. Sequence it after 1, 2, 5 and 6, and treat the first step as a determinism assessment of the existing runtime rather than as rig procurement. |
| Expected deliverable | Initially: a written statement of whether the architecture can support deterministic loop timing at all, and what would have to change. Only then, a single closed-loop scenario. |
| Integration effort | **Highest in the roadmap.** Real-time constraints are architectural, so retrofitting is likely to be redesign. |
| Validation method | Recorded loop latency distribution under load, jitter against a stated bound, and a fault-injection pass; results published with the raw timing data. |
| Dependencies | Every earlier category; an owner decision on safety classification; a documented supported scope that does not imply road-worthiness or certification. |
| Sponsor relevance | The natural sponsor conversation and the one most likely to be over-claimed. It is last on this list on purpose. |
| Public benefit | If achieved: an open HIL reference setup for interface conformance, which no vendor in this space currently publishes. |

## Sequencing and honesty constraints

Cheapest-and-most-convincing first: **7 (workstations) → 5 (GPU) → 1 (instruments) → 4 (comm lab) →
2 (boards) → 6 (virtual+physical) → 3 (reference platforms) → 8 (HIL)**. Categories 7 and 5 produce
evidence with no external dependency; 3 and 8 depend on owner decisions and rights clearance that this
lane cannot make.

Three constraints apply to every row and are restated because the temptation to relax them is the entire
risk in this section:

1. **No compatibility claim before its validation method has been executed and published.** A planned
   activity is not a supported target.
2. **No invented partnerships, equipment ownership, funding or dates.** None were found in any record, so
   none are asserted here. Equipment selection and priorities **require owner input**.
3. **No implication of vehicle deployment, functional safety certification or production readiness.**
   Nothing published here is meant to run in a vehicle on a road, and none of the process language in
   these repositories certifies against ISO 26262 or ASPICE.

## Provenance

Provenance: DELEGATED_AGENT_GENESIS_L9_DOTGITHUB_2026-12-31. Internal engineering review. Every
limitation above is cited to a measured artifact; every effort estimate is an unqualified engineering
judgement and is labelled as such. No equipment was evaluated by this lane, no compatibility was
established, and no commitment was made on anyone's behalf.
