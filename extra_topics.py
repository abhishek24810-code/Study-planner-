def make_topic(id, branches, year, subject, title, gist, intro, derivation, table_headers, table_rows, formulas, example, apps, pitfalls):
    return {
        "id": id, "branches": branches, "year": year, "subject": subject, "title": title,
        "gist": gist, "intro": intro, "derivation": derivation,
        "tableHeaders": table_headers, "tableRows": table_rows,
        "formulas": formulas, "example": example, "apps": apps, "pitfalls": pitfalls
    }

EXTRA_TOPICS = [
    # ==================== YEAR 1 SHARED ====================
    make_topic(
        "y1-phys-2", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-phys",
        "Lasers (He-Ne, Ruby), Population Inversion & Optical Fibers",
        "LASER requires Population Inversion (N2 > N1) via optical/electrical pumping and an optical resonator. Optical fibers guide light via Total Internal Reflection (n1 > n2).",
        "LASER (Light Amplification by Stimulated Emission of Radiation) produces monochromatic, coherent, highly directional, and intense light. Unlike ordinary thermal sources dominated by spontaneous emission, a laser relies on Einstein's stimulated emission where an incoming photon triggers an excited atom to emit an identical in-phase photon.\n\nOptical fibers complement lasers by providing low-loss, high-bandwidth waveguides made of ultra-pure silica glass. Light is confined within the higher-index core (n₁) surrounded by a lower-index cladding (n₂) through Total Internal Reflection (TIR), forming the physical backbone of modern global internet and 5G backhaul networks.",
        [
            "Einstein's Three Processes: Absorption (E₁ → E₂), Spontaneous Emission (random phase/direction), and Stimulated Emission (coherent photon clone of identical frequency, phase, and polarization).",
            "Population Inversion (N₂ > N₁): Under thermal equilibrium, Boltzmann distribution gives N₂/N₁ = exp(-(E₂ - E₁)/kT) ≪ 1. Pumping (optical flashlamp in Ruby, electrical discharge in He-Ne) creates N₂ > N₁ in a metastable state (lifetime ~10⁻³ s vs 10⁻⁸ s).",
            "3-Level vs 4-Level Laser: Ruby (3-level) requires >50% ground-state depletion (high threshold), whereas He-Ne/Nd:YAG (4-level) terminates on an empty intermediate level E₁ > E₀, achieving inversion easily.",
            "Optical Fiber TIR Condition: Snell's law n₁ sin(θ_i) = n₂ sin(θ_r). Critical angle θ_c = arcsin(n₂ / n₁). Rays hitting the core-cladding boundary at θ_i > θ_c reflect with ~100% efficiency.",
            "Acceptance Angle & Numerical Aperture (NA): Launching from air (n₀ = 1) into core n₁ gives sin(θ_a) = NA = √(n₁² - n₂²) ≈ n₁ √(2Δ), where Δ = (n₁ - n₂)/n₁ is the relative refractive index difference."
        ],
        ["Parameter / System", "Key Mechanism / Formula", "Typical Value / Role"],
        [
            ["Ruby Laser (3-Level)", "Cr³⁺ in Al₂O₃, optical flashlamp", "λ = 694.3 nm (pulsed red)"],
            ["He-Ne Laser (4-Level)", "He (85%) + Ne (15%), electrical discharge", "λ = 632.8 nm (continuous red)"],
            ["Numerical Aperture (NA)", "√(n₁² - n₂²) = sin(θ_max)", "0.14 (SMF) to 0.30 (MMF)"],
            ["V-Number (Normalized Freq)", "V = (2π a / λ) · NA", "V < 2.405 → Single-Mode Fiber"]
        ],
        ["N₂ / N₁ = exp(-ΔE / k_B T)", "NA = sin(θ_a) = √(n₁² - n₂²)", "V = (2π a / λ) · NA  (Single-mode if V < 2.405)"],
        "Problem: A step-index optical fiber has core index n₁ = 1.48, cladding index n₂ = 1.46, and core radius a = 25 μm operating at λ = 1300 nm. Find (a) Numerical Aperture, (b) Acceptance angle in air, and (c) V-number.\nGiven: n₁ = 1.48, n₂ = 1.46, a = 25 × 10⁻⁶ m, λ = 1.3 × 10⁻⁶ m.\nStep 1 (NA): NA = √(1.48² - 1.46²) = √(2.1904 - 2.1316) = √0.0588 = 0.2425.\nStep 2 (Acceptance Angle): θ_a = arcsin(0.2425) = 14.03° (Total acceptance cone = 2θ_a = 28.06°).\nStep 3 (V-Number): V = (2π × 25 × 10⁻⁶ / 1.3 × 10⁻⁶) × 0.2425 = 120.83 × 0.2425 = 29.3. Since V > 2.405, it is a Multi-Mode fiber supporting M ≈ V²/2 ≈ 429 modes.",
        "Transoceanic fiber-optic internet (FTTH), laser eye surgery (LASIK), LiDAR autonomous driving sensors, and industrial precision laser cutting.",
        "Always check whether the question asks for half-acceptance angle θ_a or full acceptance cone 2θ_a. Remember V < 2.405 is the exact cutoff for Single-Mode Fiber."
    ),
    make_topic(
        "y1-beee-2", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-beee",
        "Single-Phase AC Circuits, Phasors, Impedance & Power Factor",
        "AC impedance Z = R + j(X_L - X_C). Apparent power S = V·I, Real power P = V·I·cos(φ), Reactive power Q = V·I·sin(φ). Resonance occurs when X_L = X_C.",
        "Sinusoidal alternating current (AC) is the universal standard for power generation and distribution because transformers can step AC voltages up or down efficiently. Analyzing AC networks with differential equations in the time domain is tedious, so Charles Steinmetz introduced phasor representation: transforming sinusoids A·cos(ωt + φ) into complex numbers A∠φ.\n\nIn a series RLC circuit, resistors dissipate real power (W), inductors store magnetic energy causing current to lag voltage by 90°, and capacitors store electric energy causing current to lead voltage by 90°. The ratio of real power to apparent power is the Power Factor (cos φ), a critical metric for industrial electricity billing and grid efficiency.",
        [
            "Phasor Transform: v(t) = V_m sin(ωt + φ) maps to RMS phasor V = (V_m / √2)∠φ. Derivative d/dt maps to jω, and integral ∫dt maps to 1/(jω).",
            "Element Impedances: Resistor Z_R = R∠0°; Inductor Z_L = jωL = ωL∠+90°; Capacitor Z_C = 1/(jωC) = -j/(ωC) = (1/ωC)∠-90°.",
            "Series RLC Total Impedance: Z = R + j(X_L - X_C), with magnitude |Z| = √(R² + (X_L - X_C)²) and phase angle φ = arctan((X_L - X_C)/R).",
            "Power Triangle: Apparent Power S = V_rms · I_rms (VA); Active/Real Power P = V_rms · I_rms · cos(φ) (Watts); Reactive Power Q = V_rms · I_rms · sin(φ) (VAR), satisfying S² = P² + Q².",
            "Series Resonance: Occurs at f_0 = 1 / (2π√(LC)) where X_L = X_C, Z = R (minimum impedance), current is maximum, and power factor cos(φ) = 1 (unity)."
        ],
        ["Quantity", "Formula", "Unit & Physical Meaning"],
        [
            ["Inductive Reactance X_L", "2π f L", "Ohms (Ω); opposes high frequencies"],
            ["Capacitive Reactance X_C", "1 / (2π f C)", "Ohms (Ω); blocks DC (f = 0)"],
            ["Active Power P", "V_rms · I_rms · cos(φ)", "Watts (W); useful mechanical/heat work"],
            ["Power Factor (PF)", "cos(φ) = P / S = R / |Z|", "0 to 1; improved via shunt capacitors"]
        ],
        ["Z = R + j(ωL - 1/(ωC))", "P = V_rms I_rms cos(φ)", "f_0 = 1 / (2π √(L C))"],
        "Problem: A series circuit with R = 30 Ω, L = 127.3 mH, and C = 159.2 μF is connected to a 230 V, 50 Hz AC supply. Find (a) Z, (b) Current I, (c) Power Factor, and (d) Real Power P.\nGiven: V = 230 V, f = 50 Hz, R = 30 Ω, L = 0.1273 H, C = 159.2 × 10⁻⁶ F.\nStep 1 (Reactances): X_L = 2π(50)(0.1273) = 40.0 Ω. X_C = 1 / (2π(50)(159.2 × 10⁻⁶)) = 20.0 Ω.\nStep 2 (Impedance): Z = 30 + j(40 - 20) = 30 + j20 Ω → |Z| = √(30² + 20²) = √1300 = 36.06 Ω, φ = arctan(20/30) = +33.69° (inductive/lagging).\nStep 3 (Current & PF): I = 230 / 36.06 = 6.38 A. PF = cos(33.69°) = 30 / 36.06 = 0.832 lagging.\nStep 4 (Real Power): P = 230 × 6.38 × 0.832 = 1220.9 W (1.22 kW).",
        "Residential and industrial AC power distribution, power factor correction capacitor banks in factories, and radio frequency tuning circuits.",
        "Always use RMS values (V_rms = V_m / √2) when computing AC power P = V·I·cos(φ), and always state whether PF is lagging (inductive, X_L > X_C) or leading (capacitive, X_C > X_L)."
    ),
    make_topic(
        "y1-cprog-2", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-cprog",
        "Dynamic Memory Allocation, Linked Lists & Recursion in C",
        "malloc/calloc allocate heap memory at runtime; free() prevents memory leaks. Linked lists store non-contiguous nodes linked via pointers with O(1) head insertion.",
        "Static arrays in C have a fixed size determined at compile time, which wastes memory if over-allocated or causes buffer overflows if too small. Dynamic Memory Allocation (DMA) solves this by requesting exact memory blocks from the Heap segment at runtime using stdlib.h functions: malloc(), calloc(), realloc(), and free().\n\nCombining dynamic memory with self-referential structures enables Linked Lists—dynamic linear data structures where each node stores data and a pointer to the next node. Alongside recursion (functions calling themselves with a base case and stack frames), pointers and dynamic memory form the foundation of systems programming, OS kernels, and embedded firmware.",
        [
            "Heap vs Stack: Local variables and recursive call frames live on the Stack (LIFO, auto-freed). Dynamically allocated blocks live on the Heap until explicitly released with free(ptr).",
            "malloc(size) vs calloc(n, size): malloc allocates uninitialized garbage bytes; calloc allocates n blocks and zero-initializes every byte. realloc(ptr, new_size) resizes an existing block.",
            "Self-Referential Struct: `struct Node { int data; struct Node *next; };` allows chaining nodes anywhere in heap memory.",
            "Singly Linked List Insertion at Head: Allocate `newNode`, set `newNode->next = head`, update `head = newNode` in O(1) time (unlike arrays requiring O(n) shifting).",
            "Recursion Mechanics: Every recursive function requires (1) a Base Case to terminate and (2) a Recursive Step moving toward the base case; each call pushes a new activation record onto the call stack."
        ],
        ["Operation / Function", "Time / Behavior", "Key Memory Note"],
        [
            ["malloc(n * sizeof(int))", "O(1) allocator call", "Contains garbage values; check != NULL"],
            ["calloc(n, sizeof(int))", "Zero-initialized", "Slightly slower due to zeroing"],
            ["Linked List Head Insert", "O(1) time", "No contiguous memory needed"],
            ["Array Random Access", "O(1) via index", "Linked List access is O(n)"]
        ],
        ["struct Node *p = (struct Node*)malloc(sizeof(struct Node));", "T(n) = T(n - 1) + O(1) → O(n) stack space", "Always set ptr = NULL after free(ptr)"],
        "Problem: Trace dynamic insertion of 10 then 20 at the head of an initially empty singly linked list, and compute total heap bytes used on a 64-bit system (int = 4 B, pointer = 8 B, with 4 B struct padding).\nStep 1 (Struct Size): sizeof(struct Node) = 4 (int) + 4 (alignment padding) + 8 (next pointer) = 16 bytes.\nStep 2 (Insert 10): `n1 = malloc(16)` (say addr 0x1000). `n1->data = 10; n1->next = NULL; head = n1;`.\nStep 3 (Insert 20): `n2 = malloc(16)` (say addr 0x2040). `n2->data = 20; n2->next = head (0x1000); head = n2;`.\nStep 4 (List State & Memory): Traversal from `head` prints `20 -> 10 -> NULL`. Total heap allocated = 2 × 16 = 32 bytes.",
        "Operating system process queues, embedded RTOS task control blocks, browser history stacks, and memory-constrained firmware buffers.",
        "Never dereference a NULL or freed (dangling) pointer, and always free() every malloc/calloc block before losing its pointer to avoid memory leaks."
    ),

    # ==================== YEAR 2 ECE ====================
    make_topic(
        "ece-dig-2", ["ece"], 2, "digital",
        "Sequential Circuits: Flip-Flops, Counters & Finite State Machines (FSM)",
        "Flip-flops are edge-triggered 1-bit memory elements (SR, JK, D, T). Synchronous counters clock all FFs together; Mealy outputs depend on state+input, Moore on state only.",
        "While combinational circuits depend solely on present inputs, sequential circuits possess memory—their outputs depend on both present inputs and past history stored in state elements. The fundamental 1-bit edge-triggered storage element is the Flip-Flop (FF), which updates its output Q only on a rising or falling clock edge, eliminating level-sensitive latch transparency glitches.\n\nBy interconnecting flip-flops with combinational next-state logic, engineers build registers, frequency dividers, synchronous/asynchronous counters, and Finite State Machines (FSMs) that control every digital processor, UART interface, and FPGA controller.",
        [
            "Flip-Flop Characteristic Equations: D-FF: Q(t+1) = D; T-FF: Q(t+1) = T ⊕ Q; JK-FF: Q(t+1) = J·Q' + K'·Q (resolves SR=11 invalid state by toggling when J=K=1).",
            "Setup & Hold Time Constraints: Input D must remain stable for t_setup before the clock edge and t_hold after the clock edge; violations cause metastability.",
            "Maximum Clock Frequency: T_clk ≥ t_cq (FF propagation delay) + t_comb (combinational logic delay) + t_setup.",
            "Asynchronous (Ripple) vs Synchronous Counters: Ripple counters cascade Q into the next clock (cumulative delay n·t_pd); synchronous counters share one common clock (high speed, zero ripple skew).",
            "Mealy vs Moore FSM: Moore output depends only on current state (glitch-free, 1 extra state often needed); Mealy output depends on current state + external input (faster response, fewer states)."
        ],
        ["Flip-Flop / FSM", "Next-State / Property", "Primary Application"],
        [
            ["D Flip-Flop", "Q(t+1) = D", "Shift registers, pipeline registers, FSM state"],
            ["JK Flip-Flop", "J=K=1 toggles Q", "Universal FF, frequency division"],
            ["T Flip-Flop", "Q(t+1) = T ⊕ Q", "Binary counters (T=1 divides f_clk by 2)"],
            ["Moore vs Mealy FSM", "State-only vs State+Input output", "Traffic controllers (Moore) vs Sequence detectors (Mealy)"]
        ],
        ["Q_next(JK) = J·Q' + K'·Q", "f_max = 1 / (t_cq + t_comb + t_setup)", "Mod-N Counter requires n = ⌈log_2(N)⌉ Flip-Flops"],
        "Problem: Design a Synchronous Mod-6 counter (counts 0→1→2→3→4→5→0) and find f_max if each FF has t_cq = 5 ns, t_setup = 2 ns, and next-state gate delay t_comb = 8 ns.\nStep 1 (Number of FFs): 2² = 4 < 6 ≤ 2³ = 8 → Need n = 3 Flip-Flops (Q₂ Q₁ Q₀). States 6 (110) and 7 (111) are don't-cares.\nStep 2 (Using T-FFs): T₀ = 1 (toggles every clock); T₁ = Q₀ · Q₂' (toggles on 0→1, 1→2, 3→4, 4→5, resets at 5→0); T₂ = Q₁Q₀ + Q₂Q₀ (toggles at 3→4 and 5→0).\nStep 3 (Max Clock Frequency): T_min = 5 + 8 + 2 = 15 ns → f_max = 1 / (15 × 10⁻⁹) = 66.67 MHz.",
        "CPU instruction pipelines, digital frequency synthesizers, UART/SPI protocol controllers, and sequence detectors in ASICs/FPGAs.",
        "Never confuse flip-flop Excitation Tables (given Q→Q_next, find inputs J/K/D/T) with Characteristic Tables (given inputs, find Q_next). In Mod-N ripple counters, always reset using an active-low NAND gate on the first invalid state N."
    ),
    make_topic(
        "ece-sig-2", ["ece"], 2, "signals",
        "Continuous-Time Fourier Transform (CTFT) & Laplace Transform Properties",
        "Laplace X(s) handles unstable systems and initial conditions via ROC; Fourier X(jω) = X(s)|_{s=jω} exists if ROC includes the jω-axis.",
        "While time-domain analysis uses convolution integrals y(t) = x(t) * h(t) to find LTI system responses, transforming signals into the frequency (jω) or complex-s (σ + jω) domain converts calculus into simple algebra: Y(s) = X(s)·H(s).\n\nThe Continuous-Time Fourier Transform (CTFT) decomposes non-periodic finite-energy signals into continuous sinusoids, revealing signal bandwidth and filter frequency response. The Laplace Transform generalizes this by multiplying x(t) by e^(-σt), enabling analysis of exponentially growing signals, unstable systems, and causal circuits with non-zero initial conditions.",
        [
            "CTFT Pair: X(jω) = ∫_{-∞}^{∞} x(t) e^{-jωt} dt, and inverse x(t) = (1/2π) ∫_{-∞}^{∞} X(jω) e^{jωt} dω.",
            "Dirichlet Conditions & Parseval's Theorem: Total signal energy E = ∫|x(t)|² dt = (1/2π) ∫|X(jω)|² dω (energy conservation across time and frequency).",
            "Time-Frequency Duality & Scaling: Compressing a pulse in time (x(at), a > 1) stretches its spectrum in frequency ((1/|a|)X(jω/a))—narrow pulses require wide bandwidth!",
            "Bilateral Laplace Transform: X(s) = ∫_{-∞}^{∞} x(t) e^{-st} dt, valid strictly within its Region of Convergence (ROC) where ∫|x(t)e^{-σt}|dt < ∞.",
            "ROC Rules for LTI Systems: Causal systems have right-sided ROC (Re(s) > σ_max); BIBO stability holds if and only if the ROC includes the jω-axis (Re(s) = 0). Thus, a causal LTI system is stable iff all poles lie strictly in the Left-Half Plane (Re(p_k) < 0)."
        ],
        ["Transform / Property", "Time Domain", "Frequency / s-Domain"],
        [
            ["Differentiation", "dx(t) / dt", "jω X(jω)  or  s X(s) - x(0⁻)"],
            ["Convolution", "x(t) * h(t)", "X(jω) · H(jω)  or  X(s) · H(s)"],
            ["Time Shift", "x(t - t₀)", "e^{-jωt₀} X(jω)"],
            ["Rectangular Pulse rect(t/τ)", "Duration τ", "τ · sinc(ωτ / 2π) (bandwidth ∝ 1/τ)"]
        ],
        ["X(s) = ∫ x(t) e^{-st} dt", "y(t) = x(t) * h(t)  ↔  Y(s) = X(s)·H(s)", "Initial Value: x(0⁺) = lim_{s→∞} s·X(s)"],
        "Problem: Find the impulse response h(t) and check BIBO stability for a causal LTI system described by y''(t) + 5y'(t) + 6y(t) = x'(t) + x(t) with zero initial conditions.\nStep 1 (Transfer Function): Take Laplace transform: (s² + 5s + 6)Y(s) = (s + 1)X(s) → H(s) = (s + 1) / [(s + 2)(s + 3)].\nStep 2 (Poles & ROC): Poles are at s = -2 and s = -3. Since the system is causal, ROC is Re(s) > -2, which includes the jω-axis (Re(s) = 0) → System IS BIBO Stable!\nStep 3 (Partial Fractions): (s + 1)/[(s + 2)(s + 3)] = A/(s + 2) + B/(s + 3). A = (-2+1)/(-2+3) = -1; B = (-3+1)/(-3+2) = +2.\nStep 4 (Inverse Laplace): h(t) = (-e^{-2t} + 2e^{-3t}) u(t).",
        "RF spectrum analyzers, audio equalizers, analog/active filter synthesis, and RLC transient circuit analysis.",
        "Never specify a Laplace transform without its ROC: e^(-at)u(t) and -e^(-at)u(-t) share the exact same algebraic expression 1/(s+a) but have opposite ROCs!"
    ),
    make_topic(
        "ece-prob-2", ["ece"], 2, "prob",
        "Gaussian Distribution, Central Limit Theorem & Wide-Sense Stationary (WSS) Processes",
        "Gaussian PDF is fully defined by μ and σ². Sum of many independent RVs approaches Gaussian (CLT). WSS processes have constant mean and R_X(τ) depending only on lag τ.",
        "Thermal noise in resistors, wireless fading envelopes, and quantization errors in ADCs are unpredictable at any single instant, so ECE engineers model them as Random Variables (RVs) and Random Processes X(t).\n\nThe Gaussian (Normal) distribution is the most important model in communications because the Central Limit Theorem (CLT) guarantees that the sum of many independent random disturbances converges to a Gaussian bell curve. For time-varying noise, Wide-Sense Stationarity (WSS) links time-domain Autocorrelation R_X(τ) to frequency-domain Power Spectral Density S_X(f) via the Wiener-Khinchin Theorem.",
        [
            "Gaussian PDF: f_X(x) = [1 / (σ√(2π))] · exp(-(x - μ)² / (2σ²)). Standard Normal Z = (X - μ)/σ has μ = 0, σ = 1; tail probability Q(z) = P(Z > z).",
            "Linearity of Gaussians: Any linear combination Y = aX₁ + bX₂ of jointly Gaussian RVs is still Gaussian! Uncorrelated Gaussian RVs are automatically statistically independent.",
            "Central Limit Theorem (CLT): For n i.i.d. RVs with mean μ and variance σ², the normalized sum (ΣX_i - nμ)/(σ√n) converges in distribution to N(0, 1) as n → ∞.",
            "Wide-Sense Stationary (WSS) Conditions: (1) Constant mean E[X(t)] = μ_X (independent of t), and (2) Autocorrelation R_X(t₁, t₂) = E[X(t₁)X(t₂)] depends only on time difference τ = t₁ - t₂.",
            "Wiener-Khinchin Theorem: Power Spectral Density S_X(f) = FT{R_X(τ)}, and total average power E[X²(t)] = R_X(0) = ∫_{-∞}^{∞} S_X(f) df."
        ],
        ["Concept", "Mathematical Expression", "Key Property"],
        [
            ["Gaussian Q-Function", "Q(z) = P(Z > z)", "Used for Bit Error Rate: P_b = Q(√(2E_b/N_0))"],
            ["Autocorrelation R_X(τ)", "E[X(t) X(t + τ)]", "Even function; maximum at τ = 0 (= total power)"],
            ["White Noise (AWGN)", "S_n(f) = N_0 / 2", "R_n(τ) = (N_0 / 2) δ(τ) (uncorrelated samples)"],
            ["LTI Output PSD", "S_Y(f) = |H(f)|² · S_X(f)", "Filter shapes noise spectrum by |H(f)|²"]
        ],
        ["f_X(x) = (1 / (σ√(2π))) exp(-(x - μ)² / (2σ²))", "S_X(f) = ∫ R_X(τ) e^{-j2πfτ} dτ", "S_Y(f) = |H(f)|² · S_X(f)"],
        "Problem: White Gaussian noise with two-sided PSD S_n(f) = N₀/2 = 10⁻¹⁰ W/Hz passes through an ideal low-pass filter of bandwidth B = 5 MHz and passband gain H₀ = 2. Find the output average noise power.\nStep 1 (Output PSD): S_Y(f) = |H(f)|² · S_n(f) = 2² × 10⁻¹⁰ = 4 × 10⁻¹⁰ W/Hz for |f| ≤ 5 MHz (and 0 elsewhere).\nStep 2 (Integrate over Two-Sided Bandwidth [-B, +B]): P_out = ∫_{-B}^{B} S_Y(f) df = (2B) × (4 × 10⁻¹⁰) = (2 × 5 × 10⁶) × (4 × 10⁻¹⁰) = 4 × 10⁻³ W = 4 mW.",
        "AWGN communication channel modeling, Bit Error Rate (BER) prediction in 5G/Wi-Fi, radar clutter filtering, and Kalman filters.",
        "Always integrate two-sided PSD N₀/2 from -B to +B (total width 2B), giving N₀B—never accidentally multiply N₀/2 by B alone!"
    ),

    # ==================== YEAR 3 ECE ====================
    make_topic(
        "ece-ana-2", ["ece"], 3, "analog",
        "BJT Small-Signal Amplifiers, Negative Feedback & Oscillators",
        "BJT hybrid-π uses g_m = I_C/V_T and r_π = β/g_m. Negative feedback trades gain for bandwidth, stability, and lower distortion. Barkhausen criterion: |Aβ| = 1, ∠Aβ = 0°/360°.",
        "To amplify microvolt sensor or antenna signals without clipping, a BJT or MOSFET is biased in its active/saturation region and analyzed for tiny AC variations using a linearized small-signal model. Common-Emitter (CE) stages provide high voltage gain, whereas Common-Collector (Emitter Follower) stages provide near-unity gain with low output impedance for driving heavy loads.\n\nRaw open-loop transistor gain varies wildly with temperature and manufacturing tolerances. Applying Negative Feedback stabilizes closed-loop gain A_f = A / (1 + Aβ) and expands bandwidth by (1 + Aβ), while Positive Feedback satisfying the Barkhausen criterion creates self-sustaining sinusoidal oscillators.",
        [
            "BJT Hybrid-π Parameters: Transconductance g_m = I_CQ / V_T (where V_T ≈ 25 mV at 300 K); input resistance r_π = β / g_m; output resistance r_o = V_A / I_CQ.",
            "CE Amplifier Voltage Gain: A_v = -g_m · (R_C || R_L || r_o). Bypassing emitter resistor R_E with C_E maximizes gain; keeping R_E unbypassed adds local negative feedback (A_v ≈ -R_C / R_E).",
            "Four Negative Feedback Topologies: Voltage-Series (VCVS: R_in ↑, R_out ↓), Voltage-Shunt (transresistance: R_in ↓, R_out ↓), Current-Series (transconductance: R_in ↑, R_out ↑), Current-Shunt (CCCS: R_in ↓, R_out ↑).",
            "Benefits of Negative Feedback (Desensitivity D = 1 + Aβ): Gain sensitivity drops by D, bandwidth increases by D (f_H,f = f_H · D), and harmonic distortion drops by D.",
            "Barkhausen Oscillation Criterion: Loop gain L(jω₀) = A(jω₀)β(jω₀) = 1∠0° (magnitude = 1, total phase shift = 0° or 360°). Examples: RC Phase-Shift / Wien Bridge (audio) and Colpitts / Hartley LC (RF)."
        ],
        ["Topology / Circuit", "Input R_in", "Output R_out", "Primary Role"],
        [
            ["Common Emitter (CE)", "Moderate (r_π)", "High (R_C || r_o)", "High voltage & power gain"],
            ["Emitter Follower (CC)", "Very High", "Very Low", "Unity-gain impedance buffer"],
            ["Wien Bridge Oscillator", "Op-amp + RC lead-lag", "f₀ = 1/(2πRC), Gain ≥ 3", "Low-distortion audio sinewaves"],
            ["Colpitts Oscillator", "LC capacitive divider", "f₀ = 1/(2π√(L·C_eq))", "RF local oscillators"]
        ],
        ["g_m = I_CQ / V_T,   r_π = β / g_m", "A_f = A / (1 + Aβ)", "|A(jω₀) β(jω₀)| = 1,  ∠Aβ = 360°"],
        "Problem: A BJT CE amplifier is biased at I_CQ = 2 mA with β = 100, V_T = 25 mV, R_C = 4 kΩ, R_L = 4 kΩ, and r_o → ∞. Find (a) g_m, (b) r_π, and (c) midband voltage gain A_v with R_E bypassed.\nStep 1 (Transconductance): g_m = I_CQ / V_T = 2 mA / 25 mV = 80 mA/V (0.08 S).\nStep 2 (Input Resistance): r_π = β / g_m = 100 / 0.08 = 1.25 kΩ.\nStep 3 (Effective Load): R_L' = R_C || R_L = 4 kΩ || 4 kΩ = 2 kΩ.\nStep 4 (Voltage Gain): A_v = -g_m · R_L' = -0.08 × 2000 = -160 (180° phase inversion).",
        "Microphone preamplifiers, RF receiver front-ends, precision instrumentation buffers, and clock/carrier sinewave oscillators.",
        "Remember that series mixing at the input always INCREASES R_in, shunt mixing DECREASES R_in; voltage sampling at the output DECREASES R_out, and current sampling INCREASES R_out."
    ),
    make_topic(
        "ece-ctrl-2", ["ece"], 3, "control",
        "Frequency Response: Bode Plots, Gain/Phase Margins & PID Control",
        "Phase Margin PM = 180° + ∠G(jω_gc) at |G|=1; Gain Margin GM = 1/|G(jω_pc)| at ∠G=-180°. Positive GM & PM ensure closed-loop stability.",
        "While Root Locus tracks poles in the s-plane, Frequency Response methods (Bode and Nyquist plots) evaluate an open-loop system G(jω)H(jω) using pure sinusoidal inputs across frequency ω. Bode plots are especially popular in industry because they can be measured experimentally in a lab without knowing the plant's differential equations, and multiplying transfer functions becomes simple decibel addition.\n\nFrom the Bode plot, engineers read Gain Margin (GM) and Phase Margin (PM) to quantify how close a closed-loop system is to oscillation, and then tune Proportional-Integral-Derivative (PID) controllers to achieve fast rise time, zero steady-state error, and damped overshoot.",
        [
            "Bode Magnitude & Phase: Plot 20 log₁₀|G(jω)| (dB) and ∠G(jω) (degrees) vs log₁₀(ω). Each simple pole 1/(1 + jω/ω_c) drops slope by -20 dB/decade and adds -90° phase.",
            "Gain Crossover Frequency (ω_gc): Frequency where |G(jω_gc)| = 1 (0 dB). Phase Margin PM = 180° + ∠G(jω_gc).",
            "Phase Crossover Frequency (ω_pc): Frequency where ∠G(jω_pc) = -180°. Gain Margin GM (in dB) = -20 log₁₀|G(jω_pc)|.",
            "Stability Rule (Minimum-Phase Systems): System is closed-loop stable iff ω_gc < ω_pc (equivalently, PM > 0° and GM > 0 dB). Typical design target: PM ≈ 45° to 60°.",
            "PID Controller G_c(s) = K_p + K_i/s + K_d s: Proportional (K_p) speeds rise time; Integral (K_i/s) raises system type by 1 to eliminate steady-state error; Derivative (K_d s) adds phase lead to damp overshoot."
        ],
        ["Controller / Metric", "Formula / Effect", "Design Trade-off"],
        [
            ["Gain Margin (GM)", "1 / |G(jω_pc)|  (or -|G|_dB)", "Safety factor on loop gain before instability"],
            ["Phase Margin (PM)", "180° + ∠G(jω_gc)", "Damping indicator (ζ ≈ PM / 100 for PM < 65°)"],
            ["PI Controller", "K_p + K_i / s", "Zero steady-state step error, slightly slower"],
            ["PD Controller", "K_p + K_d s", "Improves PM & transient damping, amplifies HF noise"]
        ],
        ["PM = 180° + ∠G(jω_gc)", "GM_dB = -20 log₁₀|G(jω_pc)|", "G_PID(s) = K_p + K_i / s + K_d s"],
        "Problem: An open-loop system has G(jω) = 10 / [jω(1 + j0.5ω)(1 + j0.1ω)]. At ω = 4 rad/s, ∠G(j4) = -90° - arctan(2) - arctan(0.4) = -90° - 63.4° - 21.8° = -175.2° and |G(j4)| = 10 / [4 × √5 × √1.16] = 1.038. Estimate stability.\nStep 1 (Check Gain Crossover): Since |G(j4)| = 1.038 ≈ 1, ω_gc ≈ 4.1 rad/s.\nStep 2 (Phase Margin): At ω = 4 rad/s, PM ≈ 180° - 175.2° = +4.8° (very small positive margin → lightly damped oscillatory response!).\nStep 3 (Remediation): Reducing gain K from 10 to 5 shifts the 0 dB line down by 6 dB, lowering ω_gc and boosting PM above 40°.",
        "Drone flight stabilization (PID attitude loops), hard-disk drive head positioning, cruise control, and industrial PLC temperature loops.",
        "An integrator (1/s) starts the Bode magnitude at -20 dB/dec and phase at -90° right from ω = 0; every factor of 10 in frequency changes slope by ±20 dB/dec per pole/zero."
    ),
    make_topic(
        "ece-com-2", ["ece"], 3, "comms",
        "Digital Modulation: BPSK, QPSK, QAM & Matched Filter BER",
        "Matched filter maximizes output SNR = 2E_b/N_0. BPSK achieves P_b = Q(√(2E_b/N_0)) at 1 bit/sym; QPSK doubles spectral efficiency (2 bits/sym) at the same BER!",
        "Modern wireless, satellite, and broadband systems transmit digital bits rather than raw analog waveforms because digital signals can be regenerated cleanly and protected by error-correcting codes. Digital passband modulation maps bit sequences onto carrier amplitude, phase, or frequency—such as Binary Phase Shift Keying (BPSK), Quadrature Phase Shift Keying (QPSK), and M-ary Quadrature Amplitude Modulation (QAM).\n\nAt the receiver, the optimal linear filter for maximizing Signal-to-Noise Ratio (SNR) in Additive White Gaussian Noise (AWGN) is the Matched Filter, whose impulse response is a time-reversed conjugate copy of the transmitted pulse: h(t) = s*(T - t).",
        [
            "BPSK Constellation: Two antipodal signals s₁(t) = +A cos(ω_c t) and s₂(t) = -A cos(ω_c t) separated by Euclidean distance d_min = 2√E_b.",
            "Matched Filter Optimality: By Cauchy-Schwarz inequality, max output SNR at sampling instant t = T is (S/N)_max = 2 E_b / N₀ (for BPSK), independent of pulse shape!",
            "BPSK Bit Error Rate: P_b = Q(d_min / (2√(N₀/2))) = Q(√(2 E_b / N₀)).",
            "QPSK (4-PSK): Uses two orthogonal carriers cos(ω_c t) and sin(ω_c t) (I and Q channels), sending 2 bits/symbol. With Gray coding, QPSK has the EXACT SAME BER as BPSK vs E_b/N₀, while doubling bandwidth efficiency!",
            "M-QAM Trade-off: 16-QAM (4 bits/sym) and 64-QAM (6 bits/sym) pack points tightly in the I-Q plane—boosting data rate but shrinking d_min, thus requiring higher SNR."
        ],
        ["Modulation", "Bits / Symbol", "BER (Gray Coded)", "Spectral Efficiency"],
        [
            ["BPSK", "1 bit/symbol", "Q(√(2 E_b / N₀))", "1 bps/Hz (baseband BW)"],
            ["QPSK", "2 bits/symbol", "Q(√(2 E_b / N₀))", "2× BPSK rate in same BW"],
            ["16-QAM", "4 bits/symbol", "≈ (3/4) Q(√(0.8 E_b / N₀))", "4× BPSK rate (needs high SNR)"],
            ["Coherent BFSK", "1 bit/symbol", "Q(√(E_b / N₀))", "3 dB worse than BPSK"]
        ],
        ["h_opt(t) = s(T - t)", "P_b (BPSK / QPSK) = Q(√(2 E_b / N₀))", "R_b = k · R_s  (where k = log_2 M)"],
        "Problem: A 16-QAM system transmits at a symbol rate R_s = 1 Mbaud over a channel. Calculate (a) the bit rate R_b, and (b) the energy per symbol E_s if energy per bit E_b = 4 × 10⁻¹² J.\nStep 1 (Bits per Symbol): M = 16 → k = log_2(16) = 4 bits/symbol.\nStep 2 (Bit Rate): R_b = k · R_s = 4 × 1 Mbaud = 4 Mbps.\nStep 3 (Symbol Energy): E_s = k · E_b = 4 × (4 × 10⁻¹²) = 16 × 10⁻¹² J = 16 pJ.",
        "4G LTE / 5G NR (QPSK to 256-QAM adaptive modulation), Wi-Fi 6 (1024-QAM), and deep-space NASA probes (BPSK for extreme noise resilience).",
        "Always use Gray coding (adjacent constellation symbols differ by only 1 bit) so a single-symbol noise error causes only 1 bit error instead of log_2(M) errors!"
    ),
    make_topic(
        "ece-em-2", ["ece"], 3, "em",
        "Maxwell's Equations, Uniform Plane Waves & Skin Depth",
        "Maxwell's 4 equations unify E and H fields; displacement current ∂D/∂t enables EM wave propagation at c = 1/√(με). Skin depth δ = 1/√(π f μ σ) limits penetration in conductors.",
        "James Clerk Maxwell unified electricity, magnetism, and optics into four coupled partial differential equations. His crucial addition of the displacement current term ∂D/∂t to Ampere's Law predicted that time-varying electric and magnetic fields regenerate each other and propagate through empty space as transverse electromagnetic (TEM) waves at the speed of light.\n\nIn practical RF and microwave engineering, solving Maxwell's wave equation reveals how waves behave in lossless dielectrics versus lossy conductors—explaining intrinsic impedance η = √(μ/ε), Poynting power flow S = E × H, and the Skin Effect that forces high-frequency currents to the outer surface of copper traces.",
        [
            "Maxwell's Differential Equations (Time-Varying): (1) ∇·D = ρ_v (Gauss); (2) ∇·B = 0 (No magnetic monopoles); (3) ∇×E = -∂B/∂t (Faraday); (4) ∇×H = J + ∂D/∂t (Ampere-Maxwell).",
            "Helmholtz Wave Equation (Lossless, Source-Free): Taking curl of Faraday's law gives ∇²E - με ∂²E/∂t² = 0, yielding phase velocity v_p = 1/√(με) = c / √(μ_r ε_r).",
            "TEM Plane Wave Properties: E, H, and propagation vector k are mutually perpendicular; intrinsic impedance η = |E|/|H| = √(μ/ε) (η₀ ≈ 120π ≈ 377 Ω in free space).",
            "Poynting Vector: Instantaneous power density S = E × H (W/m²); time-average power density S_avg = (1/2) Re(E × H*) = |E₀|² / (2η) along propagation.",
            "Good Conductor & Skin Depth (σ ≫ ωε): Attenuation constant α ≈ β ≈ √(π f μ σ). Skin depth δ = 1/α = 1/√(π f μ σ) is the depth where field/current drops to e⁻¹ (36.8%)."
        ],
        ["Medium Type", "Condition", "Intrinsic Impedance η", "Attenuation / Speed"],
        [
            ["Free Space", "σ = 0, ε_r = 1, μ_r = 1", "η₀ = 120π ≈ 377 Ω", "α = 0, v_p = 3×10⁸ m/s"],
            ["Lossless Dielectric", "σ = 0, ε = ε₀ε_r", "377 / √ε_r Ω", "α = 0, v_p = c / √ε_r"],
            ["Good Conductor", "σ ≫ ωε", "√(jωμ/σ) (45° phase)", "δ = 1 / √(π f μ σ)"]
        ],
        ["∇×H = J + ∂D/∂t", "η₀ = √(μ₀ / ε₀) ≈ 377 Ω", "δ = 1 / √(π f μ σ)"],
        "Problem: Calculate the skin depth δ of copper (σ = 5.8 × 10⁷ S/m, μ_r = 1) at f = 100 MHz, and find the average power density of a free-space plane wave with |E₀| = 10 V/m.\nStep 1 (Skin Depth): δ = 1 / √(π × 10⁸ × 4π×10⁻⁷ × 5.8×10⁷) = 1 / √(2.2898 × 10¹⁰) = 1 / 1.513×10⁵ ≈ 6.61 μm!\nStep 2 (Power Density): S_avg = |E₀|² / (2η₀) = 10² / (2 × 377) = 100 / 754 ≈ 0.1326 W/m².",
        "RF PCB trace design (gold/silver plating due to skin effect), radar stealth absorbers, EMI shielding enclosures, and microwave waveguides.",
        "Skin depth shrinks as 1/√f, so at GHz frequencies current flows only in the outer few micrometers of copper—causing high AC resistance even in thick wires!"
    ),
    make_topic(
        "ece-mic-2", ["ece"], 3, "micro",
        "8051 / ARM Interrupts, Timers & Serial UART Communication",
        "Interrupts pause main execution via an IVT/vector address, saving PC on the stack. Timers count clock ticks for exact delays; UART sends asynchronous frames (Start + 8 Data + Stop).",
        "Polling a button or sensor inside an infinite loop wastes CPU cycles and misses fast events. Microcontrollers (such as the 8051 and ARM Cortex-M) solve this with hardware Interrupts: an external pin or internal peripheral triggers an immediate jump to an Interrupt Service Routine (ISR), while hardware automatically pushes the Program Counter (PC) onto the stack.\n\nOn-chip Timers/Counters offload timekeeping from the CPU by counting crystal oscillator pulses, while UART (Universal Asynchronous Receiver-Transmitter) uses a timer-generated baud rate to exchange serial data without a shared clock wire.",
        [
            "Interrupt Execution Cycle: (1) Finish current instruction; (2) Push PC onto Stack; (3) Disable lower-priority interrupts; (4) Jump to fixed Interrupt Vector Address; (5) Execute ISR; (6) Execute RETI (pops PC and re-enables interrupts).",
            "8051 Priority & Vectors: External INT0 (0003H), Timer 0 TF0 (000BH), External INT1 (0013H), Timer 1 TF1 (001BH), Serial RI/TI (0023H). Enabled via IE register.",
            "8051 Timer Mode 1 (16-bit): Counts from loaded value (THx, TLx) up to FFFFH, rolling over to 0000H and setting overflow flag TFx. Machine cycle T_mc = 12 / f_osc.",
            "Timer Reload Value: Count N = Desired_Delay / T_mc; Reload value = 65536 - N (in hex).",
            "UART Frame & Baud Rate: 1 Start bit (0) + 8 Data bits (LSB first) + optional Parity + 1 Stop bit (1) = 10 bits/byte. In 8051 Mode 1, Timer 1 Mode 2 (8-bit auto-reload) sets Baud = f_osc / (12 × 32 × (256 - TH1))."
        ],
        ["Peripheral / Concept", "8051 / ARM Mechanism", "Key Equation / Detail"],
        [
            ["ISR Return (RETI vs RET)", "RETI restores PC AND interrupt flag", "Using RET instead of RETI blocks future interrupts"],
            ["Timer Mode 1", "16-bit non-auto-reload", "Max count = 65,536 ticks"],
            ["Timer Mode 2", "8-bit auto-reload (THx → TLx)", "Ideal for jitter-free UART baud rate"],
            ["UART Framing", "Start(0) + 8 Data + Stop(1)", "10 bits per byte; 9600 bps ≈ 960 Bytes/s"]
        ],
        ["T_mc = 12 / f_osc  (Standard 8051)", "Reload = 65536 - (Delay / T_mc)", "TH1 = 256 - [f_osc / (384 × Baud)]"],
        "Problem: Using an 8051 with crystal f_osc = 11.0592 MHz, find the TH1 reload value in Timer 1 Mode 2 to generate a 9600 bps UART baud rate (SMOD = 0).\nStep 1 (Machine Cycle Frequency): f_mc = 11.0592 MHz / 12 = 921.6 kHz.\nStep 2 (UART Divider): UART divides f_mc by 32 → 921,600 / 32 = 28,800 Hz.\nStep 3 (Timer 1 Counts Needed): N = 28,800 / 9600 = 3 ticks.\nStep 4 (TH1 Value): TH1 = 256 - 3 = 253 = 0xFD (exact integer—zero baud error, which is why 11.0592 MHz crystals are standard!).",
        "GPS module NMEA serial parsing, PWM motor speed control, ultrasonic distance measurement, and industrial Modbus RS-485 nodes.",
        "Always check whether SMOD = 1 (doubles baud rate) or SMOD = 0, and remember to keep ISRs ultra-short (set a flag and process heavy math in `main()`)."
    ),
    make_topic(
        "ece-dsp-2", ["ece"], 3, "dsp",
        "FIR vs IIR Digital Filter Design (Windowing & Bilinear Transform)",
        "FIR filters (non-recursive) are always stable and have exact linear phase. IIR filters (recursive) achieve sharp cutoffs with low order via Bilinear Transform s = (2/T)(1-z⁻¹)/(1+z⁻¹).",
        "Digital filters shape the frequency spectrum of sampled signals using pure arithmetic (delays, multipliers, and adders). They fall into two major families: Finite Impulse Response (FIR) filters, whose output depends only on present and past inputs, and Infinite Impulse Response (IIR) filters, which include feedback from past outputs.\n\nChoosing between FIR and IIR is a classic DSP engineering trade-off: FIR filters guarantee stability and distortion-free linear phase (preserving waveform shape in audio/ECG), whereas IIR filters mimic classic analog Butterworth/Chebyshev responses with far fewer multiplications.",
        [
            "FIR Difference Equation: y[n] = Σ_{k=0}^{M} b_k x[n - k]. System function H(z) has poles only at z = 0 → Always BIBO stable!",
            "Linear Phase Condition in FIR: Achieved iff impulse response is symmetric: h[n] = h[N - 1 - n] (Type I/II) or antisymmetric: h[n] = -h[N - 1 - n]. Constant group delay τ = (N - 1)/2 samples.",
            "Windowing Method: Multiply ideal infinite sinc h_d[n] by finite window w[n] (Rectangular, Hamming, Blackman). Hamming gives -53 dB sidelobe attenuation at the cost of wider transition band Δω ≈ 8π/N.",
            "IIR Bilinear Transform: Maps analog s-plane to digital z-plane via s = (2/T) · (1 - z⁻¹)/(1 + z⁻¹). Maps entire jΩ axis onto the unit circle (zero aliasing!) and preserves stability (LHP → inside unit circle).",
            "Frequency Warping: Bilinear transform introduces nonlinear compression Ω = (2/T) tan(ω/2), corrected by pre-warping critical analog cutoff frequencies before designing H_a(s)."
        ],
        ["Feature", "FIR Filter", "IIR Filter"],
        [
            ["Feedback / Poles", "No feedback (all poles at z = 0)", "Has feedback poles (must lie inside |z| < 1)"],
            ["Stability", "Unconditionally Stable", "Can become unstable from coefficient quantization"],
            ["Phase Response", "Exact Linear Phase possible", "Nonlinear phase (distorts pulse shape)"],
            ["Computational Cost", "Higher order N needed for sharp cutoff", "Very efficient (low order for sharp cutoff)"]
        ],
        ["H_FIR(z) = Σ b_k z^{-k}", "s = (2/T) (1 - z⁻¹) / (1 + z⁻¹)", "Ω_prewarp = (2/T) tan(ω_d / 2)"],
        "Problem: Convert an analog 1st-order low-pass filter H_a(s) = 2 / (s + 2) into a digital IIR filter using the Bilinear Transform with sampling period T = 1 s.\nStep 1 (Substitute s): With T = 1, s = 2 (1 - z⁻¹)/(1 + z⁻¹).\nStep 2 (Algebra): H(z) = 2 / [2(1 - z⁻¹)/(1 + z⁻¹) + 2] = 1 / [(1 - z⁻¹)/(1 + z⁻¹) + 1].\nStep 3 (Simplify): Multiply numerator and denominator by (1 + z⁻¹): H(z) = (1 + z⁻¹) / [(1 - z⁻¹) + (1 + z⁻¹)] = 0.5 (1 + z⁻¹). (Notice the pole cancelled/landed at z = 0 here; in general it gives y[n] + a₁y[n-1] = b₀x[n] + b₁x[n-1]).",
        "ECG biomedical baseline removal (linear-phase FIR), MP3/AAC audio equalizers, active noise-canceling headphones, and SDR channelizers.",
        "Never use Impulse Invariance for High-Pass or Band-Stop IIR filters because of severe frequency aliasing—always use the Bilinear Transform with frequency pre-warping!"
    ),

    # ==================== YEAR 4 ECE ====================
    make_topic(
        "ece-vlsi-2", ["ece"], 4, "vlsi",
        "MOSFET Scaling, Elmore Delay & Static Timing Analysis (STA)",
        "Elmore delay models RC interconnect trees cleanly. Static Timing Analysis checks Setup (T_clk ≥ T_cq + T_comb + T_setup) and Hold (T_cq + T_comb ≥ T_hold) across all paths.",
        "As CMOS transistors scale down to nanometer nodes (7 nm, 3 nm), wire RC delay dominates over gate switching delay. Rather than running slow SPICE simulations on billions of gates, VLSI designers use the Elmore Delay model for fast RC timing estimation and Static Timing Analysis (STA) to mathematically prove that every flip-flop-to-flip-flop path meets clock-frequency and hold-time rules across worst-case process, voltage, and temperature (PVT) corners.\n\nMeanwhile, Dennard scaling (constant electric field) broke down because threshold voltage V_th cannot scale without exploding subthreshold leakage power.",
        [
            "Elmore Delay Model: For an RC ladder/tree, delay at node i is τ_Di = Σ_k R_ik · C_k, where R_ik is the shared resistance from source to nodes i and k. For a uniform distributed wire of length L (R_w, C_w): τ_wire = 0.5 R_w C_w (half of lumped RC).",
            "Repeater Insertion: Since wire delay grows quadratically (∝ L²), breaking a long wire into k segments with buffers reduces delay from O(L²) to O(L).",
            "Setup Time Check (Max Delay / Slow Path): Launching FF clock-to-Q + combinational max delay + receiving FF setup ≤ T_clk + T_skew → T_clk ≥ t_cq,max + t_comb,max + t_setup - t_skew.",
            "Hold Time Check (Min Delay / Fast Path): Data must NOT race through too fast and overwrite the current cycle: t_cq,min + t_comb,min ≥ t_hold + t_skew.",
            "Short-Channel Effects & FinFETs: Velocity saturation (I_D ∝ V_ov instead of V_ov²), DIBL (Drain-Induced Barrier Lowering reduces V_th at high V_DS), solved at <22 nm by 3D FinFET/GAAFET gates."
        ],
        ["Timing / Scaling Concept", "Formula / Rule", "Fix if Violated"],
        [
            ["Distributed RC Wire", "τ = 0.5 R_w C_w", "Insert CMOS repeaters / buffers"],
            ["Setup Check", "t_cq + t_comb + t_setup ≤ T_clk + t_skew", "Lower clock freq, pipeline, or upsize gates"],
            ["Hold Check", "t_cq,min + t_comb,min ≥ t_hold + t_skew", "Insert delay buffers (independent of T_clk!)"],
            ["DIBL & Leakage", "I_sub ∝ exp((V_GS - V_th)/(n V_T))", "Multi-V_th cells, power gating, FinFET"]
        ],
        ["τ_wire = 0.5 R_w C_w", "T_clk,min = t_cq,max + t_comb,max + t_setup - t_skew", "Hold: t_cq,min + t_comb,min ≥ t_hold + t_skew"],
        "Problem: Two flip-flops have t_cq = 120 ps (min 80 ps), t_setup = 50 ps, t_hold = 40 ps, combinational logic delay t_comb = 400 ps (min 200 ps), and clock skew t_skew = +30 ps (receiving clock arrives 30 ps late). Find f_max and verify hold.\nStep 1 (Setup / f_max): T_clk,min = 120 + 400 + 50 - 30 = 540 ps → f_max = 1 / (540 × 10⁻¹²) = 1.852 GHz.\nStep 2 (Hold Check): Arrival_min = t_cq,min + t_comb,min = 80 + 200 = 280 ps. Required = t_hold + t_skew = 40 + 30 = 70 ps. Since 280 ps ≥ 70 ps, Hold Slack = +210 ps (PASS!).",
        "Apple/AMD/Qualcomm SoC timing sign-off (Synopsys PrimeTime), clock-tree synthesis, and low-power mobile chip design.",
        "Lowering clock frequency fixes Setup violations, NEVER Hold violations—Hold checks happen on the same clock edge and depend only on min path delay vs skew!"
    ),
    make_topic(
        "ece-ant-2", ["ece"], 4, "antenna",
        "Rectangular Waveguides (TE10 Mode), Horn/Microstrip Antennas & Radar",
        "Waveguide TE10 has cutoff f_c = c/(2a); waveguide wavelength λ_g > λ_0. Friis: P_r ∝ 1/R². Radar range: P_r ∝ 1/R⁴.",
        "At microwave frequencies (>3 GHz), coaxial cables suffer severe dielectric and skin-effect losses. Hollow metallic Rectangular Waveguides solve this by confining EM waves inside air-filled conducting walls of width a > b. Because boundary conditions forbid tangential E-field at the metal walls, TEM waves cannot exist in a single-conductor hollow pipe—only Transverse Electric (TE_mn) and Transverse Magnetic (TM_mn) modes propagate above a cutoff frequency f_c.\n\nFor wireless radiation, Microstrip Patch Antennas (compact, PCB-printable) and Horn Antennas couple guided waves into free space, governed by the Friis Transmission Equation and Radar Range Equation.",
        [
            "Rectangular Waveguide Cutoff Frequency: f_c(m,n) = [c / (2√(μ_r ε_r))] · √((m/a)² + (n/b)²). Dominant mode (lowest f_c) for a > b is TE₁₀ with f_c10 = c / (2a), λ_c = 2a.",
            "Guide Wavelength & Phase Velocity: λ_g = λ_0 / √(1 - (f_c/f)²). Phase velocity v_p = c / √(1 - (f_c/f)²) > c, while group velocity v_g = c · √(1 - (f_c/f)²) < c (v_p · v_g = c²).",
            "Microstrip Patch Antenna: Resonant length L ≈ λ_0 / (2√ε_eff), radiating from fringing fields at the two open ends.",
            "Friis Transmission Equation: P_r = P_t G_t G_r (λ / (4π R))² (free-space path loss scales as R²).",
            "Radar Range Equation: P_r = [P_t G² λ² σ] / [(4π)³ R⁴], where σ is Radar Cross Section (RCS). Because the wave travels to the target and back, received power drops as R⁴!"
        ],
        ["System / Mode", "Key Formula", "Physical Meaning"],
        [
            ["Waveguide TE₁₀ Cutoff", "f_c = c / (2a)", "Passes f > f_c; acts as a High-Pass Filter"],
            ["Waveguide Impedance Z_TE", "η / √(1 - (f_c/f)²)", "Purely real above f_c, imaginary below f_c"],
            ["Friis Equation (Comms)", "P_r ∝ 1 / R²", "One-way link; doubling R drops P_r by 6 dB"],
            ["Radar Equation", "P_r ∝ 1 / R⁴", "Two-way echo; doubling R drops P_r by 12 dB"]
        ],
        ["f_c10 = c / (2a)", "λ_g = λ_0 / √(1 - (f_c / f)²)", "R_max = [ (P_t G² λ² σ) / ((4π)³ P_min) ]^(1/4)"],
        "Problem: An air-filled rectangular waveguide has inner dimensions a = 2.286 cm, b = 1.016 cm (WR-90 X-band) operating at f = 10 GHz. Find (a) TE₁₀ cutoff f_c, (b) free-space λ₀, and (c) guide wavelength λ_g.\nStep 1 (Cutoff Frequency): f_c = (3 × 10⁸) / (2 × 0.02286) = 6.562 GHz. Since 10 GHz > 6.562 GHz, TE₁₀ propagates.\nStep 2 (Free-Space λ₀): λ₀ = c / f = 3×10⁸ / 10¹⁰ = 3.0 cm.\nStep 3 (Guide Wavelength): λ_g = 3.0 / √(1 - (6.562/10)²) = 3.0 / √(1 - 0.4306) = 3.0 / 0.7546 = 3.976 cm.",
        "Airport air-traffic radar, 5G mmWave phased-array patch antennas, satellite dishes, and microwave oven magnetron feeds.",
        "Always check that a > b so TE₁₀ is the dominant mode, and remember R_max in Radar scales with P_t^(1/4)—to double radar range, you must increase transmit power by 16× (12 dB)!"
    ),
    make_topic(
        "ece-opt-2", ["ece"], 4, "optical",
        "WDM, EDFA Optical Amplifiers & Geostationary Satellite Link Budgets",
        "WDM multiplexes multiple wavelengths on one fiber; EDFA amplifies 1550 nm signals directly in glass without O-E-O conversion. Satellite links use E_b/N_0 = EIRP + G/T - L_fs - k - R_b.",
        "Long-haul optical networks achieve terabit-per-second capacity on a single hair-thin fiber using Wavelength Division Multiplexing (WDM) and Erbium-Doped Fiber Amplifiers (EDFAs). Instead of converting weak optical pulses back into electricity every 80 km, an EDFA uses a 980 nm or 1480 nm pump laser to amplify all 1550 nm C-band WDM channels simultaneously inside the glass core.\n\nWhere fiber cannot reach—oceans, aircraft, and remote regions—Geostationary (GEO, 35,786 km) and Low Earth Orbit (LEO, ~550 km) satellites provide global coverage governed by the RF Satellite Link Budget.",
        [
            "WDM & DWDM: Dense WDM packs 40–160 independent laser wavelengths spaced at 50 GHz or 100 GHz (0.8 nm) inside the low-loss 1530–1565 nm C-band.",
            "EDFA Working Principle: Erbium ions (Er³⁺) doped in silica are pumped by 980 nm/1480 nm lasers to a metastable state; incoming 1550 nm photons trigger stimulated emission (gain ~30 dB, NF ~4–5 dB).",
            "Dispersion Compensation: Chromatic dispersion D (ps/nm·km) spreads pulses over distance L (Δt = D · Δλ · L), limiting bit rate unless compensated by Dispersion Compensating Fiber (DCF).",
            "Satellite Link Parameters: EIRP (dBW) = P_t (dBW) + G_t (dBi); Free-Space Path Loss L_fs = 20 log₁₀(4π d / λ) (~200 dB for GEO!).",
            "Receiver Figure of Merit (G/T) & Link Equation: [C/N₀]_dB = EIRP - L_fs + (G/T) - k_dB (where Boltzmann k = -228.6 dBW/K·Hz), and [E_b/N₀]_dB = [C/N₀]_dB - 10 log₁₀(R_b)."
        ],
        ["Technology", "Key Band / Metric", "Advantage / Trade-off"],
        [
            ["DWDM (C-Band)", "1530–1565 nm (0.2 dB/km)", "Multi-Tbps on single fiber"],
            ["EDFA Amplifier", "980 nm pump → 1550 nm gain", "All-optical, amplifies all WDM channels at once"],
            ["GEO Satellite (35,786 km)", "240–270 ms round-trip latency", "3 satellites cover Earth; stationary dish"],
            ["LEO Satellite (~550 km)", "~20–40 ms latency", "Low path loss, requires tracking constellation"]
        ],
        ["Δt_disp = D · Δλ · L", "EIRP = P_t + G_t (dBW)", "C/N₀ = EIRP - L_fs + G/T + 228.6 (dB-Hz)"],
        "Problem: A GEO satellite transponder has EIRP = 48 dBW, path loss L_fs = 206 dB, earth station G/T = 22 dB/K, and Boltzmann constant k = -228.6 dBW/K·Hz. Find C/N₀ and E_b/N₀ for a 2 Mbps (63 dB-Hz) link.\nStep 1 (C/N₀): C/N₀ = 48 - 206 + 22 - (-228.6) = 92.6 dB-Hz.\nStep 2 (Bit Rate in dB): 10 log₁₀(2 × 10⁶) = 63.01 dB-Hz.\nStep 3 (E_b/N₀): E_b/N₀ = 92.6 - 63.01 = 29.59 dB (ample margin above ~10 dB QPSK threshold).",
        "Subsea optical fiber cables, Starlink LEO broadband, DTH satellite TV, and GPS/NavIC navigation.",
        "In link budgets, ALWAYS convert linear ratios (G, T, R_b) into dB via 10 log₁₀(·) before adding or subtracting, and never forget the minus sign on k = -228.6 dBW/K·Hz!"
    ),
    make_topic(
        "ece-emb-2", ["ece"], 4, "embedded",
        "I2C, SPI Protocols, Watchdog Timers & Low-Power Sleep Modes",
        "SPI is full-duplex 4-wire (MOSI, MISO, SCLK, CS) at high speed; I2C is half-duplex 2-wire (SDA, SCL) with 7-bit addressing. Watchdog timers reset hung firmware.",
        "Embedded systems connect a central microcontroller to dozens of sensors, displays, and memory chips on a PCB. Rather than wasting parallel GPIO pins, engineers use serial buses: SPI (Serial Peripheral Interface) for high-speed streaming like TFT displays and SD cards, and I2C (Inter-Integrated Circuit) for connecting many low-speed sensors using only two wires.\n\nTo guarantee reliability in unattended IoT nodes and automotive ECUs, embedded firmware combines Watchdog Timers (WDT) to recover from software freezes with deep-sleep power modes that extend coin-cell battery life from days to years.",
        [
            "SPI Architecture (4-Wire): SCLK (clock), MOSI (Master Out Slave In), MISO (Master In Slave Out), and active-low Chip Select (CS/SS) per slave. Full-duplex shift-register exchange at 10–50+ MHz.",
            "I2C Architecture (2-Wire Open-Drain): SDA (data) and SCL (clock) pulled high by external pull-up resistors R_p. Supports multi-master arbitration, 7-bit device addresses, and ACK/NACK bit after every byte (100 kHz Standard / 400 kHz Fast).",
            "Watchdog Timer (WDT): Independent hardware countdown timer clocked by a separate RC oscillator. Main loop must periodically 'kick/pet' the WDT; if firmware hangs, WDT overflows and forces a hardware MCU reset.",
            "Power Modes & Duty Cycling: Average current I_avg = (I_active · t_active + I_sleep · t_sleep) / T_total. Turning off CPU clocks and peripherals in Deep Sleep drops current from ~15 mA to ~2 μA.",
            "ISR + Sleep Pattern: MCU sleeps in low-power mode until a GPIO or RTC interrupt wakes it, processes the sensor reading in milliseconds, and returns to sleep."
        ],
        ["Protocol / Feature", "Wires & Speed", "Addressing / Key Trait"],
        [
            ["SPI", "4+ wires (MOSI, MISO, SCLK, CS)", "Hardware CS pin per slave; full-duplex, fastest"],
            ["I2C", "2 wires (SDA, SCL + pull-ups)", "7-bit/10-bit software address; half-duplex, ACK bit"],
            ["UART", "2 wires (TX, RX), async", "Point-to-point only; needs matching baud rate"],
            ["Watchdog Timer", "Internal independent RC clock", "Auto-resets MCU if firmware deadlocks"]
        ],
        ["I_avg = (I_active · t_active + I_sleep · t_sleep) / T_total", "Battery Life (hrs) = Capacity (mAh) / I_avg (mA)", "R_pullup(min) = (V_DD - 0.4) / 3 mA"],
        "Problem: An IoT weather node powered by a 1000 mAh battery wakes up for 100 ms every 10 seconds to read an I2C sensor and transmit via BLE. Active current = 20 mA, Deep-Sleep current = 10 μA (0.01 mA). Estimate battery life.\nStep 1 (Time Fractions): T = 10 s; t_active = 0.1 s (1%); t_sleep = 9.9 s (99%).\nStep 2 (Average Current): I_avg = (20 × 0.01) + (0.01 × 0.99) = 0.20 + 0.0099 = 0.2099 mA.\nStep 3 (Battery Life): Hours = 1000 mAh / 0.2099 mA ≈ 4,764 hours ≈ 198.5 days (~6.5 months).",
        "Smartwatches, automotive CAN/SPI sensor hubs, medical insulin pumps, and industrial LoRaWAN environmental monitors.",
        "I2C lines MUST have external pull-up resistors (typically 2.2 kΩ–10 kΩ) because open-drain drivers can only pull the line LOW, never HIGH!"
    ),
    make_topic(
        "ece-wir-2", ["ece"], 4, "wireless",
        "Multiple Access (TDMA, FDMA, CDMA, OFDMA) & 5G Massive MIMO Beamforming",
        "CDMA separates users by orthogonal Walsh codes (processing gain B/R). OFDMA assigns time-frequency resource blocks (4G/5G). Beamforming steers narrow beams using phase-shifted antenna arrays.",
        "Wireless spectrum is a shared public resource where thousands of smartphones must communicate with a single base station simultaneously. Multiple Access schemes divide this resource cleanly across frequency (FDMA), time (TDMA), orthogonal spreading codes (CDMA), or two-dimensional time-frequency Resource Blocks (OFDMA in 4G/5G).\n\nTo meet 5G's 10 Gbps peak speeds and millimeter-wave path-loss challenges, 5G NR combines OFDMA with Massive MIMO (64+ antenna elements at the gNodeB) to focus narrow, high-gain beams directly at each user.",
        [
            "FDMA & TDMA: FDMA divides total bandwidth into non-overlapping channels (needs guard bands); TDMA assigns rotating time slots on one carrier (needs guard times & synchronization).",
            "CDMA (Code Division Multiple Access): Every user transmits across the full bandwidth simultaneously using a unique orthogonal Walsh/PN code c_k(t). Processing Gain G_p = W / R_b suppresses other users' interference.",
            "OFDMA (4G LTE / 5G NR): Divides OFDM subcarriers and time symbols into Resource Blocks (12 subcarriers × 14 symbols). Scheduler dynamically allocates clean subcarriers to each user (multi-user diversity).",
            "Massive MIMO Beamforming: Applying complex weights w_n = e^{-j n k d sin(θ)} across an N-element antenna array steers the main lobe toward angle θ, yielding array gain ≈ N (10 log₁₀ N dB).",
            "5G NR Three Pillars: eMBB (Enhanced Mobile Broadband, >10 Gbps), URLLC (Ultra-Reliable Low-Latency <1 ms for autonomous/surgery), and mMTC (Massive IoT, 1M devices/km²)."
        ],
        ["Scheme", "Resource Shared", "Used In & Key Trait"],
        [
            ["FDMA", "Frequency sub-bands", "1G AMPS; simple, continuous TX"],
            ["TDMA", "Time slots", "2G GSM (8 slots/carrier)"],
            ["CDMA", "Orthogonal spreading codes", "3G UMTS/WCDMA; soft capacity limit"],
            ["OFDMA", "2D Time-Frequency Resource Blocks", "4G LTE, 5G NR, Wi-Fi 6; immune to ISI"]
        ],
        ["Processing Gain G_p = W / R_b", "Array Factor AF(θ) = Σ e^{j n (kd cosθ + β)}", "SNR_beam ≈ N · SNR_single"],
        "Problem: A CDMA system has spread bandwidth W = 1.25 MHz and user data rate R_b = 9.6 kbps. If minimum required E_b/I_0 is 6 dB (linear = 4), find (a) Processing Gain G_p and (b) maximum simultaneous users M (assuming single-cell, ideal power control).\nStep 1 (Processing Gain): G_p = W / R_b = 1.25 × 10⁶ / 9600 = 130.2 (21.15 dB).\nStep 2 (Capacity Bound): E_b/I_0 = G_p / (M - 1) ≥ 4 → M - 1 ≤ 130.2 / 4 = 32.5 → M = 33 simultaneous users.",
        "5G NR base stations (Sub-6 GHz and 28 GHz mmWave), Wi-Fi 6/7 routers, and GPS satellite CDMA ranging.",
        "CDMA requires strict closed-loop Power Control—otherwise a user close to the tower drowns out distant users (the Near-Far Problem)!"
    ),

    # ==================== CSE (EXPANDED + 2ND TOPIC EACH) ====================
    make_topic(
        "cse-dsa-2", ["cse"], 2, "cse-dsa",
        "Dynamic Programming (0/1 Knapsack, LCS) & Greedy Algorithms",
        "Dynamic Programming solves overlapping subproblems bottom-up/memoized; Greedy makes locally optimal choices (Dijkstra, Huffman, Kruskal MST).",
        "When brute-force recursion explores exponentially many combinations O(2ⁿ), Dynamic Programming (DP) reduces complexity to polynomial time by storing solutions to overlapping subproblems in a table. For a problem to suit DP, it must exhibit two properties: Optimal Substructure (optimal solution builds from optimal sub-solutions) and Overlapping Subproblems.\n\nIn contrast, Greedy algorithms make the locally best choice at each step without reconsidering—working when the Greedy-Choice Property holds (such as Minimum Spanning Trees, Activity Selection, and Huffman Coding), but failing on general problems like 0/1 Knapsack.",
        [
            "Memoization (Top-Down) vs Tabulation (Bottom-Up): Memoization caches recursive results on demand; Tabulation fills an iterative DP table in topological order with zero recursion overhead.",
            "0/1 Knapsack Recurrence: Items (weight w_i, value v_i), capacity W. dp[i][w] = max(dp[i-1][w], v_i + dp[i-1][w - w_i]) if w_i ≤ w, else dp[i-1][w]. Time & space: O(nW) (space reducible to O(W)).",
            "Longest Common Subsequence (LCS): For strings A[1..m], B[1..n]: if A[i]==B[j], dp[i][j] = 1 + dp[i-1][j-1]; else max(dp[i-1][j], dp[i][j-1]). Time: O(mn).",
            "Greedy Fractional Knapsack vs 0/1: Fractional allows splitting items → sort by value/weight ratio (O(n log n) Greedy works!). 0/1 does not allow splitting → Greedy fails, DP required.",
            "Minimum Spanning Tree (MST): Kruskal's sorts edges O(E log E) and uses Disjoint Set Union (DSU) to avoid cycles; Prim's grows tree from a vertex using a Min-Heap O((V+E) log V)."
        ],
        ["Problem", "Best Paradigm", "Time Complexity", "Why?"],
        [
            ["0/1 Knapsack", "Dynamic Programming", "O(n · W)", "Items indivisible; Greedy by v/w fails"],
            ["Fractional Knapsack", "Greedy (sort by v/w)", "O(n log n)", "Can take fractions of highest ratio"],
            ["LCS / Edit Distance", "Dynamic Programming", "O(m · n)", "Overlapping prefix subproblems"],
            ["Huffman Coding / MST", "Greedy (Min-Heap / DSU)", "O(E log V)", "Greedy-choice property holds"]
        ],
        ["dp[i][w] = max(dp[i-1][w], v_i + dp[i-1][w - w_i])", "LCS: dp[i][j] = 1 + dp[i-1][j-1]  (if match)", "Kruskal MST: O(E log E)"],
        "Problem: Solve 0/1 Knapsack with capacity W = 5 and 3 items: (w₁=2, v₁=12), (w₂=1, v₂=10), (w₃=3, v₃=20).\nStep 1 (Init): Row 0 (0 items) = [0, 0, 0, 0, 0, 0].\nStep 2 (Item 1: w=2, v=12): Row 1 = [0, 0, 12, 12, 12, 12].\nStep 3 (Item 2: w=1, v=10): Row 2 = [0, 10, 12, 22, 22, 22] (at w=3: 10+12=22).\nStep 4 (Item 3: w=3, v=20): Row 3 at w=4: max(22, 20+10)=30; at w=5: max(22, 20+12)=32.\nResult: Maximum value = 32 (Items 1 and 3, total weight 2 + 3 = 5).",
        "Git diff / DNA sequence alignment (LCS), lossless ZIP compression (Huffman), network fiber routing (MST), and compiler register allocation.",
        "Always check whether items can be split before applying Greedy to a Knapsack problem, and note that O(nW) for 0/1 Knapsack is pseudo-polynomial (exponential in bits of W)!"
    ),
    make_topic(
        "cse-sys-2", ["cse"], 3, "cse-sys",
        "DBMS Normalization (1NF–BCNF), B+ Trees & Concurrency Control (2PL)",
        "BCNF removes all partial and transitive functional-dependency anomalies. B+ Trees keep all data pointers in leaf nodes linked for fast range queries. Strict 2PL guarantees serializability.",
        "Poorly structured relational tables suffer from insertion, update, and deletion anomalies due to redundant data. Database Normalization systematically decomposes relations using Functional Dependencies (X → Y) through 1NF, 2NF, 3NF, and Boyce-Codd Normal Form (BCNF) to eliminate redundancy while preserving lossless joins.\n\nOn disk, DBMS engines index tables with B+ Trees to minimize slow disk I/O seeks, and enforce ACID Isolation across concurrent users using Strict Two-Phase Locking (2PL) and Write-Ahead Logging (WAL).",
        [
            "Normal Forms Hierarchy: 1NF (atomic values, no repeating groups) → 2NF (no partial dependency of non-prime attribute on part of a candidate key) → 3NF (no transitive dependency; for X→A, X is superkey OR A is prime) → BCNF (for every non-trivial X→A, X MUST be a superkey).",
            "Lossless Join Check: Decomposing R into R₁ and R₂ is lossless iff (R₁ ∩ R₂) → R₁ OR (R₁ ∩ R₂) → R₂.",
            "B+ Tree vs B-Tree: B+ Tree stores actual record pointers ONLY in leaf nodes (linked as a doubly-linked list), allowing internal nodes to hold more keys (higher fan-out, fewer disk reads) and O(log_B n + k) range scans.",
            "Conflict Serializability: A concurrent schedule is conflict-serializable iff its precedence graph (nodes = transactions, edges = conflicting Read-Write/Write-Write order) is acyclic.",
            "Strict Two-Phase Locking (2PL): Transactions acquire Shared (S) / Exclusive (X) locks in a Growing Phase and hold ALL exclusive locks until Commit/Abort (Shrinking Phase), preventing cascading aborts."
        ],
        ["Normal Form / Concept", "Formal Rule", "What It Eliminates"],
        [
            ["2NF", "No partial dependency on candidate key", "Redundancy in composite-key tables"],
            ["3NF", "X is superkey OR A is prime attribute", "Transitive dependencies; always dep-preserving"],
            ["BCNF", "X MUST be a superkey for all X → A", "All FD redundancy (may lose dep-preservation)"],
            ["Strict 2PL", "Hold X-locks until Commit", "Dirty reads, lost updates, cascading aborts"]
        ],
        ["Lossless: (R₁ ∩ R₂)⁺ ⊇ R₁  or  R₂", "B+ Tree Height ≈ ⌈log_p(N)⌉", "ACID: Atomicity, Consistency, Isolation, Durability"],
        "Problem: Given R(A, B, C, D) with FDs A → B, B → C, and Candidate Key = A (since A⁺ = ABCD). Check highest normal form.\nStep 1 (Check 2NF): Key is single-attribute A, so no partial dependencies exist → In 2NF.\nStep 2 (Check 3NF): B → C has non-superkey B on LHS and non-prime C on RHS → Transitive dependency A → B → C violates 3NF!\nStep 3 (Lossless 3NF/BCNF Decomposition): Split into R₁(A, B, D) [key A] and R₂(B, C) [key B]. Check lossless: R₁ ∩ R₂ = B, and B → C covers R₂ → Lossless & dependency-preserving BCNF!",
        "PostgreSQL/MySQL relational schema design, high-throughput banking ledgers, and e-commerce inventory transactions.",
        "Every BCNF relation is in 3NF, but not every 3NF is in BCNF; remember BCNF decomposition is always lossless, though not always dependency-preserving."
    ),
    make_topic(
        "cse-ml-2", ["cse"], 4, "cse-ml",
        "Backpropagation, Transformers (Self-Attention) & Distributed Consensus (Raft)",
        "Backprop applies chain rule ∂L/∂W layer-by-layer. Self-Attention computes Softmax(QKᵀ/√d_k)V in parallel. Raft elects a single leader via majority quorum.",
        "Modern AI systems rely on deep neural networks trained via Backpropagation—applying the multivariable chain rule backward from the loss function to update millions of weights—and the Transformer architecture, which replaced sequential RNNs with parallel Self-Attention so models can capture long-range context across entire documents.\n\nDeploying these models at global scale requires distributed clusters that agree on state despite machine crashes and network partitions, achieved through consensus protocols like Raft.",
        [
            "Backpropagation Chain Rule: At layer l, pre-activation z^(l) = W^(l) a^(l-1) + b^(l), activation a^(l) = σ(z^(l)). Error term δ^(l) = (W^(l+1)ᵀ δ^(l+1)) ⊙ σ'(z^(l)), and weight gradient ∂L/∂W^(l) = δ^(l) (a^(l-1))ᵀ.",
            "Vanishing Gradient & Fixes: Sigmoid derivative maxes at 0.25, shrinking gradients exponentially in deep nets. ReLU(z) = max(0, z) (derivative = 1 for z > 0) and ResNet skip connections (y = F(x) + x) solve this.",
            "Scaled Dot-Product Self-Attention: Inputs project to Query (Q), Key (K), Value (V). Attention(Q,K,V) = softmax((Q·Kᵀ) / √d_k) · V. Dividing by √d_k prevents softmax saturation for large d_k.",
            "Multi-Head Attention: Runs h parallel attention heads with different projections so the model attends to syntax, coreference, and semantics simultaneously.",
            "Raft Consensus: Divides time into Terms; nodes are Leader, Follower, or Candidate. A Leader wins if it gets > N/2 votes; log entries commit once replicated to a majority quorum."
        ],
        ["Component", "Formula / Mechanism", "Why It Matters"],
        [
            ["ReLU Activation", "max(0, x)", "Prevents vanishing gradient; fast computation"],
            ["Self-Attention", "softmax(QKᵀ / √d_k) V", "O(1) path length between any two tokens"],
            ["Adam Optimizer", "Momentum + RMSProp adaptive LR", "Fast convergence on sparse/noisy gradients"],
            ["Raft Quorum", "Majority ⌊N/2⌋ + 1 nodes", "Tolerates f failures with 2f + 1 servers"]
        ],
        ["Attention(Q,K,V) = softmax(Q Kᵀ / √d_k) V", "∂L/∂W^(l) = δ^(l) · (a^(l-1))ᵀ", "Quorum Size = ⌊N / 2⌋ + 1"],
        "Problem: A Raft distributed cluster has N = 5 nodes. (a) What is the minimum quorum size, and (b) how many simultaneous node crashes can it tolerate while still committing writes? Also compute attention score scaling for d_k = 64.\nStep 1 (Raft Quorum): Quorum = ⌊5 / 2⌋ + 1 = 3 nodes.\nStep 2 (Fault Tolerance): Can tolerate 5 - 3 = 2 simultaneous node crashes.\nStep 3 (Attention Scaling): √d_k = √64 = 8, so raw dot products Q·Kᵀ are divided by 8 before softmax.",
        "Large Language Models (LLMs), Kubernetes etcd cluster coordination (Raft), and distributed cloud databases (CockroachDB/TiKV).",
        "Never use Accuracy alone on imbalanced datasets (e.g., 99% negative fraud detection)—always report Precision, Recall, F1, or PR-AUC!"
    ),

    # ==================== EEE (2ND TOPIC EACH) ====================
    make_topic(
        "eee-pwr-2", ["eee"], 2, "eee-pwr",
        "DC Motors, Speed Control & Synchronous Generators (Alternators)",
        "DC motor back EMF E_b = (P Φ Z N)/(60 A); torque T ∝ Φ I_a. Alternator induced EMF E = 4.44 f Φ N k_w; frequency f = P N_s / 120.",
        "DC motors remain indispensable in robotics, traction, and precision servo drives because their torque and speed can be controlled smoothly and independently. When armature current I_a flows in the magnetic field Φ, Lorentz force generates torque T ∝ Φ·I_a, while rotation induces a Back EMF E_b opposing the applied voltage V = E_b + I_a R_a.\n\nMeanwhile, nearly 100% of grid electricity is generated by 3-phase Synchronous Generators (Alternators), whose rotor DC field rotates at exact synchronous speed N_s = 120f/P to lock onto the 50/60 Hz grid frequency.",
        [
            "DC Motor Voltage & Speed Equation: V = E_b + I_a R_a, where E_b = (P Φ Z N) / (60 A) = k Φ ω. Rearranging gives speed N ∝ (V - I_a R_a) / Φ.",
            "Three Speed Control Methods: (1) Flux Control (weaken Φ → N increases above base speed, constant power); (2) Armature Voltage Control (vary V → N varies below base speed, constant torque); (3) Armature Resistance Control (inefficient I²R loss).",
            "DC Motor Torque: T_a = (E_b I_a) / ω = k Φ I_a. In DC Series motors (Φ ∝ I_a), starting torque T ∝ I_a² (huge starting torque for trains/cranes, but dangerous overspeed at no-load!).",
            "Synchronous Generator EMF Equation: E_ph = 4.44 · f · Φ · T_ph · k_p · k_d, where pitch factor k_p = cos(α/2) and distribution factor k_d = sin(mβ/2) / [m sin(β/2)] suppress harmonics.",
            "Voltage Regulation & V-Curves: Alternator terminal voltage drops/rises with lagging/leading PF due to synchronous reactance X_s. Varying DC field excitation I_f traces V-curves of armature current I_a (minimum I_a at unity PF)."
        ],
        ["Machine Type", "Speed / Torque Law", "Key Operating Feature"],
        [
            ["DC Shunt Motor", "N nearly constant; T ∝ I_a", "Lathes, conveyors, fans"],
            ["DC Series Motor", "T ∝ I_a² (before saturation)", "Never start at no-load! Electric traction"],
            ["Alternator (Cylindrical)", "P = (E V / X_s) sin(δ)", "Max steady power at load angle δ = 90°"],
            ["Synchronous Condenser", "Over-excited sync motor (no load)", "Supplies reactive power (leading PF) to grid"]
        ],
        ["N ∝ (V - I_a R_a) / Φ", "E_ph = 4.44 f Φ T_ph k_p k_d", "P = (E_f V_t / X_s) sin(δ)"],
        "Problem: A 220 V DC shunt motor has R_a = 0.5 Ω and runs at 1000 rpm taking I_a = 20 A. If load torque stays constant (I_a = 20 A) and flux Φ is reduced by 20%, find the new speed.\nStep 1 (Initial Back EMF): E_b1 = 220 - (20 × 0.5) = 210 V.\nStep 2 (New Back EMF): Since I_a is unchanged and R_a = 0.5 Ω, E_b2 = 220 - (20 × 0.5) = 210 V.\nStep 3 (Speed Ratio): N₂ / N₁ = (E_b2 / E_b1) · (Φ₁ / Φ₂) = (210 / 210) × (1 / 0.8) = 1.25 → N₂ = 1.25 × 1000 = 1250 rpm.",
        "Thermal/hydro power plant alternators, EV regenerative drives, industrial rolling mills, and grid synchronous condensers.",
        "Never open the field circuit of a running DC shunt motor—as Φ → 0, speed N ∝ 1/Φ skyrockets to destructive mechanical failure!"
    ),
    make_topic(
        "eee-pe-2", ["eee"], 3, "eee-pe",
        "Single-Phase & Three-Phase PWM Inverters (SPWM & SVPWM)",
        "1-phase full-bridge inverter gives V_1,rms = (2√2/π)V_dc ≈ 0.9 V_dc. 3-phase 180° mode outputs 6-step line voltage; SPWM pushes harmonics to switching frequency f_s.",
        "An Inverter converts DC power (from solar panels, batteries, or DC links) into controllable-frequency, controllable-voltage AC power for motor drives and grid tie-ins. Simple square-wave inverters generate heavy 3rd, 5th, and 7th harmonics that overheat motors.\n\nTo produce clean sinusoidal AC, modern power electronics use Sinusoidal Pulse Width Modulation (SPWM)—comparing a 50 Hz sine reference against a high-frequency (e.g., 20 kHz) triangular carrier—or Space Vector PWM (SVPWM), which increases DC-bus utilization by 15.5%.",
        [
            "1-Phase Full-Bridge Square-Wave: Switches S₁,S₂ conduct for T/2 (+V_dc), S₃,S₄ for T/2 (-V_dc). Fourier expansion gives v_o(t) = Σ_{n=1,3,5...} (4 V_dc / nπ) sin(nωt), so fundamental RMS V₁ = 0.90 V_dc.",
            "Sinusoidal PWM (SPWM): Modulation index m_a = V_ref / V_tri (linear range 0 ≤ m_a ≤ 1). Fundamental peak V₁,peak = m_a · V_dc (1-phase) or m_a · V_dc / 2 (per-phase in 3-phase).",
            "Harmonic Elimination: SPWM shifts dominant harmonics to sidebands around carrier frequency f_s, easily filtered by a small LC filter.",
            "3-Phase 180° Conduction Mode: Each switch conducts 180°, three switches on at any instant. Line-to-line RMS V_LL = √(2/3) V_dc = 0.8165 V_dc; free of 3rd (triplen) harmonics!",
            "Space Vector PWM (SVPWM): Treats 3-phase voltages as a single rotating vector in α-β plane using 6 active + 2 zero vectors, achieving max line voltage V_LL,rms = V_dc / √2 = 0.707 V_dc (15.5% higher than SPWM's 0.612 V_dc)."
        ],
        ["Inverter Mode", "Fundamental Line/Output RMS", "Harmonic / Utilization Trait"],
        [
            ["1-Phase Full-Bridge Square", "V₁ = 0.90 V_dc", "High THD (~48.3%); needs heavy filter"],
            ["3-Phase 180° Square", "V_LL = 0.8165 V_dc", "Zero triplen harmonics (3n)"],
            ["3-Phase SPWM (m_a=1)", "V_LL = 0.612 V_dc", "Harmonics pushed to f_s ± 2f_1"],
            ["3-Phase SVPWM", "V_LL = 0.707 V_dc", "+15.5% DC bus utilization; EV standard"]
        ],
        ["V_1,rms (1φ Square) = (2√2 / π) V_dc", "V_LL (3φ SPWM) = (√3 / 2√2) m_a V_dc ≈ 0.612 m_a V_dc", "THD = √(V_rms² - V₁²) / V₁"],
        "Problem: A 3-phase SPWM inverter is fed by a V_dc = 600 V DC bus with modulation index m_a = 0.85. Find the fundamental RMS line-to-line output voltage V_LL1.\nStep 1 (Peak Phase Voltage): V_ph,peak = m_a · (V_dc / 2) = 0.85 × 300 = 255 V.\nStep 2 (RMS Phase Voltage): V_ph,rms = 255 / √2 = 180.31 V.\nStep 3 (RMS Line-to-Line Voltage): V_LL1 = √3 × 180.31 = 312.3 V (or directly 0.612 × 0.85 × 600 = 312.1 V).",
        "Tesla/EV traction motor inverters, rooftop solar grid-tie inverters, Variable Frequency Drives (VFDs), and UPS systems.",
        "Always insert a small hardware 'dead-time' (1–2 μs) between turning off the upper switch and turning on the lower switch in a bridge leg to prevent catastrophic DC-bus shoot-through!"
    ),
    make_topic(
        "eee-grid-2", ["eee"], 4, "eee-grid",
        "Symmetrical Components, Unsymmetrical Faults & Economic Load Dispatch",
        "Fortescue's theorem decomposes unbalanced 3-phase phasors into Positive (+), Negative (-), and Zero (0) sequences. Economic Dispatch equalizes incremental fuel costs λ = dC_i/dP_i.",
        "While balanced 3-phase faults are rare, 95% of real grid faults are unsymmetrical—most commonly a Single Line-to-Ground (L-G) fault caused by lightning or fallen tree branches. Analyzing unbalanced 3-phase networks directly is messy because phases couple asymmetrically. Charles Fortescue solved this by decomposing any unbalanced 3-phase set into three decoupled balanced sets: Positive, Negative, and Zero sequence networks.\n\nIn steady-state grid operation, Economic Load Dispatch (ELD) allocates total load demand across multiple generators to minimize total fuel cost per hour.",
        [
            "Fortescue Transformation Operator a = 1∠120° (-0.5 + j0.866): 1 + a + a² = 0. Sequence currents I_012 = (1/3) A⁻¹ I_abc.",
            "Zero-Sequence Path Rule: Zero-sequence current I₀ can flow to ground ONLY through a solidly/impedance-grounded Y-connection (blocked by Δ-windings and ungrounded Y!).",
            "Single Line-to-Ground (L-G) Fault: Sequence networks connect in SERIES: I_a1 = I_a2 = I_a0 = E_a / (Z₁ + Z₂ + Z₀ + 3Z_f), and total fault current I_f = 3 I_a0.",
            "Double Line-to-Ground (L-L-G) vs Line-to-Line (L-L): L-L connects Z₁ and Z₂ in series (I₀ = 0); L-L-G connects Z₁ in series with (Z₂ || Z₀).",
            "Economic Load Dispatch (Neglecting Losses): Minimize Σ C_i(P_i) subject to Σ P_i = P_D. Optimal condition: all running generators operate at equal Incremental Fuel Cost dC₁/dP₁ = dC₂/dP₂ = ... = λ ($/MWh)."
        ],
        ["Fault Type", "Sequence Network Connection", "Fault Current I_f"],
        [
            ["3-Phase Balanced (LLL)", "Positive sequence only", "E_a / Z₁"],
            ["Single Line-to-Ground (L-G)", "Z₁, Z₂, Z₀ in SERIES", "3 E_a / (Z₁ + Z₂ + Z₀ + 3Z_f)"],
            ["Line-to-Line (L-L)", "Z₁ and Z₂ in SERIES (I₀ = 0)", "√3 E_a / (Z₁ + Z₂)"],
            ["Double Line-to-Ground (L-L-G)", "Z₁ in series with (Z₂ || Z₀)", "3 I_a0"]
        ],
        ["I_f (L-G) = 3 E_a / (Z₁ + Z₂ + Z₀)", "dC₁/dP₁ = dC₂/dP₂ = λ", "1 + a + a² = 0  (a = 1∠120°)"],
        "Problem: Two generators have fuel costs C₁ = 0.05 P₁² + 20 P₁ + 100 and C₂ = 0.10 P₂² + 15 P₂ + 150 ($/hr) supplying total load P_D = 125 MW. Find optimal dispatch P₁, P₂.\nStep 1 (Incremental Costs): dC₁/dP₁ = 0.10 P₁ + 20 = λ; dC₂/dP₂ = 0.20 P₂ + 15 = λ.\nStep 2 (Equate & Substitute P₂ = 125 - P₁): 0.10 P₁ + 20 = 0.20(125 - P₁) + 15 = 40 - 0.20 P₁.\nStep 3 (Solve): 0.30 P₁ = 20 → P₁ = 66.67 MW, P₂ = 125 - 66.67 = 58.33 MW (at λ = $26.67/MWh).",
        "National Load Dispatch Centers (NLDC), distance & differential substation relays, and power-grid fault-level studies.",
        "Note that an L-G fault current can EXCEED a 3-phase fault current near a solidly grounded generator-transformer if Z₀ < Z₁!"
    ),

    # ==================== MECH (2ND TOPIC EACH) ====================
    make_topic(
        "mech-th-2", ["mech"], 2, "mech-thermo",
        "Otto, Diesel & Rankine Power Cycles + Bernoulli Fluid Equation",
        "Otto efficiency η = 1 - 1/r^(γ-1). Rankine cycle uses boiler, turbine, condenser, and pump. Bernoulli conserves pressure + kinetic + potential head along streamlines.",
        "Thermodynamic power cycles convert thermal energy from fuel or steam into continuous mechanical shaft work. Petrol (spark-ignition) engines are modeled by the Otto cycle (constant-volume heat addition), heavy-duty truck/ship engines by the Diesel cycle (constant-pressure heat addition), and coal/nuclear steam power plants by the Rankine cycle.\n\nIn fluid transport, Bernoulli's equation relates pressure drop, velocity increase, and elevation change along a steady, incompressible, frictionless streamline—explaining Venturi flowmeters, Pitot tubes, and pump head requirements.",
        [
            "Otto Cycle Air-Standard Efficiency: η_Otto = 1 - 1 / r^(γ - 1), where compression ratio r = V₁/V₂ and γ = C_p/C_v ≈ 1.4 for air. Higher r boosts efficiency (limited by fuel knocking).",
            "Diesel Cycle Efficiency: η_Diesel = 1 - [1 / r^(γ - 1)] · [(ρ^γ - 1) / (γ(ρ - 1))], where cut-off ratio ρ = V₃/V₂ > 1. For the same r, η_Otto > η_Diesel, but Diesel runs at higher r (16–22 vs 8–11).",
            "Rankine Cycle (4 Devices): Pump (1→2, isentropic compression), Boiler (2→3, constant-P heat addition), Turbine (3→4, isentropic expansion), Condenser (4→1, constant-P heat rejection). η = (W_t - W_p) / Q_in.",
            "Bernoulli's Energy Equation: P/(ρg) + v²/(2g) + z = Total Head H = constant (pressure head + velocity head + datum head).",
            "Continuity Equation (Incompressible): A₁ v₁ = A₂ v₂ = Q (volumetric flow rate m³/s)."
        ],
        ["Cycle / Equation", "Formula", "Key Engineering Fact"],
        [
            ["Otto Cycle", "η = 1 - 1 / r^(γ - 1)", "Petrol SI engines (r ≈ 9–11)"],
            ["Diesel Cycle", "Cut-off ratio ρ = V₃ / V₂", "CI engines (r ≈ 16–22; no spark plug)"],
            ["Rankine Cycle", "η = (h₃ - h₄ - W_p) / (h₃ - h₂)", "Steam power plants; superheating boosts η"],
            ["Bernoulli + Continuity", "P₁/ρg + v₁²/2g + z₁ = P₂/ρg + v₂²/2g + z₂", "Narrow throat → higher v → lower pressure P"]
        ],
        ["η_Otto = 1 - r^{1 - γ}", "P/(ρg) + v²/(2g) + z = const", "Q = A₁ v₁ = A₂ v₂"],
        "Problem: An air-standard Otto cycle has compression ratio r = 8 and γ = 1.4. Find (a) thermal efficiency η, and (b) for water flowing in a horizontal pipe (z₁ = z₂) narrowing from v₁ = 2 m/s at P₁ = 200 kPa to v₂ = 6 m/s (ρ = 1000 kg/m³), find P₂.\nStep 1 (Otto Efficiency): η = 1 - 1 / 8^(0.4) = 1 - 1 / 2.297 = 1 - 0.435 = 56.5%.\nStep 2 (Bernoulli): P₂ = P₁ + 0.5 ρ (v₁² - v₂²) = 200,000 + 0.5(1000)(4 - 36) = 200,000 - 16,000 = 184 kPa.",
        "Internal combustion automotive engines, thermal power stations, Venturi carburetors, and aircraft airspeed Pitot tubes.",
        "Always check whether a pipe is horizontal (z₁ = z₂) before dropping potential head, and never apply Otto/Diesel air-standard formulas with γ = 1.4 to steam!"
    ),
    make_topic(
        "mech-som-2", ["mech"], 3, "mech-som",
        "Theory of Machines: Gears, Flywheels & Mechanical Vibrations",
        "Gear module m = D/T; velocity ratio ω₁/ω₂ = T₂/T₁. Flywheel energy ΔE = I ω² C_s. Undamped natural frequency ω_n = √(k/m).",
        "While Strength of Materials ensures parts do not break, Theory of Machines (TOM) analyzes kinematics and dynamics of moving mechanisms—transmitting torque smoothly with involute gears, smoothing engine torque pulses with heavy flywheels, and preventing catastrophic resonance in vibrating structures.\n\nUnderstanding natural frequency ω_n = √(k/m) and damping ratio ζ is vital for designing automotive suspensions, turbine shafts, and earthquake-resistant machinery.",
        [
            "Law of Gearing & Involute Profile: Common normal at tooth contact must pass through a fixed Pitch Point for constant angular velocity ratio. Module m = D / T (mm); center distance C = m(T₁ + T₂)/2.",
            "Flywheel Energy Fluctuation: Flywheel stores kinetic energy E = ½ I ω². Max fluctuation ΔE = I ω² C_s, where Coefficient of Fluctuation of Speed C_s = (ω_max - ω_min) / ω_mean.",
            "Single-DOF Free Vibration: m x'' + c x' + k x = 0. Natural frequency ω_n = √(k/m) rad/s; critical damping c_c = 2√(km); damping ratio ζ = c / c_c.",
            "Damped Frequency: For underdamped systems (ζ < 1), ω_d = ω_n √(1 - ζ²). Logarithmic decrement δ = ln(x₁ / x₂) = 2πζ / √(1 - ζ²).",
            "Forced Vibration & Resonance: Magnification factor MF = 1 / √((1 - r²)² + (2ζr)²), where r = ω/ω_n. At r = 1, amplitude peaks sharply—run rotating machines well away from ω_n!"
        ],
        ["Component / System", "Governing Formula", "Design Rule"],
        [
            ["Involute Spur Gear", "m = D / T;  ω₁/ω₂ = T₂/T₁", "Min teeth to avoid interference (20°): 18"],
            ["Flywheel", "ΔE = I ω² C_s", "Absorbs cyclic torque spikes in IC engines"],
            ["Undamped Vibration", "ω_n = √(k / m) = √(g / δ_st)", "Static deflection δ_st gives ω_n directly"],
            ["Isolation Transmissibility", "T_R < 1 iff ω / ω_n > √2", "Soft springs (low ω_n) isolate vibrations"]
        ],
        ["C = m (T₁ + T₂) / 2", "ΔE = I ω² C_s", "ω_n = √(k / m),   ζ = c / (2√(km))"],
        "Problem: A 20 kg machine mounted on springs of total stiffness k = 5000 N/m has damper c = 100 N·s/m. Find (a) ω_n, (b) damping ratio ζ, and (c) damped frequency f_d.\nStep 1 (Natural Frequency): ω_n = √(5000 / 20) = √250 = 15.81 rad/s (f_n = 15.81 / 2π = 2.52 Hz).\nStep 2 (Damping Ratio): c_c = 2√(5000 × 20) = 2 × 316.23 = 632.46 N·s/m. ζ = 100 / 632.46 = 0.158 (underdamped).\nStep 3 (Damped Frequency): ω_d = 15.81 × √(1 - 0.158²) = 15.61 rad/s → f_d = 2.48 Hz.",
        "Automotive gearboxes, punch-press flywheels, vehicle shock absorbers, and high-speed turbine rotor balancing.",
        "For effective vibration isolation on a factory floor, the operating frequency ratio ω/ω_n MUST exceed √2 (1.414)—otherwise the springs actually amplify the force!"
    ),
    make_topic(
        "mech-mfg-2", ["mech"], 4, "mech-mfg",
        "Metal Cutting (Merchant Circle), CNC G-Code & Inventory EOQ",
        "Merchant shear angle: 2φ + β - α = 90°. CNC uses G00/G01/G02/G03 interpolation. EOQ = √(2 D S / H) minimizes total ordering + holding cost.",
        "Modern manufacturing integrates metal-cutting physics, automated CNC machining, and lean industrial supply chains. In orthogonal metal cutting, Ernst & Merchant's theory predicts the shear-plane angle φ that minimizes cutting energy, directly determining tool forces, chip thickness ratio r_c = t / t_c, and surface finish.\n\nOn the shop floor, CNC machines execute standardized G-code toolpaths, while production engineers optimize raw-material inventory using the Economic Order Quantity (EOQ) model.",
        [
            "Chip Thickness Ratio & Shear Angle: r_c = t / t_c = sin(φ) / cos(φ - α) < 1, where t = uncut chip thickness, t_c = cut chip thickness, α = rake angle, φ = shear angle.",
            "Merchant's Minimum-Energy Relation: 2φ + β - α = 90°, where β = arctan(μ) is the friction angle on the tool rake face.",
            "Taylor's Tool Life Equation: V · T^n = C, where V = cutting speed (m/min), T = tool life (min), n ≈ 0.1–0.5 (HSS ~0.12, Carbide ~0.25, Ceramic ~0.5).",
            "CNC Programming Basics: G00 (rapid move), G01 (linear feed), G02/G03 (CW/CCW circular arc), G90/G91 (absolute/incremental), M03 (spindle CW), M06 (tool change).",
            "Economic Order Quantity (EOQ): Total cost = (D/Q)S + (Q/2)H. Setting derivative d(TC)/dQ = 0 gives Q* = √(2 D S / H) where ordering cost equals holding cost."
        ],
        ["Topic / Model", "Formula / Code", "Engineering Impact"],
        [
            ["Merchant's Theory", "2φ + β - α = 90°", "Higher rake α increases φ → lower cutting force"],
            ["Taylor Tool Life", "V · T^n = C", "Doubling speed V cuts tool life T drastically"],
            ["CNC Interpolation", "G01 (linear), G02/G03 (arc)", "Precise ±0.005 mm multi-axis contour"],
            ["EOQ Inventory", "Q* = √(2 D S / H)", "Minimizes total annual inventory cost"]
        ],
        ["tan(φ) = (r_c cos α) / (1 - r_c sin α)", "V · T^n = C", "EOQ = √(2 D S / H)"],
        "Problem: In a turning operation with carbide tool (n = 0.25), cutting at V₁ = 100 m/min gives tool life T₁ = 16 min. What speed V₂ gives T₂ = 81 min? Also find EOQ for D = 10,000 units/yr, ordering cost S = $50, holding cost H = $4/unit/yr.\nStep 1 (Taylor Tool Life): V₁ T₁^0.25 = V₂ T₂^0.25 → 100 × 16^0.25 = V₂ × 81^0.25 → 100 × 2 = V₂ × 3 → V₂ = 66.67 m/min.\nStep 2 (EOQ): Q* = √(2 × 10,000 × 50 / 4) = √250,000 = 500 units per order.",
        "Aerospace 5-axis CNC turbine blade milling, automotive die manufacturing, and Toyota Just-In-Time (JIT) factory logistics.",
        "Uncut chip thickness t is ALWAYS smaller than cut chip thickness t_c, so chip ratio r_c = t/t_c is always < 1 (its inverse 1/r_c is the chip reduction coefficient)."
    ),

    # ==================== CIVIL (2ND TOPIC EACH) ====================
    make_topic(
        "civ-str-2", ["civil"], 2, "civ-struct",
        "Shear Force, Bending Moment Diagrams (SFD/BMD) & Beam Deflection",
        "dV/dx = -w(x) and dM/dx = V(x). Max bending moment occurs where shear force V = 0. Macaulay's method integrates EI y'' = M(x) across point loads.",
        "Before sizing steel I-beams or reinforced concrete girders, structural engineers must map how internal Shear Force V(x) and Bending Moment M(x) vary along a beam's span. These diagrams immediately pinpoint critical cross-sections where bending tension or vertical shear could cause failure.\n\nEqually important is serviceability: a beam may be strong enough not to break yet sag too much, cracking plaster ceilings. Beam deflection is governed by Euler-Bernoulli's differential equation EI (d²y/dx²) = M(x).",
        [
            "Differential Equilibrium Relations: Load intensity w(x), Shear V(x), Bending Moment M(x) obey dV/dx = -w(x) and dM/dx = V(x).",
            "SFD/BMD Shape Rules: Zero distributed load → constant V, linear M; Uniformly Distributed Load (UDL w) → linear V, parabolic M; Point load P causes a sudden jump P in SFD and a kink in BMD.",
            "Standard Max Moments & Deflections (Simply Supported Span L): Central point load P → M_max = PL/4, δ_max = PL³/(48EI). Full UDL w → M_max = wL²/8, δ_max = 5wL⁴/(384EI).",
            "Cantilever Span L: Tip load P → M_max = PL (at fixed support), δ_max = PL³/(3EI). Full UDL w → M_max = wL²/2, δ_max = wL⁴/(8EI).",
            "Point of Contraflexure: Cross-section where Bending Moment M(x) changes sign (M = 0), typical in overhanging and continuous beams."
        ],
        ["Beam & Load", "Max Moment M_max", "Max Deflection δ_max"],
        [
            ["SS Beam, Central Load P", "P L / 4 (at midspan)", "P L³ / (48 E I)"],
            ["SS Beam, Full UDL w", "w L² / 8 (at midspan)", "5 w L⁴ / (384 E I)"],
            ["Cantilever, Tip Load P", "P L (at fixed end)", "P L³ / (3 E I)"],
            ["Cantilever, Full UDL w", "w L² / 2 (at fixed end)", "w L⁴ / (8 E I)"]
        ],
        ["dM / dx = V(x),   dV / dx = -w(x)", "E I (d²y / dx²) = M(x)", "δ_max (SS UDL) = 5 w L⁴ / (384 E I)"],
        "Problem: A simply supported beam of span L = 6 m carries a UDL w = 10 kN/m over its entire length, with EI = 20,000 kN·m². Find (a) support reactions, (b) M_max, and (c) midspan deflection δ_max.\nStep 1 (Reactions): By symmetry, R_A = R_B = wL/2 = (10 × 6)/2 = 30 kN.\nStep 2 (Max Bending Moment): Shear crosses zero at midspan x = 3 m → M_max = wL²/8 = (10 × 6²)/8 = 45 kN·m.\nStep 3 (Midspan Deflection): δ_max = 5 w L⁴ / (384 EI) = (5 × 10 × 6⁴) / (384 × 20,000) = 64,800 / 7,680,000 = 0.00844 m = 8.44 mm.",
        "Steel roof purlins, highway bridge box girders, floor joists, and cantilevered balconies.",
        "Always check units in deflection formulas! Convert kN and m consistently (or N and mm) so EI and wL⁴ share identical force and length units."
    ),
    make_topic(
        "civ-geo-2", ["civil"], 3, "civ-geo",
        "Terzaghi Consolidation, Shear Strength (Mohr-Coulomb) & Bearing Capacity",
        "Mohr-Coulomb: τ_f = c' + σ' tan(φ'). Terzaghi 1D consolidation time t ∝ H_d² / c_v. Bearing capacity q_u = c N_c + q N_q + 0.5 γ B N_γ.",
        "A building foundation can fail in two distinct ways: sudden Shear Failure of the soil beneath the footing, or excessive long-term Consolidation Settlement as pore water slowly squeezes out of saturated clay over years. Karl Terzaghi's 1D Consolidation Theory predicts both the final settlement ΔH and how many years it will take.\n\nMeanwhile, the Mohr-Coulomb failure envelope defines soil shear strength in terms of cohesion c' and internal friction angle φ', feeding directly into Terzaghi's Bearing Capacity equation for shallow foundations.",
        [
            "Mohr-Coulomb Failure Criterion: Shear strength τ_f = c' + σ' tan(φ'). Clean sands have c' = 0 (purely frictional); soft saturated clays under undrained loading have φ_u = 0 (τ_f = c_u).",
            "1D Consolidation Settlement: ΔH = [C_c · H₀ / (1 + e₀)] · log₁₀((σ₀' + Δσ') / σ₀') for normally consolidated clay.",
            "Time Rate of Consolidation: Dimensionless time factor T_v = (c_v · t) / H_d², where H_d is max drainage path (H/2 for double drainage, H for single drainage). At U = 50% consolidation, T_v = 0.197; at U = 90%, T_v = 0.848.",
            "Terzaghi Ultimate Bearing Capacity (Strip Footing): q_u = c N_c + γ D_f N_q + 0.5 γ B N_γ. Safe bearing capacity q_safe = q_u / FOS (typical FOS = 2.5 to 3.0)."
        ],
        ["Soil Parameter / Equation", "Formula", "Physical Significance"],
        [
            ["Mohr-Coulomb", "τ_f = c' + σ' tan(φ')", "Shear strength increases with normal stress"],
            ["Time Factor T_v", "c_v · t / H_d²", "Double drainage (H/2) consolidates 4× faster!"],
            ["T_v at U ≤ 60%", "(π/4) · (U / 100)²", "U = 50% → T_v = 0.196"],
            ["Safe Bearing Capacity", "q_u / FOS", "Prevents shear collapse under footings"]
        ],
        ["τ_f = c' + σ' tan(φ')", "T_v = c_v t / H_d²", "ΔH = [C_c H₀ / (1 + e₀)] log₁₀((σ₀' + Δσ') / σ₀')"],
        "Problem: A 4 m thick saturated clay layer with double drainage (top and bottom sand layers) reaches 50% consolidation in 2 years. How long will an 8 m thick layer of the SAME clay with single drainage take to reach 50% consolidation?\nStep 1 (Drainage Paths): Case 1 (double drainage): H_d1 = 4 / 2 = 2 m. Case 2 (single drainage): H_d2 = 8 m.\nStep 2 (Ratio Using Constant T_v & c_v): Since U = 50% in both, T_v is identical → t₂ / t₁ = (H_d2 / H_d1)² = (8 / 2)² = 16.\nStep 3 (Result): t₂ = 16 × 2 = 32 years!",
        "Skyscraper mat foundations, bridge pier caissons, airport runway embankments over soft clay, and retaining wall stability.",
        "Always check whether clay has Single Drainage (impervious rock at bottom, H_d = H) or Double Drainage (sand top & bottom, H_d = H/2)—missing that factor of 2 changes consolidation time by 4×!"
    ),
    make_topic(
        "civ-rcc-2", ["civil"], 4, "civ-rcc",
        "Shear Design of RCC Beams, Columns & Geometric Highway Design",
        "RCC stirrups carry excess shear V_us = V_u - τ_c bd. Highway Stopping Sight Distance SSD = v·t_r + v²/(2gf). Superelevation e + f = V²/(127 R).",
        "In Reinforced Concrete (RCC) beams, diagonal tension cracks near supports can cause sudden brittle shear failure unless vertical steel stirrups bridge the cracks whenever factored shear V_u exceeds concrete's shear capacity τ_c bd. Similarly, axially loaded RCC columns require longitudinal steel (0.8%–6%) plus lateral ties to prevent buckling.\n\nIn Transportation Engineering, safe highway alignment balances Stopping Sight Distance (SSD) with horizontal curve Superelevation (banking the outer edge of the road) to counter centrifugal force.",
        [
            "RCC Shear Design (IS 456 Limit State): Nominal shear stress τ_v = V_u / (b d). If τ_v > τ_c (from % steel p_t = 100 A_st / bd) and ≤ τ_c,max, design stirrups for V_us = V_u - τ_c b d.",
            "Stirrup Spacing: S_v = (0.87 f_y A_sv d) / V_us, capped at min(0.75 d, 300 mm).",
            "Axially Loaded Short Column: Ultimate load P_u = 0.4 f_ck A_c + 0.67 f_y A_sc.",
            "Highway Stopping Sight Distance (SSD): SSD = Lag Distance (v · t_r) + Braking Distance (v² / (2 g f)), where t_r ≈ 2.5 s reaction time and f ≈ 0.35–0.40 longitudinal friction.",
            "Horizontal Curve Superelevation: e + f_lat = V² / (127 R), where V is in km/h, R in meters, max e = 0.07 (7% plains), lateral friction f_lat = 0.15."
        ],
        ["Design Element", "Formula", "Code Limit / Safety Rule"],
        [
            ["RCC Stirrup Spacing", "S_v = 0.87 f_y A_sv d / V_us", "Max S_v ≤ min(0.75 d, 300 mm)"],
            ["Short RCC Column", "P_u = 0.4 f_ck A_c + 0.67 f_y A_sc", "Longitudinal steel 0.8% to 6%"],
            ["Stopping Sight Dist.", "0.278 V t_r + V² / (254 f)", "V in km/h, t_r = 2.5 s"],
            ["Superelevation", "e + f = V² / (127 R)", "Max e = 0.07 (7%), f = 0.15"]
        ],
        ["V_us = V_u - τ_c b d", "SSD = 0.278 V t_r + V² / (254 f)", "e + f = V² / (127 R)"],
        "Problem: A highway with design speed V = 80 km/h has a horizontal curve of radius R = 250 m. Find the required superelevation e assuming lateral friction f = 0.15, and compute SSD for t_r = 2.5 s, longitudinal f_L = 0.35.\nStep 1 (Superelevation): e + 0.15 = 80² / (127 × 250) = 6400 / 31,750 = 0.2016 → e = 0.2016 - 0.15 = 0.0516 (5.16% ≤ 7% max, OK!).\nStep 2 (SSD): Lag = 0.278 × 80 × 2.5 = 55.6 m. Braking = 80² / (254 × 0.35) = 6400 / 88.9 = 71.99 m. Total SSD = 55.6 + 71.99 = 127.6 m.",
        "Expressway curve banking, metro viaduct RCC piers, building shear walls, and urban intersection sight-triangle audits.",
        "In Superelevation design, if calculated e > 0.07 (7%), clamp e = 0.07 and check f = V²/(127R) - 0.07; if f > 0.15, you MUST reduce the posted speed limit!"
    ),
]

