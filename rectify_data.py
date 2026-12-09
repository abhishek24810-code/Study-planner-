def make_topic(id, branches, year, subject, title, gist, intro, derivation, table_headers, table_rows, formulas, example, apps, pitfalls):
    return {
        "id": id, "branches": branches, "year": year, "subject": subject, "title": title,
        "gist": gist, "intro": intro, "derivation": derivation,
        "tableHeaders": table_headers, "tableRows": table_rows,
        "formulas": formulas, "example": example, "apps": apps, "pitfalls": pitfalls
    }

RECTIFIED_TOPICS = {
    "ece-micro": make_topic(
        "ece-micro", ["ece"], 3, "micro",
        "8086 Architecture, Pipelining, Segmented Memory & Addressing Modes",
        "8086 splits into BIU (6-byte prefetch queue, physical address = Segment×16 + Offset) and EU (16-bit ALU, flags, registers) for 2-stage instruction pipelining.",
        "The Intel 8086 is the foundational 16-bit microprocessor that launched the x86 architecture. Unlike earlier 8-bit CPUs (8085) that fetched and executed instructions sequentially, the 8086 divides internal hardware into two independent units operating in parallel: the Bus Interface Unit (BIU) and the Execution Unit (EU). While the EU decodes and executes the current instruction, the BIU simultaneously fetches upcoming instruction bytes into a 6-byte FIFO Prefetch Queue, achieving 2-stage instruction pipelining.\n\nTo address 1 MB of physical memory (2²⁰ bytes = 00000H to FFFFFH) using 16-bit registers, the 8086 uses Segmented Memory: four 16-bit segment registers (CS, DS, SS, ES) define 64 KB overlapping segments, shifted left by 4 bits and added to a 16-bit offset.",
        [
            "Bus Interface Unit (BIU): Contains 16-bit segment registers (CS, DS, SS, ES), Instruction Pointer (IP), address summer, and a 6-byte instruction prefetch queue.",
            "Physical Address Generation: 20-bit Physical Address = (Segment Register × 10H) + 16-bit Offset. Shifting segment left by 4 bits places it on the 20-bit address bus.",
            "Execution Unit (EU): Contains 16-bit ALU, 4 general-purpose registers (AX, BX, CX, DX—each splittable into H/L bytes), pointers/index registers (SP, BP, SI, DI), and 16-bit Flag Register (9 active flags: 6 status + 3 control TF, IF, DF).",
            "Minimum vs Maximum Mode: Pin MN/MX' = 1 enables Minimum Mode (single CPU, 8086 generates RD', WR', ALE directly); MN/MX' = 0 enables Maximum Mode (8288 bus controller for 8087 math coprocessor).",
            "Key Addressing Modes: Immediate (`MOV AX, 1234H`), Register (`MOV AX, BX`), Direct (`MOV AX, [5000H]`), Register Indirect (`MOV AX, [BX]`), Indexed (`MOV AX, [SI+20H]`), Based-Indexed (`MOV AX, [BX+SI]`).",
            "Pipeline Flush on Branching: Whenever `JMP`, `CALL`, or `RET` executes, the 6-byte prefetch queue is invalidated and reloaded from the new target address."
        ],
        ["Segment / Register", "Default Offset", "Primary Role"],
        [
            ["Code Segment (CS)", "IP (Instruction Pointer)", "Stores executable machine instructions"],
            ["Data Segment (DS)", "BX, SI, or DI", "Stores program variables and arrays"],
            ["Stack Segment (SS)", "SP or BP", "Stores return addresses, PUSH/POP data"],
            ["Extra Segment (ES)", "DI (String ops)", "Destination string buffer (`MOVSB`)"]
        ],
        ["Physical Address = (Segment << 4) + Offset", "Max Physical Memory = 2²⁰ = 1 MB (00000H–FFFFFH)", "Each Segment Size = 2¹⁶ = 64 KB"],
        "Problem: In an 8086 microprocessor, CS = 348AH, IP = 4214H, DS = 2000H, BX = 1050H, and SI = 0200H. Calculate (a) the 20-bit physical address of the next instruction, and (b) the physical data address for `MOV AX, [BX+SI]`.\nStep 1 (Instruction Physical Address): Shift CS left by 4 bits → 348A0H. Add IP → 348A0H + 4214H = 38AB4H.\nStep 2 (Data Offset): Effective Address EA = BX + SI = 1050H + 0200H = 1250H.\nStep 3 (Data Physical Address): Shift DS left by 4 bits → 20000H. Add EA → 20000H + 1250H = 21250H.",
        "Legacy x86 bootloaders, industrial PLC controllers, embedded x86 real-time instrumentation, and foundational computer architecture education.",
        "Remember that `BP` defaults to Stack Segment `SS`, whereas `BX`, `SI`, and `DI` default to Data Segment `DS`—unless overridden by a segment prefix like `ES:[BX]`!"
    ),
    "cse-dsa-1": make_topic(
        "cse-dsa-1", ["cse"], 2, "cse-dsa",
        "Asymptotic Complexity, Balanced Trees (AVL) & Graph Shortest Paths",
        "Master Theorem solves divide-and-conquer recurrences. AVL trees enforce |balance factor| ≤ 1 for O(log n) search. BFS uses Queue; Dijkstra handles non-negative weights.",
        "Algorithm analysis measures how execution time and memory scale as input size n grows toward infinity, independent of CPU clock speed. Asymptotic notations—Big-O (upper bound), Big-Omega (lower bound), and Big-Theta (tight bound)—let engineers compare Merge Sort O(n log n) against Bubble Sort O(n²) rigorously.\n\nTo organize dynamic data efficiently, self-balancing Binary Search Trees (AVL and Red-Black trees) guarantee O(log n) lookup, insertion, and deletion by preventing skewed chains. Meanwhile, Graph algorithms—Breadth-First Search (BFS), Depth-First Search (DFS), and Dijkstra's algorithm—solve routing, dependency resolution, and network connectivity problems.",
        [
            "Master Theorem: For T(n) = a T(n/b) + Θ(n^d) with a ≥ 1, b > 1: Compare log_b(a) vs d. Case 1 (log_b a > d): T(n) = Θ(n^{log_b a}). Case 2 (log_b a = d): T(n) = Θ(n^d log n). Case 3 (log_b a < d): T(n) = Θ(n^d).",
            "AVL Tree Rotations: Balance Factor BF = height(Left) - height(Right) ∈ {-1, 0, +1}. Violations trigger LL (Right rotate), RR (Left rotate), LR (Left-then-Right), or RL (Right-then-Left) rotations in O(1) time.",
            "Binary Heaps & Priority Queues: Complete binary tree stored in an array (parent i/2, children 2i, 2i+1). Building a heap takes O(n) bottom-up; extract-min/max takes O(log n).",
            "BFS vs DFS: BFS explores level-by-level using a FIFO Queue (finds shortest unweighted path in O(V+E)). DFS explores deep using a Stack/Recursion (detects cycles, computes Topological Sort and Strongly Connected Components).",
            "Dijkstra's Shortest Path: Greedily relaxes outgoing edges from the closest unvisited vertex using a Min-Heap in O((V + E) log V) time, valid strictly when all edge weights w ≥ 0."
        ],
        ["Algorithm / Structure", "Time Complexity", "Space", "Key Constraint"],
        [
            ["Binary Search / AVL Lookup", "O(log n)", "O(1) / O(n)", "Sorted array / balanced tree"],
            ["Merge Sort", "O(n log n) worst", "O(n)", "Stable, guaranteed bound"],
            ["Quick Sort", "O(n log n) avg, O(n²) worst", "O(log n)", "In-place, cache-friendly"],
            ["Dijkstra (Min-Heap)", "O((V + E) log V)", "O(V)", "Fails on negative edge weights"],
            ["Bellman-Ford", "O(V · E)", "O(V)", "Handles negative weights & detects cycles"]
        ],
        ["T(n) = a T(n/b) + Θ(n^d)", "AVL Height h ≤ 1.44 log_2(n + 2)", "Dijkstra: O((V + E) log V)"],
        "Problem: Solve T(n) = 4 T(n/2) + n² using the Master Theorem, and trace Dijkstra from source A on edges A→B(4), A→C(1), C→B(2), B→D(1).\nStep 1 (Master Theorem): a = 4, b = 2, d = 2. Compute log_b(a) = log_2(4) = 2. Since log_b(a) = d = 2 → Case 2 applies: T(n) = Θ(n² log n).\nStep 2 (Dijkstra Init): dist = {A:0, B:∞, C:∞, D:∞}.\nStep 3 (Pop A): Relax B→4, C→1. Pop C (dist 1): Relax C→B gives 1 + 2 = 3 < 4 → Update B = 3!\nStep 4 (Pop B): Relax B→D gives 3 + 1 = 4 → Final shortest distances: A=0, C=1, B=3, D=4.",
        "Database B-Tree indexing, Google Maps shortest-path routing, compiler AST symbol tables, and Linux process scheduler Red-Black trees.",
        "Never apply Dijkstra to graphs with negative edge weights—use Bellman-Ford O(VE) instead. Also remember building a Binary Heap takes O(n), NOT O(n log n)!"
    ),
    "cse-sys-1": make_topic(
        "cse-sys-1", ["cse"], 3, "cse-sys",
        "OS Deadlocks, Virtual Memory (Paging/TLB) & TCP/IP Reliability",
        "Deadlock requires all 4 Coffman conditions. Effective Memory Access Time EMAT = h(c+m) + (1-h)(c+2m). TCP guarantees reliable ordered delivery via 3-way handshake and congestion control.",
        "Modern Operating Systems multiplex CPU cores and physical RAM safely across hundreds of processes. Virtual Memory gives each process a private contiguous address space divided into fixed-size Pages mapped to physical Frames via a Page Table, accelerated by a hardware Translation Lookaside Buffer (TLB) cache.\n\nWhen processes compete for non-shareable locks or I/O devices, Deadlocks can freeze execution permanently unless prevented or avoided (Banker's Algorithm). Meanwhile, Computer Networks rely on the TCP/IP stack to turn unreliable IP packet routing into reliable, congestion-controlled byte streams.",
        [
            "Four Coffman Deadlock Conditions (All 4 must hold simultaneously): (1) Mutual Exclusion, (2) Hold and Wait, (3) No Preemption, (4) Circular Wait. Breaking ANY one prevents deadlock.",
            "Virtual Memory & Page Faults: Virtual Address = (Page Number p, Offset d). Page Table maps p → Frame f. If Valid bit = 0, hardware traps to OS (Page Fault) to load page from disk.",
            "TLB & EMAT: With TLB hit ratio h, TLB lookup time c, and RAM access time m: EMAT = h(c + m) + (1 - h)(c + 2m) (assuming 1-level page table).",
            "Page Replacement Algorithms: Optimal (Belady's, theoretical best), FIFO (simple but suffers Belady's Anomaly), LRU (evicts least recently used; stack property guarantees no Belady's Anomaly).",
            "TCP 3-Way Handshake & Flow/Congestion Control: Client sends SYN(seq=x) → Server replies SYN-ACK(seq=y, ack=x+1) → Client sends ACK(ack=y+1). Window size = min(rwnd, cwnd); Slow Start doubles cwnd exponentially up to ssthresh."
        ],
        ["Subsystem / Protocol", "Key Mechanism", "Performance / Guarantee"],
        [
            ["FIFO vs LRU Paging", "Queue vs Recency stack", "LRU has NO Belady's Anomaly"],
            ["Banker's Algorithm", "Checks Safe Sequence before alloc", "Deadlock Avoidance (O(m·n²))"],
            ["TCP vs UDP", "Connection-oriented vs Connectionless", "TCP: reliable ordered; UDP: low-latency"],
            ["TCP Congestion Control", "AIMD (Slow Start + Cong. Avoidance)", "Halves cwnd on 3 duplicate ACKs"]
        ],
        ["EMAT = h(c + m) + (1 - h)(c + 2m)", "Physical Addr = (Frame_f × PageSize) + Offset_d", "TCP Throughput ≤ MSS × cwnd / RTT"],
        "Problem: A paging system has TLB lookup time c = 10 ns, main memory access time m = 100 ns, and TLB hit ratio h = 92%. Compute Effective Memory Access Time (EMAT) and percentage slowdown vs direct RAM.\nStep 1 (Hit Case): Time = c + m = 10 + 100 = 110 ns (probability 0.92).\nStep 2 (Miss Case): Time = c + 2m = 10 + 200 = 210 ns (probability 0.08).\nStep 3 (EMAT): EMAT = 0.92(110) + 0.08(210) = 101.2 + 16.8 = 118.0 ns (only 18% overhead over raw 100 ns RAM!).",
        "Linux/Windows virtual memory managers, PostgreSQL database buffer pools, HTTP/3 & TLS web servers, and cloud container isolation.",
        "Always check whether the TLB access time c is added on a miss as well—in standard formulas, you check the TLB first (c) before discovering a miss and accessing RAM twice (2m)!"
    ),
    "cse-ml-1": make_topic(
        "cse-ml-1", ["cse"], 4, "cse-ml",
        "Gradient Descent, Bias-Variance Tradeoff, Regularization & CAP Theorem",
        "Gradient Descent updates θ := θ - α∇J(θ). L1 (Lasso) zeroes weights; L2 (Ridge) shrinks smoothly. CAP Theorem: under partition P, choose CP or AP.",
        "Machine Learning algorithms learn patterns by minimizing a Loss Function J(θ) over training data. However, minimizing training loss alone causes Overfitting (high variance, memorizing noise), while an overly rigid model suffers Underfitting (high bias). Balancing the Bias-Variance Tradeoff via cross-validation and L1/L2 Regularization is essential for real-world generalization.\n\nIn production backend engineering, distributed databases face Eric Brewer's CAP Theorem: when a network partition splits a cluster, engineers must explicitly choose between strong Consistency (CP) and high Availability (AP).",
        [
            "Gradient Descent Variants: Batch GD computes gradient over all N samples (exact, slow); Stochastic GD (SGD) uses 1 sample (noisy, fast); Mini-Batch GD uses b samples (GPU-optimal).",
            "Bias-Variance Decomposition: Expected Test Error = Bias² + Variance + Irreducible Noise. Complex models (deep trees/high-degree polynomials) reduce Bias but increase Variance.",
            "Regularization (L2 Ridge vs L1 Lasso): Ridge adds λ Σθ_j² (shrinks weights smoothly, keeps all features); Lasso adds λ Σ|θ_j| (diamond constraint produces sparse models by zeroing irrelevant weights).",
            "Classification Metrics: Precision P = TP/(TP+FP), Recall R = TP/(TP+FN), F1 = 2·P·R/(P+R). Critical for imbalanced classes where Accuracy misleads.",
            "CAP Theorem (Consistency, Availability, Partition Tolerance): Network Partitions (P) are inevitable in distributed networks, so systems trade off CP (reject writes during split to stay consistent, e.g., HBase/ZooKeeper) vs AP (serve stale reads to stay available, e.g., Cassandra/DynamoDB)."
        ],
        ["Concept / Metric", "Formula / Property", "When to Use"],
        [
            ["L1 Regularization (Lasso)", "J(θ) + λ Σ|θ_j|", "Feature selection (sparse weights)"],
            ["L2 Regularization (Ridge)", "J(θ) + λ Σθ_j²", "Correlated features, prevents weight blowup"],
            ["F1 Score", "2·P·R / (P + R)", "Fraud detection, medical diagnosis (imbalanced)"],
            ["CP vs AP Database", "Consistency vs Availability under P", "CP: Banking; AP: Social feeds / shopping carts"]
        ],
        ["θ := θ - α ∇J(θ)", "F1 = 2 · (P · R) / (P + R)", "Total Error = Bias² + Variance + σ²"],
        "Problem: A fraud detector flags 100 transactions: 80 are actual fraud (TP=80, FP=20), and it misses 40 actual frauds (FN=40) out of 10,000 transactions. Compute Accuracy, Precision, Recall, and F1.\nStep 1 (Precision): P = 80 / (80 + 20) = 0.80 (80%).\nStep 2 (Recall): R = 80 / (80 + 40) = 80 / 120 = 0.667 (66.7%).\nStep 3 (F1 Score): F1 = 2 × (0.80 × 0.667) / (0.80 + 0.667) = 1.067 / 1.467 = 0.727.\nStep 4 (Accuracy Trap): Accuracy = (9860 + 80)/10000 = 99.4%, yet 1/3 of all fraud escaped!",
        "Credit-card fraud scoring, medical imaging classifiers, recommendation engines, and geo-distributed cloud databases.",
        "Never skip feature scaling (Standardization) before Gradient Descent or L1/L2 Regularization—unscaled features distort step sizes and penalize small-unit weights unfairly!"
    ),
    "eee-pwr-1": make_topic(
        "eee-pwr-1", ["eee"], 2, "eee-pwr",
        "Single-Phase Transformers, Equivalent Circuit & 3-Phase Induction Motors",
        "Transformer max efficiency occurs when Iron loss P_i = Copper loss x²P_cu. 3-phase induction motor synchronous speed N_s = 120f/P and slip s = (N_s - N_r)/N_s.",
        "Transformers are static electromagnetic devices that transfer AC power between circuits at different voltage levels via mutual magnetic flux, keeping frequency unchanged. Their efficiency exceeds 98% because they have no moving parts, incurring only constant core (hysteresis + eddy current) losses and load-dependent I²R copper losses.\n\nThree-phase Induction Motors are the workhorses of global industry—converting electrical power into mechanical shaft torque via a rotating magnetic field produced by 3-phase stator currents, without needing brushes or slip rings in squirrel-cage designs.",
        [
            "Transformer EMF Equation: E = 4.44 · f · N · Φ_m (RMS). Turns ratio V₁/V₂ ≈ N₁/N₂ = I₂/I₁.",
            "Efficiency & Maximum Efficiency Condition: η = (x·S·cosφ) / (x·S·cosφ + P_i + x²·P_cu,fl), where x is fraction of full load. Maximum efficiency occurs when P_i = x² P_cu,fl → x = √(P_i / P_cu,fl).",
            "Open-Circuit & Short-Circuit Tests: OC test (rated voltage, LV side) measures core loss P_i and magnetizing branch (R_0, X_m); SC test (rated current, HV side) measures full-load copper loss P_cu and series impedance (R_eq, X_eq).",
            "Induction Motor Rotating Field & Slip: Synchronous speed N_s = 120 f / P (rpm). Rotor speed N_r = N_s (1 - s), where slip s = (N_s - N_r) / N_s. Rotor current frequency f_r = s · f.",
            "Induction Motor Torque: T ∝ (s E₂² R₂) / (R₂² + (s X₂)²). Maximum torque T_max occurs at slip s_m = R₂ / X₂ (independent of R₂ for T_max magnitude, but adding rotor resistance shifts T_max to starting s = 1!)."
        ],
        ["Machine / Test", "Key Formula", "Physical Meaning"],
        [
            ["Transformer Max η", "P_i = x² · P_cu,fl", "Constant core loss equals variable copper loss"],
            ["Voltage Regulation", "(E₂ - V₂) / V₂ × 100%", "Zero/negative possible at leading PF"],
            ["Induction Motor Slip", "s = (N_s - N_r) / N_s", "s = 1 at standstill, s ≈ 0.02–0.05 at full load"],
            ["Rotor Copper Loss", "P_rcu = s · P_g", "Air-gap power P_g splits into s·P_g (loss) + (1-s)P_g (mech)"]
        ],
        ["E = 4.44 f N Φ_m", "N_s = 120 f / P,   f_r = s · f", "η_max load fraction x = √(P_i / P_cu,fl)"],
        "Problem: A 100 kVA, 11 kV/400 V transformer has iron loss P_i = 900 W and full-load copper loss P_cu = 1600 W. Find (a) load kVA for maximum efficiency, and (b) max efficiency at 0.85 PF lagging. Also find rotor frequency of a 4-pole, 50 Hz motor at 1440 rpm.\nStep 1 (Max η Load): x = √(900 / 1600) = 3/4 = 0.75 → Load = 0.75 × 100 = 75 kVA.\nStep 2 (Max η Value): Output = 75,000 × 0.85 = 63,750 W. Total loss = 900 + 900 = 1800 W. η_max = 63,750 / (63,750 + 1800) = 97.25%.\nStep 3 (Motor Slip & f_r): N_s = 120×50/4 = 1500 rpm; s = (1500-1440)/1500 = 0.04; f_r = 0.04 × 50 = 2 Hz.",
        "Grid step-up/step-down substations, industrial CNC/pump drives, EV induction motors, and HVAC compressors.",
        "Never open-circuit the secondary of an energized Current Transformer (CT)—massive flux saturation induces lethal kilovolts!"
    ),
    "eee-pe-1": make_topic(
        "eee-pe-1", ["eee"], 3, "eee-pe",
        "DC-DC Converters (Buck, Boost, Buck-Boost) & Controlled Rectifiers",
        "Volt-second balance gives Buck V_o = D·V_in, Boost V_o = V_in/(1-D), Buck-Boost V_o = -V_in·D/(1-D). 1-phase bridge controlled rectifier outputs V_dc = (2V_m/π)cos(α).",
        "Linear voltage regulators waste excess voltage as heat (P_loss = (V_in - V_out)I_load), giving terrible efficiency when stepping 48 V down to 5 V. Switched-Mode Power Supplies (SMPS) use high-frequency MOSFET/IGBT switches, inductors, and capacitors to transfer energy packets with >92% efficiency.\n\nIn steady-state Continuous Conduction Mode (CCM), two conservation laws govern all DC-DC topologies: Inductor Volt-Second Balance (average inductor voltage over one period is zero) and Capacitor Charge Balance (average capacitor current is zero).",
        [
            "Inductor Volt-Second Balance: ∫_0^{T_s} v_L(t) dt = 0 → V_L,on · D T_s + V_L,off · (1 - D) T_s = 0, where Duty Cycle D = T_on / T_s.",
            "Buck (Step-Down) Converter: Switch ON: v_L = V_in - V_o. Switch OFF (diode conducts): v_L = -V_o. Balance: (V_in - V_o)D - V_o(1 - D) = 0 → V_o = D · V_in (0 ≤ V_o ≤ V_in).",
            "Boost (Step-Up) Converter: Switch ON: v_L = V_in. Switch OFF: v_L = V_in - V_o. Balance: V_in·D + (V_in - V_o)(1 - D) = 0 → V_o = V_in / (1 - D) (V_o ≥ V_in).",
            "Inductor Current Ripple (Buck): ΔI_L = [(V_in - V_o) · D] / (f_s · L). Boundary between CCM and DCM occurs when I_L,avg = ΔI_L / 2.",
            "1-Phase Full-Bridge SCR Controlled Rectifier (RLE/Continuous Load): Average DC voltage V_dc = (2 V_m / π) cos(α), where α is firing angle (0°–90° rectification, 90°–180° line-commutated inversion!)."
        ],
        ["Converter", "Ideal Gain (V_o / V_in)", "Key Design Note"],
        [
            ["Buck (Step-Down)", "D", "Discontinuous input current; low output ripple"],
            ["Boost (Step-Up)", "1 / (1 - D)", "Continuous input current; ESR limits D < 0.85"],
            ["Buck-Boost", "-D / (1 - D)", "Inverts output polarity; step-up or down"],
            ["1φ SCR Bridge (CCM)", "(2 V_m / π) cos(α)", "Can regenerate power back to AC grid for α > 90°"]
        ],
        ["V_o (Buck) = D · V_in", "V_o (Boost) = V_in / (1 - D)", "ΔI_L (Buck) = (V_in - V_o) D / (f_s L)"],
        "Problem: A Buck converter steps V_in = 48 V down to V_o = 12 V at switching frequency f_s = 50 kHz with L = 180 μH and load R = 6 Ω. Find (a) Duty cycle D, (b) average load current I_o, and (c) inductor current ripple ΔI_L.\nStep 1 (Duty Cycle): D = V_o / V_in = 12 / 48 = 0.25 (25%).\nStep 2 (Load Current): I_o = V_o / R = 12 / 6 = 2.0 A.\nStep 3 (Current Ripple): ΔI_L = [(48 - 12) × 0.25] / (50,000 × 180 × 10⁻⁶) = 9 / 9 = 1.0 A (peak-to-peak, so I_L swings from 1.5 A to 2.5 A → CCM!).",
        "USB-PD laptop/phone chargers, solar PV MPPT optimizers, EV DC-DC battery converters, and data-center 48 V-to-1 V VRM rails.",
        "Never operate an open-load Boost converter without overvoltage feedback—with no load to absorb inductor energy, V_o spikes destructively!"
    ),
    "eee-grid-1": make_topic(
        "eee-grid-1", ["eee"], 4, "eee-grid",
        "Per-Unit System, Load Flow (Gauss-Seidel / Newton-Raphson) & Transient Stability",
        "Per-unit Z_pu = Z_actual / Z_base normalizes grids across transformers. Newton-Raphson converges quadratically in load flow. Equal Area Criterion checks transient rotor stability.",
        "A national power grid interconnects hundreds of generators, transformers at multiple voltage levels (11 kV / 132 kV / 400 kV), and thousands of transmission lines. Analyzing such networks in actual Ohms and Volts is cumbersome due to transformer turns ratios. The Per-Unit (pu) System normalizes all quantities to a common MVA and kV base, making ideal transformers disappear as 1:1 links.\n\nPower System Analysis solves nonlinear AC Load Flow equations (Newton-Raphson) to verify bus voltages during normal operation, and applies the Swing Equation and Equal Area Criterion to guarantee generators remain synchronized after sudden line faults.",
        [
            "Per-Unit Base Conversion: Z_base = (kV_base)² / MVA_base. Converting from old base to new base: Z_pu,new = Z_pu,old × (MVA_new / MVA_old) × (kV_old / kV_new)².",
            "Bus Classification in Load Flow: (1) Slack/Swing Bus (|V|, δ=0° known; P, Q unknown—supplies losses); (2) PV/Generator Bus (P, |V| known; Q, δ unknown); (3) PQ/Load Bus (P, Q known; |V|, δ unknown).",
            "Gauss-Seidel vs Newton-Raphson (NR): GS is simple per iteration O(N) but converges slowly (linearly) as buses grow; NR uses Jacobian matrix J (quadratic convergence in 3–5 iterations regardless of grid size!).",
            "Power Angle & Swing Equation: Electrical power P_e = (E·V / X) sin(δ). Swing equation: (H / (π f)) (d²δ/dt²) = P_m - P_e = P_a (accelerating power).",
            "Equal Area Criterion: A synchronous machine remains transiently stable after a disturbance iff maximum available decelerating area A₂ ≥ accelerating area A₁ before clearing angle δ_c."
        ],
        ["Method / Bus", "Knowns / Complexity", "Key Advantage"],
        [
            ["Slack Bus", "|V|, δ = 0°", "Balances total grid real + reactive losses"],
            ["Newton-Raphson Load Flow", "Quadratic convergence (3–5 iters)", "Best for large 1000+ bus transmission grids"],
            ["Fast Decoupled Load Flow", "Decouples P-δ and Q-|V|", "Ultra-fast real-time contingency screening"],
            ["Equal Area Criterion", "A₁ (accel) ≤ A₂ (decel)", "Graphical transient stability check without solving ODEs"]
        ],
        ["Z_pu,new = Z_pu,old · (MVA_new/MVA_old) · (kV_old/kV_new)²", "P_e = (E V / X) sin(δ)", "M (d²δ/dt²) = P_m - P_e"],
        "Problem: A 50 MVA, 11 kV generator has subtransient reactance X'' = 0.20 pu on its own rating. Convert X'' to a common system base of 100 MVA, 22 kV, and find the 3-phase fault current (pu) at 1.0 pu terminal voltage on the new base.\nStep 1 (Base Conversion): Z_pu,new = 0.20 × (100 / 50) × (11 / 22)² = 0.20 × 2 × 0.25 = 0.10 pu.\nStep 2 (3-Phase Fault Current): I_f(pu) = V_pre / Z_pu,new = 1.0 / 0.10 = 10.0 pu.\nStep 3 (Actual Fault Current): I_base = 100 MVA / (√3 × 22 kV) = 2624.3 A → I_f = 10 × 2624.3 = 26.24 kA.",
        "SCADA/EMS national grid control centers, circuit breaker MVA interrupting capacity sizing, and renewable wind/solar grid-integration studies.",
        "Always square the voltage ratio (kV_old / kV_new)² when converting per-unit impedance, and make sure kV_base changes cleanly across transformer turns ratios!"
    ),
    "mech-th-1": make_topic(
        "mech-th-1", ["mech"], 2, "mech-thermo",
        "Laws of Thermodynamics, Entropy & Fluid Boundary Layers",
        "1st Law conserves energy (δQ = dU + δW); 2nd Law bounds max efficiency η_Carnot = 1 - T_L/T_H. Reynolds number Re = ρVD/μ separates laminar (<2000) and turbulent (>4000) pipe flow.",
        "Thermodynamics governs energy conversion between heat and mechanical work. The First Law establishes energy conservation across open (steady-flow turbine/nozzle) and closed systems, while the Second Law introduces Entropy (S) to show why 100% of heat can never be converted into continuous work—capping every heat engine below the reversible Carnot efficiency.\n\nIn Fluid Mechanics, viscosity causes real fluids to stick to pipe walls (no-slip condition), creating a velocity boundary layer and frictional head loss quantified by the Reynolds Number and Darcy-Weisbach equation.",
        [
            "First Law (Closed vs Steady-Flow Open): Closed: Q - W = ΔU (U is point function, Q & W are path functions). Steady-Flow Energy Equation (SFEE): h₁ + V₁²/2 + gz₁ + q = h₂ + V₂²/2 + gz₂ + w.",
            "Second Law & Carnot Theorem: No engine between T_H and T_L (in Kelvin) can exceed η_Carnot = 1 - T_L / T_H. For refrigerators, COP_R = T_L / (T_H - T_L); Heat Pump COP_HP = COP_R + 1.",
            "Clausius Inequality & Entropy: ∮ (δQ / T) ≤ 0. For any adiabatic process, ΔS_univ ≥ 0 (entropy increases due to friction/irreversibility).",
            "Reynolds Number (Pipe Flow): Re = (ρ V D) / μ = (V D) / ν (ratio of inertia force to viscous force). Re < 2000: Laminar (parabolic profile, f = 64/Re); Re > 4000: Turbulent.",
            "Darcy-Weisbach Head Loss: h_f = (f · L · V²) / (2 g D), where f is Darcy friction factor (4 × Fanning f_F)."
        ],
        ["Concept / Law", "Formula", "Key Condition / Regime"],
        [
            ["Carnot Heat Engine", "η = 1 - T_L / T_H", "Temperatures MUST be in Kelvin"],
            ["Heat Pump vs Refrigerator", "COP_HP = COP_R + 1", "HP delivers Q_H; Refrig extracts Q_L"],
            ["Laminar Pipe Friction", "f = 64 / Re", "Exact Hagen-Poiseuille (Re < 2000)"],
            ["Darcy Head Loss", "h_f = f L V² / (2 g D)", "Dominates long pipeline pumping power"]
        ],
        ["η_Carnot = 1 - T_L / T_H", "Re = ρ V D / μ", "h_f = (f L V²) / (2 g D)"],
        "Problem: A reversible Carnot heat engine receives 500 kJ of heat from a reservoir at 527°C and rejects heat to a sink at 27°C. Find (a) thermal efficiency and (b) work output. Also find Re for water (ρ = 1000 kg/m³, μ = 0.001 Pa·s) flowing at V = 1.5 m/s in a D = 0.04 m pipe.\nStep 1 (Kelvin Conversion): T_H = 527 + 273 = 800 K; T_L = 27 + 273 = 300 K.\nStep 2 (Carnot Efficiency & Work): η = 1 - (300 / 800) = 0.625 (62.5%). Work W = 0.625 × 500 = 312.5 kJ.\nStep 3 (Reynolds Number): Re = (1000 × 1.5 × 0.04) / 0.001 = 60,000 (> 4000 → Turbulent flow).",
        "Steam & gas power plants, industrial HVAC chillers, municipal water pipelines, and aerodynamic wind-tunnel testing.",
        "Always convert °C to Kelvin (+273.15) in Carnot, COP, and Ideal Gas equations, and check whether a problem gives Darcy friction factor f or Fanning factor f/4!"
    ),
    "mech-som-1": make_topic(
        "mech-som-1", ["mech"], 3, "mech-som",
        "Bending Stress, Shaft Torsion, Mohr's Circle & Euler Column Buckling",
        "Flexure: σ/y = M/I = E/R. Torsion: τ/r = T/J = Gθ/L. Mohr's circle doubles physical angles (θ → 2θ). Euler buckling: P_cr = π²EI / L_eff².",
        "Strength of Materials connects external mechanical loads (axial forces, bending moments, and twisting torques) to internal stresses and deformations so structures remain within safe yield limits. Under pure bending, normal stress varies linearly from zero at the Neutral Axis to maximum tension/compression at the outer fibers, while circular shafts under torsion experience maximum shear stress at the outer radius.\n\nWhen elements experience combined normal and shear stresses, Mohr's Circle graphically locates Principal Planes (zero shear) and Maximum Shear Stress. For long slender columns under compression, stability fails by sudden Euler Buckling long before material crushing.",
        [
            "Pure Bending (Flexure Formula): σ / y = M / I = E / R. Max bending stress σ_max = M · y_max / I = M / Z, where Section Modulus Z = I / y_max (for rectangle bh²/6; circle πd³/32).",
            "Pure Torsion of Circular Shafts: τ / r = T / J = G θ / L, where Polar Moment J = πd⁴/32 (solid) or π(D⁴ - d⁴)/32 (hollow). Power transmitted P = 2π N T / 60.",
            "Principal Stresses & Mohr's Circle: σ_{1,2} = (σ_x + σ_y)/2 ± √[((σ_x - σ_y)/2)² + τ_xy²]. Radius of Mohr's circle R = τ_max = (σ_1 - σ_2)/2. Physical rotation θ maps to 2θ on the circle.",
            "Euler's Column Buckling Load: P_cr = (π² E I_min) / L_eff², where effective length L_eff depends on end supports: Pinned-Pinned (L), Fixed-Free (2L), Fixed-Pinned (L/√2), Fixed-Fixed (L/2).",
            "Failure Theories: Tresca (Max Shear Stress, conservative for ductile steel: τ_max ≤ σ_y/2) vs Von Mises (Distortion Energy, most accurate for ductile metals)."
        ],
        ["Loading / Theory", "Formula", "Critical Location / End Condition"],
        [
            ["Bending Stress", "σ = M y / I", "Outer top/bottom fiber (max y)"],
            ["Torsion Shear", "τ = T r / J", "Outer surface (r = D/2)"],
            ["Mohr's Circle Radius", "τ_max = √[((σ_x-σ_y)/2)² + τ_xy²]", "Principal planes at tan(2θ_p) = 2τ_xy/(σ_x-σ_y)"],
            ["Euler Buckling", "P_cr = π² E I_min / L_eff²", "Fixed-Free L_eff = 2L; Fixed-Fixed L_eff = 0.5L"]
        ],
        ["M / I = σ / y = E / R", "T / J = τ / r = G θ / L", "P_cr = π² E I_min / L_eff²"],
        "Problem: A solid circular steel shaft (D = 40 mm) transmits 20 kW at 1500 rpm. Find (a) transmitted torque T, and (b) max shear stress τ_max. Also find P_cr ratio between Fixed-Fixed and Pinned-Pinned columns of same length L.\nStep 1 (Torque): P = 2π N T / 60 → T = (20,000 × 60) / (2π × 1500) = 127.32 N·m = 127,324 N·mm.\nStep 2 (Polar Moment J): J = π (40⁴) / 32 = 251,327 mm⁴.\nStep 3 (Max Shear Stress): τ_max = T · (D/2) / J = (127,324 × 20) / 251,327 = 10.13 MPa.\nStep 4 (Buckling Ratio): P_cr(Fixed-Fixed) / P_cr(Pinned) = (L / 0.5L)² = 4× stronger!",
        "Automotive drive axles, bridge I-beams, crane hooks, pressure vessels, and aircraft wing spars.",
        "In Euler buckling, ALWAYS use the MINIMUM moment of inertia I_min (a rectangular column buckles about its thinner axis!) and remember L_eff = 2L for a flagpole (Fixed-Free)."
    ),
    "mech-mfg-1": make_topic(
        "mech-mfg-1", ["mech"], 4, "mech-mfg",
        "Heat Transfer (Conduction, Convection, LMTD) & Radiation",
        "Fourier conduction q = -kA dT/dx; Newton convection q = hA ΔT. Counter-flow heat exchangers achieve highest LMTD. Stefan-Boltzmann radiation E = ε σ T⁴.",
        "Heat transfer engineers design thermal management systems whenever temperature gradients drive energy flow across electronics, engines, and power plants. Heat moves by three distinct modes: Conduction (Fourier's law through solids/stationary fluids), Convection (Newton's law of cooling via moving fluid boundary layers), and Thermal Radiation (electromagnetic photons emitted by any body above 0 K).\n\nFor industrial Heat Exchangers (radiators, condensers, oil coolers), the Log Mean Temperature Difference (LMTD) method sizes surface area A for parallel-flow versus counter-flow arrangements.",
        [
            "Conduction & Thermal Resistance: q = -k A (dT/dx). Plane wall R_th = L / (k A); Hollow cylinder R_th = ln(r₂/r₁) / (2π k L). Series walls add R_total = R₁ + R₂ + R_conv.",
            "Critical Radius of Insulation (Cylinder): r_c = k_ins / h_outside. Adding insulation BELOW r_c actually INCREASES heat loss from thin wires/pipes!",
            "Convection & Dimensionless Numbers: q = h A (T_s - T_∞). Nusselt Nu = hL/k (convection/conduction ratio); Prandtl Pr = ν/α; Grashof Gr drives natural convection.",
            "Heat Exchanger LMTD: Q = U · A · ΔT_lm, where ΔT_lm = (ΔT₁ - ΔT₂) / ln(ΔT₁ / ΔT₂). Counter-flow always gives higher ΔT_lm than parallel-flow for the same terminal temperatures!",
            "Thermal Radiation: Stefan-Boltzmann q = ε σ A (T₁⁴ - T₂⁴) with σ = 5.67 × 10⁻⁸ W/m²K⁴. Kirchhoff's Law: emissivity ε = absorptivity α at thermal equilibrium."
        ],
        ["Mode / Device", "Governing Equation", "Key Engineering Fact"],
        [
            ["1D Wall Conduction", "q = ΔT / (L / kA)", "Electrical Ohm's Law analogy (I = ΔV/R)"],
            ["Critical Insulation", "r_c = k / h  (cylinder)", "Wire insulation increases heat dissipation if r < r_c"],
            ["Counter-Flow HX", "Q = U A ΔT_lm", "Cold outlet can exceed hot outlet!"],
            ["Radiation", "q = ε σ A T⁴", "T MUST be in Kelvin; scales as T⁴"]
        ],
        ["R_th (wall) = L / (k A)", "ΔT_lm = (ΔT₁ - ΔT₂) / ln(ΔT₁ / ΔT₂)", "E_b = σ T⁴  (σ = 5.67×10⁻⁸)"],
        "Problem: Hot oil enters a counter-flow heat exchanger at 160°C and exits at 80°C, heating water from 20°C to 60°C. Overall heat transfer coefficient U = 500 W/m²K and heat duty Q = 100 kW. Find required area A.\nStep 1 (Terminal Differences for Counter-Flow): ΔT₁ = T_h,in - T_c,out = 160 - 60 = 100°C; ΔT₂ = T_h,out - T_c,in = 80 - 20 = 60°C.\nStep 2 (LMTD): ΔT_lm = (100 - 60) / ln(100 / 60) = 40 / 0.5108 = 78.30°C.\nStep 3 (Area): A = Q / (U · ΔT_lm) = 100,000 / (500 × 78.30) = 2.554 m².",
        "CPU/GPU vapor-chamber heatsinks, automotive radiators, power-plant steam condensers, and spacecraft thermal shields.",
        "For counter-flow LMTD, ΔT₁ is (T_h,in - T_c,out) and ΔT₂ is (T_h,out - T_c,in)—never pair inlets with inlets like in parallel flow!"
    ),
    "civ-str-1": make_topic(
        "civ-str-1", ["civil"], 2, "civ-struct",
        "Static & Kinematic Indeterminacy, Trusses & Influence Line Diagrams",
        "2D truss static indeterminacy D_s = m + r - 2j; 2D frame D_s = 3m + r - 3j - r_c. Müller-Breslau principle gives qualitative Influence Lines for moving bridge loads.",
        "Before choosing a structural solver, civil engineers classify a structure as Statically Determinate (solvable using equilibrium equations ΣF_x=0, ΣF_y=0, ΣM=0 alone) or Indeterminate (requiring compatibility equations like Slope-Deflection or Moment Distribution).\n\nFor bridges and crane girders subjected to moving vehicle wheel loads, Influence Line Diagrams (ILDs) plot how support reactions, shear, or bending moment at one fixed section vary as a unit load rolls across the entire span.",
        [
            "Static Indeterminacy (D_s = D_se + D_si): External D_se = r - 3 (in 2D). For 2D pin-jointed trusses: D_s = m + r - 2j (m = members, r = reactions, j = joints). For 2D rigid frames: D_s = 3m + r - 3j - r_c (where internal hinge releases r_c = m_j - 1 equations).",
            "Kinematic Indeterminacy (D_k, Degrees of Freedom): Unrestrained joint displacements/rotations. In 2D rigid frame (neglecting axial deformation): D_k = 3j - r_e - m.",
            "Method of Joints vs Method of Sections (Trusses): Joints solves ≤2 unknowns per pin; Sections cuts up to 3 members to isolate a target chord/diagonal directly using ΣM = 0.",
            "Müller-Breslau Principle (ILDs): To draw the ILD for any force/reaction/moment, remove the corresponding restraint and apply a unit displacement/rotation in its positive direction—the deflected shape IS the ILD!",
            "Rolling Load Max Moment: For a single point load W on simply supported span L, max bending moment at distance 'a' from left support occurs when W sits directly at 'a': M_max = W·a·b / L."
        ],
        ["Structure Type", "Static Indeterminacy (2D)", "Determinate Condition"],
        [
            ["2D Pin-Jointed Truss", "D_s = m + r - 2j", "D_s = 0 (D_s < 0 is unstable mechanism!)"],
            ["2D Rigid Frame", "D_s = 3m + r - 3j - Σ(m_j - 1)", "Closed box loop adds +3 to D_s"],
            ["3D Space Truss", "D_s = m + r - 3j", "3 equilibrium eqns per pin joint"],
            ["ILD for Reaction R_A (SS Span L)", "Linear 1 at A to 0 at B", "Max R_A = W when load sits at A"]
        ],
        ["D_s (2D truss) = m + r - 2j", "D_s (2D frame) = 3m + r - 3j - r_c", "ILD M_C peak = a · b / L"],
        "Problem: Check static indeterminacy of a 2D portal frame fixed at both bases (r = 3 + 3 = 6), having 3 members (2 columns + 1 beam), 4 joints, and 1 internal hinge at mid-beam (splits beam into 2 members at joint, or 4 total members, 5 joints). Use the 2-column + 1-beam model with no internal hinge first, then add an internal hinge.\nStep 1 (Rigid Portal Frame, m=3, j=4, r=6): D_s = 3(3) + 6 - 3(4) = 9 + 6 - 12 = 3 (3° indeterminate).\nStep 2 (Add 1 Internal Crown Hinge): Releases 1 bending moment equation (r_c = 1) → D_s = 3 - 1 = 2° indeterminate.\nStep 3 (Truss Check): A 2D truss with j = 6 joints, m = 9 members, r = 3 reactions → D_s = 9 + 3 - 12 = 0 (statically determinate).",
        "Steel railway truss bridges, multi-story building frames, and highway girder moving-load envelopes.",
        "Always check whether a truss has D_s < 0—a structure with fewer members than 2j - 3 is geometrically unstable and collapses even before loading!"
    ),
    "civ-geo-1": make_topic(
        "civ-geo-1", ["civil"], 3, "civ-geo",
        "Soil Phase Relations, Effective Stress & Open-Channel Hydraulics (Manning)",
        "Basic soil identity: S·e = w·G_s. Effective stress σ' = σ - u governs soil strength. Open-channel Manning velocity V = (1/n) R^(2/3) S^(1/2); critical flow Fr = 1.",
        "Soil is a three-phase porous skeleton of mineral solids, pore water, and pore air. Geotechnical engineers relate phase volumes and weights using void ratio (e), porosity (n), degree of saturation (S), and specific gravity (G_s) to classify soils and predict compaction. Karl Terzaghi's Effective Stress Principle proves that only grain-to-grain contact stress σ' = σ - u carries shear.\n\nIn Hydraulics, unlike pressurized pipes, Open Channels (rivers, irrigation canals, storm sewers) flow under gravity with a free water surface exposed to atmospheric pressure, governed by Manning's formula and Froude Number.",
        [
            "Fundamental Soil Phase Identity: S · e = w · G_s (where S = saturation, e = V_v/V_s, w = water content, G_s ≈ 2.65–2.70). Porosity n = e / (1 + e); Dry unit weight γ_d = G_s γ_w / (1 + e).",
            "Terzaghi Effective Stress: Total vertical stress σ = γ · z; Pore water pressure u = γ_w · h_w; Effective stress σ' = σ - u. When upward seepage gradient i reaches critical i_c = (G_s - 1)/(1 + e), σ' drops to zero (Quick Sand condition!).",
            "Darcy's Seepage Law: Discharge velocity v = k · i, where k is permeability (cm/s) and hydraulic gradient i = Δh / L.",
            "Manning's Open-Channel Formula: Velocity V = (1 / n) · R^(2/3) · S^(1/2), where Hydraulic Radius R = Area A / Wetted Perimeter P, n = Manning roughness, S = bed slope.",
            "Specific Energy & Froude Number: E = y + V²/(2g). Froude Number Fr = V / √(g y_h). Fr < 1 (Subcritical/tranquil), Fr = 1 (Critical, minimum specific energy!), Fr > 1 (Supercritical/rapid → Hydraulic Jump transitions Fr > 1 to Fr < 1)."
        ],
        ["Relation / Formula", "Equation", "Physical Meaning"],
        [
            ["Soil Phase Identity", "S · e = w · G_s", "Links saturation, void ratio & moisture"],
            ["Effective Stress", "σ' = σ - u", "Governs shear strength & settlement"],
            ["Critical Hydraulic Gradient", "i_c = (G_s - 1) / (1 + e)", "Boiling / quicksand failure threshold"],
            ["Manning's Formula", "Q = (1/n) A R^(2/3) S^(1/2)", "Economical rectangular channel: B = 2y"]
        ],
        ["S · e = w · G_s", "σ' = σ - u", "V = (1 / n) R^{2/3} S^{1/2}"],
        "Problem: A saturated soil sample has water content w = 25% and G_s = 2.68. Find (a) void ratio e and (b) porosity n. Also find hydraulic radius R of a rectangular canal 4 m wide carrying 2 m depth of water.\nStep 1 (Void Ratio): Saturated → S = 1.0. Using S·e = w·G_s → 1.0 × e = 0.25 × 2.68 = 0.67.\nStep 2 (Porosity): n = e / (1 + e) = 0.67 / 1.67 = 0.401 (40.1%).\nStep 3 (Canal Hydraulic Radius): Area A = 4 × 2 = 8 m². Wetted Perimeter P = 4 + 2(2) = 8 m (note B = 2y is the most efficient section!). R = A / P = 8 / 8 = 1.0 m.",
        "Earth dam seepage cutoffs, foundation dewatering, irrigation canal sizing, and spillway energy-dissipating hydraulic jumps.",
        "Remember that rising groundwater table reduces effective stress σ' even though total overburden stress σ remains nearly unchanged!"
    ),
    "civ-rcc-1": make_topic(
        "civ-rcc-1", ["civil"], 4, "civ-rcc",
        "Limit State RCC Beam Flexure Design & Marshall Pavement Mix",
        "Under-reinforced RCC beams ensure ductile steel yielding (x_u < x_u,max) before concrete crushes. Partial factors: 1.5 concrete, 1.15 steel. Marshall test optimizes asphalt stability vs voids.",
        "Reinforced Cement Concrete (RCC) pairs concrete—strong in compression (~20–40 MPa) yet brittle in tension—with ductile steel rebar carrying tensile forces. Under IS 456 Limit State Design, engineers apply partial safety factors (1.5 for concrete, 1.15 for steel, 1.5 for loads) and design Under-Reinforced sections so steel yields with visible cracking warnings before sudden concrete crushing.\n\nIn Highway Engineering, flexible bituminous pavements are designed via the Marshall Mix method to balance high load stability with 3–5% air voids that prevent bleeding or rutting under heavy traffic.",
        [
            "Limit State Flexure Assumptions: Plane sections remain plane; max concrete compressive strain ε_cu = 0.0035; concrete tension neglected; steel design stress = f_y / 1.15 = 0.87 f_y.",
            "Neutral Axis Depth (x_u): Equating Compression C = 0.36 f_ck b x_u to Tension T = 0.87 f_y A_st gives x_u = (0.87 f_y A_st) / (0.36 f_ck b).",
            "Balanced Section Limit (x_u,max / d): 0.53 for Fe 250, 0.48 for Fe 415, 0.46 for Fe 500. Always keep x_u ≤ x_u,max (Under-Reinforced) for ductile failure!",
            "Moment of Resistance: M_u = 0.87 f_y A_st d [1 - (A_st f_y)/(b d f_ck)]. Limiting moment M_u,lim = 0.138 f_ck b d² (Fe 415).",
            "Highway Pavement & Marshall Mix: Flexible pavements distribute wheel loads layer-by-layer (CBR method); Rigid concrete slabs carry load by flexural plate action (Westergaard). Optimum Binder Content (OBC) averages binder % at max stability, max bulk density, and 4% air voids."
        ],
        ["Parameter / Grade", "Limit / Formula", "Design Significance"],
        [
            ["Concrete / Steel Safety Factor", "1.50 (concrete) / 1.15 (steel)", "Accounts for site-mix vs factory steel QC"],
            ["Fe 415 Neutral Axis Limit", "x_u,max / d = 0.48", "M_u,lim = 0.138 f_ck b d²"],
            ["Fe 500 Neutral Axis Limit", "x_u,max / d = 0.46", "M_u,lim = 0.133 f_ck b d²"],
            ["Marshall Air Voids (V_v)", "3% to 5% target", "Prevents rutting and fatigue cracking"]
        ],
        ["x_u = (0.87 f_y A_st) / (0.36 f_ck b)", "M_u,lim (Fe 415) = 0.138 f_ck b d²", "OBC = (B_maxStab + B_maxDens + B_4%Voids) / 3"],
        "Problem: Find the limiting moment of resistance M_u,lim of a singly reinforced M25 concrete beam (f_ck = 25 MPa) with Fe 415 steel (f_y = 415 MPa), width b = 250 mm, and effective depth d = 450 mm.\nStep 1 (Limit Ratio): For Fe 415, x_u,max / d = 0.48 → M_u,lim = 0.138 f_ck b d².\nStep 2 (Substitute in N & mm): M_u,lim = 0.138 × 25 × 250 × (450)² = 0.138 × 25 × 250 × 202,500 = 174,656,250 N·mm.\nStep 3 (Convert to kN·m): M_u,lim = 174.66 kN·m. If factored moment M_u > 174.66 kN·m, design a Doubly Reinforced beam or increase depth d!",
        "Multi-story RCC building slabs and beams, metro bridge girders, and national expressway bituminous surfacing.",
        "NEVER design an Over-Reinforced beam (x_u > x_u,max)—if M_u exceeds M_u,lim, you must either deepen the beam or add compression steel!"
    ),
}