EXTRA_MCQS = [
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-phys", "q": "For a step-index fiber with n1 = 1.50 and n2 = 1.48, what is its Numerical Aperture?", "options": ["0.02", "0.244", "0.141", "0.35"], "ans": 1, "exp": "NA = √(1.50² - 1.48²) = √(2.25 - 2.1904) = √0.0596 ≈ 0.244."},
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-beee", "q": "A series RLC circuit has R = 10 Ω, X_L = 50 Ω, X_C = 50 Ω. Its power factor is:", "options": ["0 lagging", "0.5 leading", "1.0 (Unity)", "0.707 lagging"], "ans": 2, "exp": "At X_L = X_C (resonance), Z = R, phase φ = 0°, so PF = cos(0°) = 1.0."},
    {"branches": ["ece"], "subject": "digital", "q": "Minimum number of flip-flops required to build a Mod-10 (decade) counter?", "options": ["3", "4", "5", "10"], "ans": 1, "exp": "2³ = 8 < 10 ≤ 2⁴ = 16, so 4 flip-flops are required."},
    {"branches": ["ece"], "subject": "analog", "q": "If negative feedback with loop gain Aβ = 9 is applied to an amplifier of bandwidth 100 kHz, new bandwidth is:", "options": ["10 kHz", "900 kHz", "1 MHz", "100 kHz"], "ans": 2, "exp": "Bandwidth increases by (1 + Aβ) = 10 → 100 kHz × 10 = 1 MHz."},
    {"branches": ["ece"], "subject": "dsp", "q": "Which filter guarantees unconditional BIBO stability and exact linear phase?", "options": ["Butterworth IIR", "Chebyshev IIR", "Symmetric FIR", "Elliptic IIR"], "ans": 2, "exp": "Symmetric FIR filters have all poles at z = 0 (always stable) and exact linear phase."},
    {"branches": ["ece"], "subject": "vlsi", "q": "If a chip suffers a Hold Time violation, what should the designer do?", "options": ["Lower clock frequency", "Insert delay buffers in data path", "Increase V_DD", "Use a faster flip-flop"], "ans": 1, "exp": "Hold time is independent of clock period T_clk; inserting buffers slows the fast data path."},
    {"branches": ["ece"], "subject": "antenna", "q": "To double the maximum detection range R_max of a radar, transmit power P_t must be multiplied by:", "options": ["2×", "4×", "8×", "16×"], "ans": 3, "exp": "Since P_r ∝ 1/R⁴, doubling R_max requires 2⁴ = 16× transmit power."},
    {"branches": ["cse"], "subject": "cse-dsa", "q": "Which algorithm fails on 0/1 Knapsack but is optimal for Fractional Knapsack?", "options": ["Dynamic Programming", "Greedy by Value/Weight", "Backtracking", "Branch & Bound"], "ans": 1, "exp": "Greedy by v/w works for Fractional Knapsack in O(n log n), but fails when items cannot be split."},
    {"branches": ["eee"], "subject": "eee-pe", "q": "Compared to SPWM, Space Vector PWM (SVPWM) increases DC-bus voltage utilization by:", "options": ["5%", "15.5%", "33%", "50%"], "ans": 1, "exp": "SVPWM achieves 0.707 V_dc vs SPWM's 0.612 V_dc, a 15.5% boost."},
    {"branches": ["mech"], "subject": "mech-thermo", "q": "For an air-standard Otto cycle with compression ratio r = 8 and γ = 1.4, thermal efficiency is:", "options": ["43.5%", "56.5%", "64.2%", "75.0%"], "ans": 1, "exp": "η = 1 - 1/8^0.4 = 1 - 0.435 = 56.5%."},
    {"branches": ["civil"], "subject": "civ-geo", "q": "Doubling clay thickness H with single drainage (vs double drainage) increases 50% consolidation time by:", "options": ["2×", "4×", "8×", "16×"], "ans": 3, "exp": "Drainage path H_d increases 4×, and t ∝ H_d² → 16×."}
]