RECTIFY_MCQS = [
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-math", "q": "If y'' + 4y' + 4y = 0, the general homogeneous solution is:", "options": ["c₁e⁻²ᵗ + c₂e²ᵗ", "(c₁ + c₂t)e⁻²ᵗ", "e⁻²ᵗ(c₁cos 2t + c₂sin 2t)", "c₁cos 2t + c₂sin 2t"], "ans": 1, "exp": "Characteristic roots are r₁ = r₂ = -2 (repeated real root), giving (c₁ + c₂t)e⁻²ᵗ."},
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-phys", "q": "A single-mode optical fiber requires normalized frequency V-number to satisfy:", "options": ["V > 2.405", "V < 2.405", "V = 10", "V > 5.0"], "ans": 1, "exp": "Cutoff for the LP₁₁ mode is V = 2.405; below this, only the fundamental mode propagates."},
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-beee", "q": "In an AC series RLC circuit at resonance (X_L = X_C), the total impedance Z equals:", "options": ["jX_L", "0 Ω", "R (purely resistive)", "∞"], "ans": 2, "exp": "Inductive and capacitive reactances cancel (X_L - X_C = 0), leaving Z = R."},
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-cprog", "q": "Inserting a new node at the head of a singly linked list takes time:", "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"], "ans": 0, "exp": "Updating newNode->next = head and head = newNode takes constant O(1) time."},
    {"branches": ["ece"], "subject": "networks", "q": "In a 2-port network, the condition for reciprocity in terms of Z-parameters is:", "options": ["Z₁₁ = Z₂₂", "Z₁₂ = Z₂₁", "Z₁₁Z₂₂ - Z₁₂Z₂₁ = 1", "Z₁₂ = -Z₂₁"], "ans": 1, "exp": "A linear passive 2-port is reciprocal iff Z₁₂ = Z₂₁ (and AD - BC = 1 for ABCD)."},
    {"branches": ["ece"], "subject": "devices", "q": "In a silicon PN junction, the built-in potential V_bi at 300 K is typically around:", "options": ["0.1 V", "0.7 V", "2.5 V", "5.0 V"], "ans": 1, "exp": "Silicon bandgap 1.12 eV yields V_bi ≈ 0.65–0.75 V at typical doping."},
    {"branches": ["ece"], "subject": "signals", "q": "A causal LTI system is BIBO stable if and only if all poles of H(s) lie:", "options": ["On the jω-axis", "Strictly in the Left-Half Plane (Re(s) < 0)", "In the Right-Half Plane", "At the origin"], "ans": 1, "exp": "For a causal system, ROC is Re(s) > σ_max, which includes the jω-axis iff all poles have Re(p) < 0."},
    {"branches": ["ece"], "subject": "prob", "q": "By the Central Limit Theorem, the normalized sum of many i.i.d. random variables converges to:", "options": ["Uniform", "Exponential", "Gaussian (Normal)", "Poisson"], "ans": 2, "exp": "CLT guarantees convergence in distribution to N(0, 1)."},
    {"branches": ["ece"], "subject": "micro", "q": "In 8086, if CS = 2000H and IP = 0500H, what is the 20-bit physical address?", "options": ["20500H", "25000H", "02500H", "20050H"], "ans": 0, "exp": "Physical Address = (2000H × 10H) + 0500H = 20000H + 0500H = 20500H."},
    {"branches": ["ece"], "subject": "dsp", "q": "The Bilinear Transform maps the analog jΩ-axis onto which region in the z-plane?", "options": ["Real axis", "Unit circle |z| = 1", "Origin z = 0", "Outside |z| > 1"], "ans": 1, "exp": "s = (2/T)(1-z⁻¹)/(1+z⁻¹) maps jΩ onto |z| = 1 without aliasing."},
    {"branches": ["ece"], "subject": "optical", "q": "Which wavelength window offers the lowest attenuation (~0.2 dB/km) in silica optical fiber?", "options": ["850 nm", "1310 nm", "1550 nm (C-band)", "650 nm"], "ans": 2, "exp": "1550 nm has minimum Rayleigh scattering and silica absorption (~0.2 dB/km)."},
    {"branches": ["ece"], "subject": "embedded", "q": "Which scheduling policy assigns highest priority to the periodic task with the shortest period?", "options": ["Round Robin", "Rate Monotonic Scheduling (RMS)", "FCFS", "EDF"], "ans": 1, "exp": "RMS assigns static priorities inversely proportional to task period T_i."},
    {"branches": ["ece"], "subject": "wireless", "q": "In OFDM, why is a Cyclic Prefix (CP) prepended to every symbol?", "options": ["Increase transmit power", "Eliminate Inter-Symbol Interference (ISI)", "Encrypt data", "Reduce Doppler shift"], "ans": 1, "exp": "When T_CP > channel delay spread σ_τ, ISI is completely eliminated and linear convolution becomes circular."},
    {"branches": ["eee"], "subject": "eee-pe", "q": "In a Buck converter with V_in = 24 V and Duty Cycle D = 0.25 (CCM), output voltage V_o is:", "options": ["6 V", "12 V", "18 V", "32 V"], "ans": 0, "exp": "Buck V_o = D · V_in = 0.25 × 24 = 6 V."},
    {"branches": ["mech"], "subject": "mech-mfg", "q": "According to Merchant's theory for orthogonal cutting, the shear angle relation is:", "options": ["φ + β - α = 90°", "2φ + β - α = 90°", "φ + 2β + α = 180°", "2φ - β + α = 45°"], "ans": 1, "exp": "Merchant's minimum energy criterion gives 2φ + β - α = 90°."},
    {"branches": ["civil"], "subject": "civ-struct", "q": "A 2D pin-jointed truss with j = 5 joints, m = 7 members, and r = 3 reactions has D_s equal to:", "options": ["0 (Determinate)", "1 (Indeterminate)", "-1 (Unstable)", "2"], "ans": 0, "exp": "D_s = m + r - 2j = 7 + 3 - 10 = 0 (Statically Determinate)."}
]