MORE_MCQS = [
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-cprog", "q": "Which function allocates heap memory and initializes all bytes to zero?", "options": ["malloc()", "calloc()", "realloc()", "alloca()"], "ans": 1, "exp": "calloc(n, size) allocates n blocks and zero-initializes every byte."},
    {"branches": ["ece"], "subject": "prob", "q": "For a Wide-Sense Stationary (WSS) process, the Power Spectral Density S_X(f) is the Fourier Transform of:", "options": ["Mean μ_X", "Variance σ²", "Autocorrelation R_X(τ)", "PDF f_X(x)"], "ans": 2, "exp": "By the Wiener-Khinchin theorem, S_X(f) = FT{R_X(τ)}."},
    {"branches": ["ece"], "subject": "micro", "q": "In 8051, which crystal frequency gives 0% baud rate error at 9600 bps?", "options": ["12.000 MHz", "11.0592 MHz", "16.000 MHz", "8.000 MHz"], "ans": 1, "exp": "11.0592 MHz divides cleanly by 12×32×9600 (TH1 = 0xFD)."},
    {"branches": ["ece"], "subject": "optical", "q": "Which optical amplifier boosts 1550 nm WDM channels directly in glass without O-E-O conversion?", "options": ["PIN Photodiode", "EDFA", "Avalanche Photodiode", "Mach-Zehnder Modulator"], "ans": 1, "exp": "Erbium-Doped Fiber Amplifier (EDFA) amplifies 1530–1565 nm C-band signals all-optically."},
    {"branches": ["ece"], "subject": "embedded", "q": "Which serial bus is 2-wire open-drain with 7-bit addressing and requires external pull-up resistors?", "options": ["SPI", "UART", "I2C", "CAN"], "ans": 2, "exp": "I2C uses SDA and SCL open-drain lines with pull-ups and 7-bit/10-bit addressing."},
    {"branches": ["ece"], "subject": "wireless", "q": "In a hexagonal cellular system with shift parameters i = 2, j = 1, cluster size N is:", "options": ["4", "7", "9", "12"], "ans": 1, "exp": "N = i² + ij + j² = 4 + 2 + 1 = 7 cells."},
    {"branches": ["ece"], "subject": "control", "q": "If Phase Margin (PM) of a minimum-phase open-loop system is negative, the closed-loop system is:", "options": ["Overdamped", "Critically damped", "Unstable", "Type 2"], "ans": 2, "exp": "Closed-loop stability requires both GM > 0 dB and PM > 0°."},
    {"branches": ["ece"], "subject": "comms", "q": "With Gray coding, how does QPSK BER vs E_b/N_0 compare to BPSK?", "options": ["3 dB worse", "3 dB better", "Identical BER", "6 dB worse"], "ans": 2, "exp": "QPSK transmits two orthogonal BPSK streams (I and Q), giving identical BER vs E_b/N_0 at 2× spectral efficiency."},
    {"branches": ["ece"], "subject": "em", "q": "In free space, the intrinsic impedance η₀ = √(μ₀/ε₀) is approximately:", "options": ["50 Ω", "75 Ω", "377 Ω", "120 Ω"], "ans": 2, "exp": "η₀ = 120π ≈ 377 Ω."},
    {"branches": ["ece"], "subject": "antenna", "q": "What is the dominant mode (lowest cutoff frequency) in a rectangular waveguide with a > b?", "options": ["TEM", "TE₁₀", "TM₁₁", "TE₀₁"], "ans": 1, "exp": "TEM cannot exist in a hollow single-conductor waveguide; TE₁₀ has f_c = c/(2a)."},
    {"branches": ["cse"], "subject": "cse-sys", "q": "Which page replacement algorithm NEVER suffers from Belady's Anomaly?", "options": ["FIFO", "LRU (Least Recently Used)", "Random", "MRU"], "ans": 1, "exp": "LRU is a stack algorithm, so increasing frames never increases page faults."},
    {"branches": ["cse"], "subject": "cse-sys", "q": "In DBMS, a relation is in BCNF if for every non-trivial functional dependency X → A:", "options": ["A is prime", "X is a superkey", "No partial dependency", "X is a foreign key"], "ans": 1, "exp": "BCNF strictly requires the determinant X to be a superkey."},
    {"branches": ["cse"], "subject": "cse-ml", "q": "In Transformer Self-Attention, dot products QKᵀ are divided by √d_k to:", "options": ["Reduce memory", "Prevent softmax gradient saturation", "Make attention causal", "Normalize batch size"], "ans": 1, "exp": "Scaling by √d_k keeps variance at 1 so softmax does not saturate into tiny gradients."},
    {"branches": ["cse"], "subject": "cse-ml", "q": "A Raft consensus cluster of 5 nodes can tolerate how many simultaneous node crashes?", "options": ["1", "2", "3", "4"], "ans": 1, "exp": "Quorum is ⌊5/2⌋ + 1 = 3, so 5 - 3 = 2 failures can be tolerated."},
    {"branches": ["eee"], "subject": "eee-pwr", "q": "Why must you NEVER open the field circuit of a running DC shunt motor?", "options": ["Torque drops to zero", "Speed skyrockets dangerously", "Armature shorts out", "Back EMF doubles"], "ans": 1, "exp": "Since N ∝ 1/Φ, losing field flux Φ causes runaway overspeed."},
    {"branches": ["eee"], "subject": "eee-pwr", "q": "A 4-pole, 50 Hz induction motor runs at 1440 rpm. What is its slip?", "options": ["2%", "4%", "5%", "6%"], "ans": 1, "exp": "N_s = 120×50/4 = 1500 rpm; s = (1500-1440)/1500 = 4%."},
    {"branches": ["eee"], "subject": "eee-grid", "q": "At a PV (Generator) bus in load-flow analysis, which two quantities are specified?", "options": ["P and Q", "P and |V|", "|V| and δ", "Q and δ"], "ans": 1, "exp": "Generator buses specify active power P and voltage magnitude |V|."},
    {"branches": ["eee"], "subject": "eee-grid", "q": "Which fault connects Positive, Negative, and Zero sequence networks in series?", "options": ["3-Phase Balanced", "Line-to-Line", "Single Line-to-Ground (L-G)", "Double Line-to-Ground"], "ans": 2, "exp": "In an L-G fault, I_a1 = I_a2 = I_a0, meaning the three sequence networks are in series."},
    {"branches": ["mech"], "subject": "mech-som", "q": "For effective vibration isolation (transmissibility < 1), frequency ratio ω/ω_n must exceed:", "options": ["0.5", "1.0", "√2 (1.414)", "2.0"], "ans": 2, "exp": "Transmissibility T_R < 1 occurs only when ω/ω_n > √2."},
    {"branches": ["mech"], "subject": "mech-som", "q": "On Mohr's Circle, a physical plane rotation of angle θ corresponds to:", "options": ["θ/2", "θ", "2θ", "4θ"], "ans": 2, "exp": "Mohr's circle doubles all physical angles (θ → 2θ)."},
    {"branches": ["mech"], "subject": "mech-mfg", "q": "In Taylor's tool life equation V·T^n = C, cutting speed V is doubled. Tool life T:", "options": ["Halves", "Drops by 2^(1/n)", "Doubles", "Stays constant"], "ans": 1, "exp": "T₂ = T₁ · (V₁/V₂)^(1/n), which drops sharply since n < 1."},
    {"branches": ["civil"], "subject": "civ-struct", "q": "Maximum bending moment in a simply supported beam of span L carrying full UDL w is:", "options": ["wL² / 4", "wL² / 8", "wL² / 12", "wL / 2"], "ans": 1, "exp": "At midspan where shear V = 0, M_max = wL² / 8."},
    {"branches": ["civil"], "subject": "civ-rcc", "q": "In IS 456 Limit State Design, partial safety factors for concrete and steel are respectively:", "options": ["1.15 and 1.5", "1.5 and 1.15", "2.0 and 1.5", "1.5 and 1.5"], "ans": 1, "exp": "Concrete = 1.5 (more variability), Steel = 1.15."},
    {"branches": ["civil"], "subject": "civ-rcc", "q": "Maximum permissible design superelevation e on plain/rolling highways is:", "options": ["4%", "7%", "10%", "12%"], "ans": 1, "exp": "IRC limits max superelevation to e = 0.07 (7%) on plain terrain."}
]
EXTRA_MCQS.extend(MORE_MCQS)
