import json

DEPARTMENTS = [
    {"id": "ece", "short": "ECE", "name": "Electronics & Communication", "desc": "1st to 4th Year: Maths, Physics, BEEE, C, Networks, EDC, Digital, Signals, Analog, Control, Comms, EM, Microprocessors, DSP, VLSI, Antennas, Optical & 5G.", "accent": "bg-teal-700"},
    {"id": "cse", "short": "CSE / IT", "name": "Computer Science & Engineering", "desc": "1st to 4th Year: Maths, Physics, C, DSA, Algorithms, OS, DBMS, Computer Networks, Machine Learning & Distributed Systems.", "accent": "bg-indigo-700"},
    {"id": "eee", "short": "EEE", "name": "Electrical & Electronics", "desc": "1st to 4th Year: Maths, BEEE, Transformers, Electrical Machines, Power Electronics, Control & Smart Power Grids.", "accent": "bg-amber-600"},
    {"id": "mech", "short": "MECH", "name": "Mechanical Engineering", "desc": "1st to 4th Year: Maths, Physics, Thermodynamics, Fluid Mechanics, Strength of Materials, Heat Transfer & CAD/CAM.", "accent": "bg-rose-700"},
    {"id": "civil", "short": "CIVIL", "name": "Civil Engineering", "desc": "1st to 4th Year: Maths, Physics, Structural Analysis, Soil Mechanics, Hydraulics, Limit State RCC Design & Pavements.", "accent": "bg-emerald-700"},
]

SUBJECTS = [
    {"id": "y1-math", "branches": ["ece", "cse", "eee", "mech", "civil"], "year": 1, "name": "Engineering Mathematics (I & II)"},
    {"id": "y1-phys", "branches": ["ece", "cse", "eee", "mech", "civil"], "year": 1, "name": "Engineering Physics & Optics"},
    {"id": "y1-beee", "branches": ["ece", "cse", "eee", "mech", "civil"], "year": 1, "name": "Basic Electrical & Electronics"},
    {"id": "y1-cprog", "branches": ["ece", "cse", "eee", "mech", "civil"], "year": 1, "name": "C Programming & Data Structures"},
    {"id": "networks", "branches": ["ece"], "year": 2, "name": "Network Theory"},
    {"id": "devices", "branches": ["ece"], "year": 2, "name": "Electronic Devices (EDC)"},
    {"id": "digital", "branches": ["ece"], "year": 2, "name": "Digital Logic Design"},
    {"id": "signals", "branches": ["ece"], "year": 2, "name": "Signals & Systems"},
    {"id": "prob", "branches": ["ece"], "year": 2, "name": "Probability & Random Processes"},
    {"id": "analog", "branches": ["ece"], "year": 3, "name": "Analog Circuits & Linear ICs"},
    {"id": "control", "branches": ["ece"], "year": 3, "name": "Control Systems"},
    {"id": "comms", "branches": ["ece"], "year": 3, "name": "Analog & Digital Communications"},
    {"id": "em", "branches": ["ece"], "year": 3, "name": "Electromagnetics & Tx Lines"},
    {"id": "micro", "branches": ["ece"], "year": 3, "name": "Microprocessors & Microcontrollers"},
    {"id": "dsp", "branches": ["ece"], "year": 3, "name": "Digital Signal Processing (DSP)"},
    {"id": "vlsi", "branches": ["ece"], "year": 4, "name": "VLSI & CMOS Design"},
    {"id": "antenna", "branches": ["ece"], "year": 4, "name": "Antennas & Microwave Engg"},
    {"id": "optical", "branches": ["ece"], "year": 4, "name": "Optical & Satellite Comms"},
    {"id": "embedded", "branches": ["ece"], "year": 4, "name": "Embedded Systems & RTOS"},
    {"id": "wireless", "branches": ["ece"], "year": 4, "name": "Wireless & 5G Communications"},
    {"id": "cse-dsa", "branches": ["cse"], "year": 2, "name": "DSA & Algorithms"},
    {"id": "cse-sys", "branches": ["cse"], "year": 3, "name": "OS, DBMS & Computer Networks"},
    {"id": "cse-ml", "branches": ["cse"], "year": 4, "name": "Machine Learning & Distributed Systems"},
    {"id": "eee-pwr", "branches": ["eee"], "year": 2, "name": "Electrical Machines & Transformers"},
    {"id": "eee-pe", "branches": ["eee"], "year": 3, "name": "Power Electronics & Drives"},
    {"id": "eee-grid", "branches": ["eee"], "year": 4, "name": "Power Systems & Smart Grid"},
    {"id": "mech-thermo", "branches": ["mech"], "year": 2, "name": "Thermodynamics & Fluids"},
    {"id": "mech-som", "branches": ["mech"], "year": 3, "name": "Strength of Materials & TOM"},
    {"id": "mech-mfg", "branches": ["mech"], "year": 4, "name": "Heat Transfer & CAD/CAM"},
    {"id": "civ-struct", "branches": ["civil"], "year": 2, "name": "Structural Analysis"},
    {"id": "civ-geo", "branches": ["civil"], "year": 3, "name": "Geotechnical & Hydraulics"},
    {"id": "civ-rcc", "branches": ["civil"], "year": 4, "name": "RCC Design & Transportation"},
]

def make_topic(id, branches, year, subject, title, gist, intro, derivation, table_headers, table_rows, formulas, example, apps, pitfalls):
    return {
        "id": id, "branches": branches, "year": year, "subject": subject, "title": title,
        "gist": gist, "intro": intro, "derivation": derivation,
        "tableHeaders": table_headers, "tableRows": table_rows,
        "formulas": formulas, "example": example, "apps": apps, "pitfalls": pitfalls
    }

TOPICS = [
    # ==================== YEAR 1 ====================
    make_topic(
        "y1-linalg", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-math",
        "Eigenvalues, Eigenvectors & Cayley-Hamilton Theorem",
        "Solve det(A - λI) = 0 for eigenvalues λ (sum = Trace, product = Det). Cayley-Hamilton states every square matrix satisfies its own characteristic equation.",
        "In engineering mathematics, linear transformations represented by an n×n matrix A often stretch or compress specific vectors without changing their direction. These invariant directions are called eigenvectors, and their scaling factors are eigenvalues. Eigen-analysis is fundamental to solving coupled differential equations, analyzing mechanical vibration modes, determining control system stability, and performing Principal Component Analysis (PCA) in machine learning.\n\nThe Cayley-Hamilton theorem builds directly on this by proving that every square matrix satisfies its own characteristic polynomial. This provides an elegant algebraic shortcut for computing matrix inverses A⁻¹ and high matrix powers Aⁿ without repeated multiplication.",
        [
            "Definition: For an n×n matrix A, a non-zero column vector X is an eigenvector if A·X = λ·X, where scalar λ is the eigenvalue.",
            "Rearranging gives (A - λI)·X = 0. For a non-trivial solution (X ≠ 0), the coefficient matrix must be singular: det(A - λI) = 0.",
            "Expanding det(A - λI) = 0 yields the n-th degree characteristic polynomial: (-1)ⁿλⁿ + c₁λⁿ⁻¹ + ... + cₙ = 0.",
            "Fundamental Trace & Determinant Identities: The sum of all eigenvalues equals the Trace of A (sum of diagonal elements), and the product of all eigenvalues equals det(A).",
            "Cayley-Hamilton Proof Sketch: If P(λ) = det(A - λI) = 0, substituting λ → A yields the zero matrix P(A) = 0. Multiplying P(A) = 0 by A⁻¹ isolates A⁻¹ in terms of powers of A (provided det(A) ≠ 0)."
        ],
        ["Property", "Formula / Rule", "Engineering Significance"],
        [
            ["Sum of Eigenvalues", "Σλ_i = Trace(A)", "Quick verification check in exams"],
            ["Product of Eigenvalues", "Πλ_i = det(A)", "If any λ_i = 0, matrix is singular"],
            ["Eigenvalues of A^k", "(λ_i)^k", "Same eigenvectors as A"],
            ["Eigenvalues of A⁻¹", "1 / λ_i", "Exists only if all λ_i ≠ 0"],
            ["Symmetric Real Matrix", "All λ_i are Real", "Orthogonal eigenvectors"]
        ],
        ["A · X = λ · X", "det(A - λI) = 0", "P(A) = Aⁿ + c₁Aⁿ⁻¹ + ... + cₙI = 0  (Cayley-Hamilton)"],
        "Problem: Find eigenvalues, eigenvectors, and A⁻¹ using Cayley-Hamilton for A = [[4, 1], [2, 3]].\nGiven: 2×2 matrix A = [[4, 1], [2, 3]].\nStep 1 (Characteristic Equation): det(A - λI) = (4 - λ)(3 - λ) - (1)(2) = λ² - 7λ + 10 = 0.\nStep 2 (Eigenvalues): Factoring gives (λ - 5)(λ - 2) = 0 → λ₁ = 5, λ₂ = 2. (Check: 5+2 = 7 = Trace; 5×2 = 10 = Det).\nStep 3 (Eigenvectors): For λ₁ = 5: (A - 5I)X = [[-1, 1], [2, -2]][x₁, x₂]ᵀ = 0 → x₁ = x₂ → X₁ = [1, 1]ᵀ. For λ₂ = 2: [[2, 1], [2, 1]][x₁, x₂]ᵀ = 0 → 2x₁ + x₂ = 0 → X₂ = [1, -2]ᵀ.\nStep 4 (A⁻¹ via Cayley-Hamilton): A² - 7A + 10I = 0 → Multiply by A⁻¹: A - 7I + 10A⁻¹ = 0 → A⁻¹ = (1/10)(7I - A) = (1/10)[[3, -1], [-2, 4]].",
        "Control system state-space stability (eigenvalues of A are system poles), structural resonance modes, Google PageRank, and PCA dimensionality reduction.",
        "Always check Σλ = Trace(A) and Πλ = det(A) after factoring. Never leave an eigenvector as the zero vector [0, 0]ᵀ."
    ),
    make_topic(
        "y1-ode", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-math",
        "Second-Order Linear Differential Equations & Laplace",
        "Solve y'' + ay' + by = 0 via characteristic roots r₁, r₂. For forced inputs, total solution = Complementary Function (CF) + Particular Integral (PI).",
        "Second-order linear ordinary differential equations (ODEs) model nearly every physical system with two energy-storage mechanisms—such as RLC electrical circuits, spring-mass-damper mechanical systems, and control loops. The general solution consists of two parts: the Complementary Function (CF), which represents the natural transient response when external forcing is zero, and the Particular Integral (PI), which represents the forced steady-state response.\n\nAlternatively, applying the Laplace transform converts differential equations with initial conditions directly into algebraic equations in the s-domain, handling discontinuous inputs like step and impulse functions effortlessly.",
        [
            "Homogeneous Equation: y'' + a y' + b y = 0. Assume trial solution y = e^(rt), yielding characteristic equation r² + ar + b = 0.",
            "Case 1 (Real & Distinct Roots r₁ ≠ r₂): y_c(t) = c₁ e^(r₁t) + c₂ e^(r₂t) (Overdamped).",
            "Case 2 (Repeated Real Roots r₁ = r₂ = r): y_c(t) = (c₁ + c₂ t) e^(rt) (Critically Damped).",
            "Case 3 (Complex Conjugate Roots α ± jβ): y_c(t) = e^(αt) [c₁ cos(βt) + c₂ sin(βt)] (Underdamped oscillatory).",
            "Non-Homogeneous Equation: Total solution y(t) = y_c(t) + y_p(t), found via Undetermined Coefficients or Variation of Parameters."
        ],
        ["Root Type", "Discriminant (a² - 4b)", "Complementary Function y_c(t)", "Physical Behavior"],
        [
            ["Real & Distinct", "> 0", "c₁ e^(r₁t) + c₂ e^(r₂t)", "Overdamped exponential decay"],
            ["Repeated Real", "= 0", "(c₁ + c₂t) e^(rt)", "Critically damped (fastest non-oscillatory)"],
            ["Complex Conjugate", "< 0", "e^(αt)(c₁ cos βt + c₂ sin βt)", "Underdamped sinusoidal oscillation"]
        ],
        ["r² + ar + b = 0", "L{y''(t)} = s²Y(s) - s·y(0) - y'(0)"],
        "Problem: Solve y'' + 4y' + 13y = 0 with y(0) = 2, y'(0) = -1.\nStep 1 (Characteristic Equation): r² + 4r + 13 = 0.\nStep 2 (Roots): r = [-4 ± √(16 - 52)] / 2 = -2 ± j3 (α = -2, β = 3).\nStep 3 (General CF): y(t) = e^(-2t) [c₁ cos(3t) + c₂ sin(3t)].\nStep 4 (Apply Initial Conditions): y(0) = c₁ = 2. Differentiating: y'(t) = -2e^(-2t)[2cos(3t) + c₂sin(3t)] + e^(-2t)[-6sin(3t) + 3c₂cos(3t)]. At t=0: y'(0) = -4 + 3c₂ = -1 → c₂ = 1.\nFinal Answer: y(t) = e^(-2t) [2 cos(3t) + sin(3t)].",
        "RLC circuit transient analysis, mechanical shock absorbers, and seismic building vibration modeling.",
        "Always apply initial conditions to the TOTAL solution (CF + PI), never to the Complementary Function alone!"
    ),
    make_topic(
        "y1-optics", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-phys",
        "Semiconductor Band Theory, Lasers & Optical Fibers",
        "Conductors overlap; Si has E_g ≈ 1.12 eV. Lasers use Population Inversion; Optical Fibers guide light via Total Internal Reflection with NA = √(n₁² - n₂²).",
        "Quantum mechanics dictates that electrons in crystalline solids occupy discrete energy bands rather than arbitrary energies. The separation between the Valence Band (filled at 0 K) and Conduction Band (empty at 0 K) defines whether a material is a conductor, semiconductor, or insulator.\n\nIn parallel, modern photonics relies on two optical breakthroughs: Lasers (coherent, monochromatic light via stimulated emission) and Optical Fibers (low-loss glass waveguides trapping light by Total Internal Reflection).",
        [
            "Energy Band Classification: Metals have overlapping bands (E_g = 0); Semiconductors have narrow gaps (Si: 1.12 eV, Ge: 0.67 eV, GaAs: 1.42 eV); Insulators have wide gaps (E_g > 3 eV).",
            "Fermi-Dirac Distribution: f(E) = 1 / [1 + e^((E - E_F)/kT)] gives occupancy probability. At E = E_F, f(E_F) = 0.5 for T > 0 K.",
            "Laser Principle: Requires (1) Active medium, (2) Optical pumping to achieve Population Inversion (N₂ > N₁), and (3) Resonant cavity mirrors for coherent amplification via Stimulated Emission.",
            "Optical Fiber Propagation: Light enters core (n₁) from air (n₀ = 1) at max acceptance angle θ_a. By Snell's Law at core-cladding boundary (n₁ > n₂), critical angle θ_c = arcsin(n₂/n₁) ensures Total Internal Reflection."
        ],
        ["Device / Concept", "Key Condition", "Primary Formula"],
        [
            ["Intrinsic Semiconductor", "E_g ≈ 0.6–1.5 eV", "n = p = n_i ∝ e^(-E_g / 2kT)"],
            ["Laser Oscillation", "Population Inversion (N₂ > N₁)", "ΔE = E₂ - E₁ = hν = hc/λ"],
            ["Optical Fiber TIR", "n_core (n₁) > n_clad (n₂)", "NA = sin(θ_a) = √(n₁² - n₂²)"]
        ],
        ["NA = √(n_1² - n_2²) = sin(θ_a)", "E_photon (eV) ≈ 1240 / λ(nm)", "f(E) = 1 / [1 + e^((E - E_F)/kT)]"],
        "Problem: A step-index optical fiber has core refractive index n₁ = 1.50 and cladding index n₂ = 1.45. Calculate Numerical Aperture (NA), acceptance angle θ_a, and critical angle θ_c.\nStep 1 (NA): NA = √(1.50² - 1.45²) = √(2.25 - 2.1025) = √0.1475 = 0.384.\nStep 2 (Acceptance Angle): θ_a = arcsin(0.384) ≈ 22.58°.\nStep 3 (Critical Angle): θ_c = arcsin(n₂ / n₁) = arcsin(1.45 / 1.50) = arcsin(0.9667) ≈ 75.16°.",
        "Transoceanic fiber-optic internet, semiconductor laser diodes in LiDAR/barcode scanners, and medical endoscopy.",
        "Photon energy in eV is 1240 / λ(nm). For 1550 nm telecom fiber light, E ≈ 0.80 eV."
    ),
    make_topic(
        "y1-beee-1", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-beee",
        "Kirchhoff's Laws, AC Phasors & Single-Phase Transformers",
        "KCL: ΣI = 0 at a node. KVL: ΣV = 0 around a loop. Ideal transformer: V₁/V₂ = N₁/N₂ = I₂/I₁.",
        "Kirchhoff's Current Law (KCL) and Voltage Law (KVL) are the two pillars of lumped-element circuit analysis, expressing conservation of electric charge and energy respectively. For sinusoidal AC circuits, phasor representation transforms time-domain derivatives and integrals into complex algebra.\n\nSingle-phase transformers extend this to magnetically coupled circuits, using Faraday's law of electromagnetic induction to step AC voltages up or down with near-99% efficiency.",
        [
            "KCL (Nodal Analysis): Algebraic sum of currents entering a node is zero (ΣI_in = ΣI_out).",
            "KVL (Mesh Analysis): Algebraic sum of all voltages around any closed loop is zero (ΣV = 0).",
            "AC Phasors & Power: V(t) = V_m sin(ωt) → V_rms = V_m / √2. Impedance Z = R + j(X_L - X_C). Real Power P = V_rms I_rms cos(φ); Reactive Power Q = V_rms I_rms sin(φ).",
            "Transformer EMF Equation: E_rms = 4.44 · f · N · Φ_m. Voltage ratio equals turns ratio V₁/V₂ = N₁/N₂, while current scales inversely I₁/I₂ = N₂/N₁ (power conservation V₁I₁ = V₂I₂)."
        ],
        ["Quantity", "DC Circuit", "AC Sinusoidal Circuit"],
        [
            ["Opposition", "Resistance R (Ω)", "Impedance Z = R + jX (Ω)"],
            ["Power (Real)", "P = V · I (Watts)", "P = V_rms · I_rms · cos(φ) (Watts)"],
            ["Power Factor", "Always 1", "cos(φ) = R / |Z| (0 to 1)"],
            ["Transformer", "Cannot operate (dΦ/dt = 0)", "V₁/V₂ = N₁/N₂ = I₂/I₁"]
        ],
        ["P = V_rms I_rms cos(φ)  [W]", "S = V_rms I_rms = √(P² + Q²)  [VA]", "E_rms = 4.44 f N Φ_m"],
        "Problem: A 230 V / 23 V, 50 Hz ideal single-phase transformer supplies a 10 A purely resistive load on the secondary. Find primary current I₁ and power delivered.\nStep 1 (Turns Ratio): k = V₂ / V₁ = 23 / 230 = 0.1.\nStep 2 (Primary Current): I₁ = k · I₂ = 0.1 × 10 A = 1.0 A.\nStep 3 (Power): P = V₂ · I₂ · cos(0°) = 23 × 10 × 1 = 230 W (Check: Primary power = 230 V × 1.0 A = 230 W).",
        "National AC power transmission grids, mobile phone adapters, isolation transformers, and audio impedance matching.",
        "Transformers ONLY work on AC (changing flux). Connecting a transformer primary to a DC battery causes a short-circuit burnout!"
    ),
    make_topic(
        "y1-cprog-1", ["ece", "cse", "eee", "mech", "civil"], 1, "y1-cprog",
        "C Pointers, Memory Layout & Bitwise Hardware Control",
        "Pointers store memory addresses (&x). Stack holds locals/calls; Heap holds malloc() memory. Bitwise ops (&, |, ^, <<) manipulate hardware registers.",
        "The C programming language bridges high-level logic and bare-metal hardware. Understanding how variables map to RAM segments (Text, Data, Heap, Stack) and how pointers directly manipulate memory addresses is essential for both software engineering and embedded microcontroller firmware.\n\nIn ECE and systems engineering, bitwise operators allow firmware to configure individual peripheral register bits without disturbing neighboring control flags.",
        [
            "Pointer Fundamentals: `int *p = &x;` stores the memory address of `x` inside `p`; `*p` dereferences `p` to read or write `x`.",
            "Pointer Arithmetic: Incrementing `p` (`p + 1`) advances the address by `sizeof(*p)` bytes (e.g., 4 bytes for `int`, 1 byte for `char`).",
            "Program Memory Layout: (1) Text Segment (compiled instructions), (2) Data/BSS (global/static variables), (3) Heap (dynamic `malloc`/`free`, grows upward), (4) Stack (local variables & call frames, grows downward).",
            "Bitwise Register Operations: Set bit k (`reg |= (1 << k)`), Clear bit k (`reg &= ~(1 << k)`), Toggle bit k (`reg ^= (1 << k)`), Check bit k (`if (reg & (1 << k))`)."
        ],
        ["Memory Segment", "Lifetime", "Managed By", "Typical Contents"],
        [
            ["Text (Code)", "Entire program", "OS / Loader (Read-only)", "Compiled machine instructions"],
            ["Data / BSS", "Entire program", "Compiler / OS", "Global and static variables"],
            ["Heap", "Until free()", "Programmer (malloc/free)", "Dynamic arrays, linked lists"],
            ["Stack", "Function call scope", "CPU / Compiler (Automatic)", "Local variables, return addresses"]
        ],
        ["arr[i] ≡ *(arr + i)", "Set bit k: reg |= (1U << k)", "Clear bit k: reg &= ~(1U << k)"],
        "Problem: An integer array `int arr[5]` starts at base address 0x1000 (assume sizeof(int) = 4 bytes). What is the address of `arr[3]`, and how do you set bit 5 of an 8-bit register `PORTB`?\nStep 1 (Address): &arr[3] = Base + (Index × sizeof(int)) = 0x1000 + (3 × 4) = 0x1000 + 12 = 0x100C.\nStep 2 (Bitwise Set): PORTB |= (1 << 5); (Shifts 1 left by 5 positions → 0b00100000 and ORs with PORTB).",
        "Embedded STM32/AVR firmware, Linux OS kernel, RTOS task stacks, and high-speed DSP buffers.",
        "Always pair `malloc()` with `free()` to avoid heap leaks, and never return a pointer to a local stack variable!"
    ),

    # ==================== ECE YEAR 2 ====================
    make_topic(
        "net-thevenin", ["ece"], 2, "networks",
        "Thevenin, Norton & Maximum Power Transfer Theorem",
        "Reduce any linear 2-terminal network to V_th in series with R_th (or I_N || R_th). Max DC power = V_th²/(4R_th) when R_L = R_th (50% efficiency).",
        "In circuit analysis, engineers frequently need to determine the current, voltage, or power delivered to a single variable load resistor R_L embedded inside a large, multi-source linear network. Re-solving KVL/KCL every time R_L changes is tedious. Thevenin's and Norton's theorems solve this by compressing the entire rest of the linear, bilateral network into a single equivalent source and single series/parallel impedance.\n\nBuilding directly on Thevenin's equivalent, the Maximum Power Transfer Theorem establishes the exact load impedance required to extract maximum possible power from a source—critical in audio amplifiers, RF antennas, and communication receivers.",
        [
            "Step 1 (Open-Circuit Voltage V_th): Disconnect load R_L from terminals A–B and solve for the open-circuit voltage V_AB = V_th.",
            "Step 2 (Equivalent Resistance R_th): Case A (Independent sources only): Replace voltage sources with short circuits and current sources with open circuits, then compute R_AB. Case B (Dependent sources present): Deactivate independent sources, apply a 1 V test voltage (V_test) at A–B, find I_test, and compute R_th = V_test / I_test.",
            "Step 3 (Norton Equivalent): Short terminals A–B to find I_sc = I_N. Equivalently, I_N = V_th / R_th in parallel with R_th.",
            "Step 4 (Max Power Derivation - DC): Load power P_L = I_L² R_L = [V_th / (R_th + R_L)]² R_L. Differentiating dP_L/dR_L = 0 gives (R_th + R_L)² - 2R_L(R_th + R_L) = 0 → R_L = R_th.",
            "Step 5 (AC Complex Conjugate Matching): When Z_th = R_th + jX_th and Z_L = R_L + jX_L, max power occurs when X_L = -X_th (canceling reactance) and R_L = R_th, i.e., Z_L = Z_th*."
        ],
        ["Parameter", "DC Condition", "AC Condition", "Efficiency at Max Power"],
        [
            ["Load for Max Power", "R_L = R_th", "Z_L = Z_th* (R_L = R_th, X_L = -X_th)", "50% (half lost in R_th)"],
            ["Max Power Value", "P_max = V_th² / (4 R_th)", "P_max = |V_th_rms|² / (4 R_th)", "Total P_gen = V_th² / (2 R_th)"],
            ["Dependent Sources", "Keep ON; use 1V test source", "Keep ON; use 1∠0° test source", "R_th can be negative if active"]
        ],
        ["V_th = I_N · R_th", "P_max (DC) = V_th² / (4 · R_th)", "Z_L = Z_th*  (AC Conjugate Match)"],
        "Problem: A 24 V DC source in series with 6 Ω and a 6 Ω shunt resistor feeds a variable load R_L. Find R_L for max power, P_max, and efficiency.\nGiven: V_s = 24 V, R₁ = 6 Ω (series), R₂ = 6 Ω (shunt).\nStep 1 (Find V_th): With R_L removed, V_th is the voltage across R₂: V_th = 24 × [6 / (6 + 6)] = 12 V.\nStep 2 (Find R_th): Short the 24 V source → R₁ and R₂ are in parallel: R_th = 6 || 6 = (6×6)/(6+6) = 3 Ω.\nStep 3 (Max Power): Set R_L = R_th = 3 Ω. P_max = V_th² / (4 R_th) = 12² / (4 × 3) = 144 / 12 = 12 W.\nStep 4 (Efficiency): Total power drawn from V_th is V_th² / (R_th + R_L) = 144 / 6 = 24 W. Efficiency η = 12 / 24 = 50%.",
        "RF antenna-to-transmitter matching (50 Ω), audio speaker impedance matching, and sensor bridge interfaces.",
        "Never deactivate dependent sources when computing R_th! Also remember max power transfer gives 50% efficiency—power grids prioritize high efficiency (R_L >> R_th), not max power transfer."
    ),
    make_topic(
        "net-transients", ["ece"], 2, "networks",
        "First & Second-Order RLC Transient Analysis",
        "v_C and i_L cannot jump instantaneously. Series RLC ζ = (R/2)√(C/L): <1 Underdamped, =1 Critical, >1 Overdamped.",
        "When a switch opens or closes in a circuit containing capacitors or inductors, voltages and currents do not snap immediately to their new steady-state values. Instead, they undergo a transient response governed by first- or second-order differential equations.\n\nCapacitors oppose sudden changes in voltage (i_C = C dv_C/dt), and inductors oppose sudden changes in current (v_L = L di_L/dt). Analyzing initial conditions (t = 0+), steady-state conditions (t = ∞), and damping ratio (ζ) allows complete prediction of overshoot, ringing, and settling time.",
        [
            "Step 1 (Pre-Switching t = 0-): Assume steady state before switching (DC: Capacitor = Open Circuit, Inductor = Short Circuit). Find v_C(0-) and i_L(0-).",
            "Step 2 (Continuity at t = 0+): v_C(0+) = v_C(0-) and i_L(0+) = i_L(0-). Replace C with voltage source v_C(0+) and L with current source i_L(0+) to find any other initial values.",
            "Step 3 (First-Order Shortcut): For RC/RL circuits, x(t) = x(∞) + [x(0+) - x(∞)]e^(-t/τ), where τ = R_eq C (RC) or L / R_eq (RL), using R_eq for t > 0.",
            "Step 4 (Second-Order Series RLC): KVL gives L(di/dt) + Ri + (1/C)∫i dt = V_s. Characteristic equation: s² + (R/L)s + 1/(LC) = 0.",
            "Step 5 (Damping Ratio ζ): α = R/(2L), ω_0 = 1/√(LC), ζ = α/ω_0 = (R/2)√(C/L). Roots s₁,₂ = -α ± √(α² - ω_0²)."
        ],
        ["Damping Regime", "Condition on ζ", "Poles s₁, s₂", "Step Response Shape"],
        [
            ["Undamped", "ζ = 0 (R = 0)", "± jω_0 (Imaginary)", "Sustained oscillation forever"],
            ["Underdamped", "0 < ζ < 1", "-α ± jω_d (Complex)", "Oscillates with decaying overshoot"],
            ["Critically Damped", "ζ = 1", "-ω_0, -ω_0 (Repeated)", "Fastest rise without any overshoot"],
            ["Overdamped", "ζ > 1", "Two distinct negative reals", "Slow, sluggish exponential rise"]
        ],
        ["x(t) = x(∞) + [x(0+) - x(∞)]e^(-t/τ)", "ω_0 = 1 / √(LC)", "ζ_series = (R/2)√(C/L)   |   ζ_parallel = 1/(2R)√(L/C)"],
        "Problem: A series RLC circuit has R = 100 Ω, L = 10 mH, and C = 1 μF. Find resonant frequency f_0, damping ratio ζ, Q-factor, and classify the response.\nStep 1 (Natural Frequency): ω_0 = 1 / √(10×10⁻³ × 1×10⁻⁶) = 1 / √(10⁻⁸) = 10,000 rad/s → f_0 = 10,000 / (2π) = 1.59 kHz.\nStep 2 (Damping Ratio): ζ = (R/2)√(C/L) = (100/2)√(10⁻⁶ / 10⁻²) = 50 × 0.01 = 0.50.\nStep 3 (Classification): Since 0 < ζ < 1, the circuit is Underdamped.\nStep 4 (Quality Factor): Q = 1 / (2ζ) = 1 / (2 × 0.50) = 1.00.",
        "Switch-mode power supply startup, digital PCB trace ringing control, and tuned RF bandpass filters.",
        "Always compute R_eq for t > 0 (after the switch has moved), not before! Also note parallel RLC has ζ = 1/(2R)√(L/C), inverse of series."
    ),
    make_topic(
        "net-twoport", ["ece"], 2, "networks",
        "Two-Port Networks (Z, Y, h & ABCD Parameters)",
        "Add Z for series, add Y for parallel, multiply ABCD for cascade. Reciprocity: Z₁₂=Z₂₁, Y₁₂=Y₂₁, AD-BC=1, h₁₂=-h₂₁.",
        "A two-port network models a linear black-box circuit with an input port (V₁, I₁) and an output port (V₂, I₂). Instead of solving internal meshes every time a block is connected, two-port matrices (Z, Y, h, ABCD) summarize the terminal behavior completely.\n\nEach parameter set is tailored to a specific interconnection: Z for series, Y for parallel, h for transistor small-signal models, and ABCD for cascaded transmission lines or filter stages.",
        [
            "Z-Parameters (Open-Circuit Impedance): V₁ = Z₁₁I₁ + Z₁₂I₂; V₂ = Z₂₁I₁ + Z₂₂I₂. Measured by open-circuiting the opposite port (I=0).",
            "Y-Parameters (Short-Circuit Admittance): I₁ = Y₁₁V₁ + Y₁₂V₂; I₂ = Y₂₁V₁ + Y₂₂V₂. Measured by short-circuiting the opposite port (V=0).",
            "h-Parameters (Hybrid): V₁ = h₁₁I₁ + h₁₂V₂; I₂ = h₂₁I₁ + h₂₂V₂. Widely used in BJT modeling (h_ie, h_fe).",
            "ABCD (Transmission) Parameters: V₁ = A V₂ - B I₂; I₁ = C V₂ - D I₂ (note I₂ leaves port 2). Cascaded networks multiply: T_total = T₁ · T₂."
        ],
        ["Parameter Set", "Interconnection Rule", "Reciprocity Condition", "Symmetry Condition"],
        [
            ["Z-Parameters", "Series: Z = Z₁ + Z₂", "Z₁₂ = Z₂₁", "Z₁₁ = Z₂₂"],
            ["Y-Parameters", "Parallel: Y = Y₁ + Y₂", "Y₁₂ = Y₂₁", "Y₁₁ = Y₂₂"],
            ["h-Parameters", "Series-Parallel", "h₁₂ = -h₂₁", "Δh = h₁₁h₂₂ - h₁₂h₂₁ = 1"],
            ["ABCD Parameters", "Cascade: T = T₁ · T₂", "AD - BC = 1", "A = D"]
        ],
        ["[V₁; V₂] = [Z][I₁; I₂]", "[I₁; I₂] = [Y][V₁; V₂]", "AD - BC = 1 (Reciprocal ABCD)"],
        "Problem: Find the ABCD matrix of a single shunt admittance Y connected across a two-port.\nStep 1: With port 2 open (I₂_out = 0), V₁ = V₂ → A = V₁/V₂ = 1, and I₁ = Y·V₂ → C = I₁/V₂ = Y.\nStep 2: With port 2 shorted (V₂ = 0), no current flows through shunt Y, so V₁ = 0 → B = 0, and I₁ = I₂_out → D = 1.\nResult: ABCD = [[1, 0], [Y, 1]]. Check: AD - BC = 1(1) - 0 = 1 (reciprocal).",
        "Cascaded RF attenuators/amplifiers, power transmission line modeling, and BJT h-parameter analysis.",
        "In ABCD parameters, output current I₂ is defined LEAVING port 2, whereas in Z, Y, and h parameters it ENTERS port 2!"
    ),
    make_topic(
        "dev-semi", ["ece"], 2, "devices",
        "Semiconductor Physics, Drift-Diffusion & Mass Action Law",
        "In thermal equilibrium, n·p = n_i². Einstein relation links diffusion and mobility: D/μ = V_T ≈ 25.9 mV at 300 K.",
        "Pure (intrinsic) silicon has equal concentrations of free electrons and holes (n = p = n_i ≈ 1.5×10¹⁰ cm⁻³ at 300 K). By doping silicon with Group V donors (Phosphorus, Arsenic) or Group III acceptors (Boron), engineers control conductivity over 10 orders of magnitude.\n\nCarrier transport occurs via two distinct mechanisms: Drift (motion due to an applied electric field E) and Diffusion (motion from high concentration to low concentration), unified by the Einstein relation.",
        [
            "Mass Action Law: In thermal equilibrium, generation rate equals recombination rate, forcing n · p = n_i² regardless of doping.",
            "Charge Neutrality: N_D⁺ + p = N_A⁻ + n. In n-type silicon (N_D >> n_i), n ≈ N_D and minority holes p = n_i² / N_D.",
            "Drift Current Density: J_drift = q(n μ_n + p μ_p)E = σ E, where σ is conductivity.",
            "Diffusion Current & Einstein Relation: J_diff = q D_n (dn/dx) - q D_p (dp/dx). Diffusion constant D and mobility μ obey D/μ = kT/q = V_T ≈ 25.9 mV at 300 K."
        ],
        ["Quantity", "n-Type Silicon (N_D >> n_i)", "p-Type Silicon (N_A >> n_i)"],
        [
            ["Majority Carrier", "Electrons: n ≈ N_D", "Holes: p ≈ N_A"],
            ["Minority Carrier", "Holes: p = n_i² / N_D", "Electrons: n = n_i² / N_A"],
            ["Fermi Level E_F", "Shifts toward Conduction Band", "Shifts toward Valence Band"],
            ["Conductivity σ", "σ ≈ q N_D μ_n", "σ ≈ q N_A μ_p"]
        ],
        ["n · p = n_i²", "D_n / μ_n = D_p / μ_p = V_T = kT / q ≈ 25.9 mV", "σ = q (n μ_n + p μ_p)"],
        "Problem: Silicon at 300 K (n_i = 1.5×10¹⁰ cm⁻³, μ_n = 1350 cm²/V·s, q = 1.6×10⁻¹⁹ C) is doped with N_D = 1.5×10¹⁶ cm⁻³. Find minority hole concentration p and conductivity σ.\nStep 1 (Minority Holes): p = n_i² / N_D = (1.5×10¹⁰)² / (1.5×10¹⁶) = 2.25×10²⁰ / 1.5×10¹⁶ = 1.5×10⁴ cm⁻³.\nStep 2 (Conductivity): Since n >> p, σ ≈ q · N_D · μ_n = 1.6×10⁻¹⁹ × 1.5×10¹⁶ × 1350 = 3.24 (Ω·cm)⁻¹.",
        "Silicon wafer fabrication, Hall-effect magnetic sensors, and solar photovoltaic cells.",
        "Mass Action Law (n·p = n_i²) is strictly valid ONLY in thermal equilibrium (no external bias or optical illumination)."
    ),
    make_topic(
        "dev-mosfet", ["ece"], 2, "devices",
        "PN Junction, BJT & MOSFET Operating Regions",
        "MOSFET Cutoff: V_GS < V_th. Triode: V_DS < V_GS - V_th. Saturation: V_DS ≥ V_GS - V_th (constant current).",
        "Semiconductor junctions form the active building blocks of all electronics. A PN junction creates a one-way rectifier; a BJT uses a small base current to control a large collector current; and a MOSFET uses an insulated gate voltage to induce and pinch off a conductive channel.\n\nUnderstanding the exact boundary conditions between Cutoff, Triode (Linear), and Saturation in MOSFETs is essential for both analog amplifier biasing and digital CMOS logic design.",
        [
            "PN Junction: Built-in potential V_bi = V_T ln(N_A N_D / n_i²). Forward bias narrows depletion width (diffusion C_d dominates); reverse bias widens it (junction C_j ∝ (V_bi + V_R)^(-1/2)).",
            "MOSFET Channel Inversion: When V_GS > V_th, electrons accumulate under the gate oxide to form an n-channel. Overdrive voltage V_ov = V_GS - V_th.",
            "Triode Region (V_DS < V_ov): Channel extends continuously from source to drain; I_D = μ_n C_ox (W/L)[V_ov V_DS - V_DS²/2].",
            "Saturation Region (V_DS ≥ V_ov): Channel pinches off at the drain end. I_D becomes nearly independent of V_DS: I_D = ½ μ_n C_ox (W/L) V_ov² (1 + λ V_DS)."
        ],
        ["MOSFET Region", "Gate Condition", "Drain Condition", "Drain Current I_D"],
        [
            ["Cutoff", "V_GS < V_th", "Any V_DS", "I_D ≈ 0 (Subthreshold leakage)"],
            ["Triode (Linear)", "V_GS > V_th", "V_DS < V_GS - V_th", "μ_n C_ox (W/L)[V_ov V_DS - V_DS²/2]"],
            ["Saturation", "V_GS > V_th", "V_DS ≥ V_GS - V_th", "½ μ_n C_ox (W/L) V_ov² (1 + λV_DS)"]
        ],
        ["I_D (Sat) = ½ μ_n C_ox (W/L) (V_GS - V_th)²", "g_m = 2 I_D / (V_GS - V_th)", "V_bi = V_T ln(N_A N_D / n_i²)"],
        "Problem: An NMOS transistor has μ_n C_ox (W/L) = 2 mA/V², V_th = 1 V, V_GS = 3 V, and V_DS = 4 V (λ = 0). Determine region, I_D, and transconductance g_m.\nStep 1 (Overdrive): V_ov = V_GS - V_th = 3 - 1 = 2 V.\nStep 2 (Region Check): Since V_DS (4 V) ≥ V_ov (2 V), the MOSFET is in Saturation.\nStep 3 (Current): I_D = 0.5 × 2 × (2)² = 4.0 mA.\nStep 4 (Transconductance): g_m = 2 I_D / V_ov = (2 × 4 mA) / 2 V = 4 mA/V.",
        "CMOS microprocessors, Class-AB audio amplifiers, and high-efficiency BLDC motor drivers.",
        "In BJTs, 'Saturation' means the switch is ON (V_CE ≈ 0.2 V). In MOSFETs, 'Saturation' means the active amplification region (constant current)!"
    ),
    make_topic(
        "dig-kmap", ["ece"], 2, "digital",
        "Boolean Algebra, K-Maps, Flip-Flops & Timing Closure",
        "NAND/NOR are universal (4 NANDs for XOR). f_max ≤ 1/(t_cq + t_comb + t_setup - t_skew). Johnson = Mod-2n; Ring = Mod-n.",
        "Digital systems process binary information using combinational logic (outputs depend only on present inputs) and sequential logic (outputs depend on present inputs plus stored state in flip-flops).\n\nMinimizing combinational logic with Karnaugh Maps (K-Maps) saves silicon area and reduces delay, while synchronous timing closure (Setup and Hold checks) guarantees that flip-flops capture data reliably at hundreds of MHz or GHz.",
        [
            "Universal Gates: Any Boolean function can be built using only NAND gates or only NOR gates via De Morgan's Laws: (A·B)' = A' + B'.",
            "K-Map Minimization: Arrange variables in Gray code (00, 01, 11, 10). Group adjacent 1s in powers of 2 (1, 2, 4, 8), covering Essential Prime Implicants first.",
            "Flip-Flop Excitation: D (Q+ = D), T (Q+ = T ⊕ Q), JK (Q+ = JQ' + K'Q). Edge triggering eliminates the level-triggered JK race-around condition.",
            "Setup & Hold Timing: Data launched at clock edge takes t_cq + t_comb to reach the next FF. Setup requires T_clk + t_skew ≥ t_cq + t_comb_max + t_setup. Hold requires t_cq_min + t_comb_min ≥ t_hold + t_skew."
        ],
        ["Metric / Circuit", "Formula / Count", "Key Exam Note"],
        [
            ["2-Input XOR Gate", "4 NAND gates (or 5 NOR)", "XNOR takes 5 NAND (or 4 NOR)"],
            ["Mod-N Counter", "⌈log_2(N)⌉ Flip-Flops", "Ripple delay = N · t_pd"],
            ["Ring / Johnson Counter", "Ring: Mod-n | Johnson: Mod-2n", "For n flip-flops"],
            ["Flash vs SAR ADC", "Flash: 2ⁿ - 1 comps (1 clk)", "SAR: 1 comp (n clks)"]
        ],
        ["T_clk_min ≥ t_cq + t_comb_max + t_setup - t_skew", "Hold: t_cq_min + t_comb_min ≥ t_hold + t_skew", "SQNR_ADC = 6.02n + 1.76 dB"],
        "Problem: In a synchronous digital pipeline, flip-flop clock-to-Q delay t_cq = 2 ns, combinational logic delay t_comb = 5 ns, setup time t_setup = 1 ns, hold time t_hold = 0.5 ns, and clock skew t_skew = 0 ns. Find f_max and verify hold timing.\nStep 1 (Setup / Max Freq): T_min = 2 + 5 + 1 - 0 = 8 ns → f_max = 1 / (8×10⁻⁹) = 125 MHz.\nStep 2 (Hold Check): t_cq + t_comb = 2 + 5 = 7 ns ≥ t_hold (0.5 ns) → Hold timing is safely met!",
        "FPGA/ASIC RTL design, CPU clock tree synthesis, and high-speed data converters.",
        "Positive clock skew helps Setup time margin, but HURTS Hold time margin! Hold violations cannot be fixed by slowing down the clock."
    ),
    make_topic(
        "sig-lti", ["ece"], 2, "signals",
        "LTI Systems, Laplace/Z-Transform ROC & Sampling Theorem",
        "Causal+Stable LTI: poles strictly in LHP (Re(s)<0) or inside unit circle (|z|<1). Nyquist: f_s ≥ 2 f_max.",
        "Linear Time-Invariant (LTI) systems obey superposition and time-shift invariance, meaning any LTI system is completely specified by its impulse response h(t). The output for any input x(t) is the convolution y(t) = x(t) * h(t).\n\nApplying Laplace (continuous) or Z-transforms (discrete) converts convolution into simple multiplication, while the Region of Convergence (ROC) reveals causality and BIBO stability. Finally, Nyquist's Sampling Theorem defines the minimum sampling rate to digitize analog signals without aliasing.",
        [
            "Causality & BIBO Stability: Causal iff h(t) = 0 for t < 0 (right-sided ROC). BIBO stable iff ∫|h(t)|dt < ∞ (ROC includes jω-axis or |z| = 1).",
            "Combined Rule: A causal LTI system is BIBO stable iff all poles lie strictly in the Left-Half s-plane (Re(s) < 0) or strictly inside the unit circle (|z| < 1).",
            "Initial & Final Value Theorems: x(0+) = lim(s→∞) s X(s); x(∞) = lim(s→0) s X(s) (valid only if s X(s) has all poles in LHP).",
            "Nyquist Sampling Theorem: A bandlimited signal with max frequency f_max is uniquely reconstructed if sampled at f_s ≥ 2 f_max. Undersampling folds frequencies to f_alias = |f - k f_s| ≤ f_s/2."
        ],
        ["Transform Domain", "Causal System ROC", "BIBO Stable ROC", "Causal + Stable Poles"],
        [
            ["Laplace (s-plane)", "Right of rightmost pole", "Includes jω-axis (Re(s)=0)", "All poles Re(s) < 0 (LHP)"],
            ["Z-Transform (z-plane)", "Outside outermost pole", "Includes unit circle (|z|=1)", "All poles |z| < 1 (Inside circle)"]
        ],
        ["y(t) = x(t) * h(t) = ∫ x(τ) h(t - τ) dτ", "f_s ≥ 2 f_max  (Nyquist)", "f_alias = |f - k · f_s| ≤ f_s / 2"],
        "Problem: A continuous signal x(t) = 3 cos(2π · 4000t) + 5 sin(2π · 9000t) is sampled at f_s = 12 kHz. Find the Nyquist rate and any aliased frequency.\nStep 1 (Nyquist Rate): Highest frequency f_max = 9 kHz → Nyquist Rate = 2 × 9 kHz = 18 kHz.\nStep 2 (Aliasing Check): Since f_s (12 kHz) < 18 kHz, aliasing occurs for the 9 kHz component (4 kHz ≤ 6 kHz, so 4 kHz is unaliased).\nStep 3 (Alias Frequency): f_alias = |9 - 12| = 3 kHz.",
        "Digital audio recording (44.1 kHz for 20 kHz human hearing), medical ECG DSP, and radar pulse compression.",
        "Final Value Theorem FAILS if s·X(s) has poles on the jω-axis (like sin(ωt))! Also, for products of sinusoids, expand via trig identities first to find f_max."
    ),
    make_topic(
        "ece-prob", ["ece"], 2, "prob",
        "Probability, Gaussian RV & Random Processes (PSD)",
        "Bayes: P(A|B) = P(B|A)P(A)/P(B). Wiener-Khinchin: PSD S_XX(f) is the Fourier Transform of Autocorrelation R_XX(τ).",
        "Real-world communication channels are corrupted by random thermal noise and multipath fading. Probability theory models individual random events (Random Variables), while Random Processes model random waveforms evolving over time.\n\nIn frequency domain, a Wide-Sense Stationary (WSS) random process is characterized by its Power Spectral Density (PSD), which tells engineers how much noise power sits inside any receiver filter bandwidth.",
        [
            "Bayes' Theorem: P(A|B) = [P(B|A) · P(A)] / P(B). Essential for Maximum A Posteriori (MAP) bit detection.",
            "Gaussian (Normal) RV N(μ, σ²): Fully defined by mean μ and variance σ² = E[X²] - (E[X])². Linear combinations of Gaussians remain Gaussian.",
            "Wide-Sense Stationary (WSS): Mean E[X(t)] is constant and Autocorrelation R_XX(τ) = E[X(t)X(t+τ)] depends only on time lag τ.",
            "Wiener-Khinchin & LTI Filtering: S_XX(f) = FT{R_XX(τ)}, total power = R_XX(0), and output PSD of filter H(f) is S_YY(f) = |H(f)|² S_XX(f)."
        ],
        ["Concept", "Mathematical Definition", "Physical Meaning"],
        [
            ["Mean / Variance", "μ = E[X], σ² = E[X²] - μ²", "DC component & AC power"],
            ["Autocorrelation", "R_XX(τ) = E[X(t)X(t+τ)]", "Self-similarity over time lag τ"],
            ["Total Avg Power", "R_XX(0) = ∫ S_XX(f) df", "Area under PSD curve"],
            ["Filtered Noise", "S_YY(f) = |H(f)|² S_XX(f)", "Noise shaping by LTI filter"]
        ],
        ["Var(X) = E[X²] - (E[X])²", "S_XX(f) = FT{ R_XX(τ) }", "S_YY(f) = |H(f)|² S_XX(f)"],
        "Problem: White Gaussian noise with two-sided PSD S_XX(f) = N_0 / 2 (where N_0 = 4×10⁻¹² W/Hz) passes through an ideal low-pass filter of bandwidth B = 5 MHz and gain 1. Find output noise power.\nStep 1 (Output PSD): Inside |f| ≤ 5 MHz, S_YY(f) = 1² × (N_0/2) = 2×10⁻¹² W/Hz; outside, it is 0.\nStep 2 (Integrate): Total Noise Power = ∫(-B to B) (N_0/2) df = N_0 · B = (4×10⁻¹²) × (5×10⁶) = 2×10⁻⁵ W = 20 μW.",
        "AWGN communication channel modeling, Bit Error Rate (BER) derivation, and GPS Kalman filtering.",
        "Uncorrelated RVs have Cov(X,Y) = 0; independent implies uncorrelated, but uncorrelated implies independent ONLY for jointly Gaussian RVs!"
    ),

    # ==================== ECE YEAR 3 ====================
    make_topic(
        "ana-opamp", ["ece"], 3, "analog",
        "Op-Amp Topologies, BJT Amplifiers & Oscillators",
        "Inv = -R_f/R_in; Non-Inv = 1 + R_f/R_in; GBW = |A_CL|·f_3dB. Barkhausen: |Aβ|=1, ∠Aβ=0° (Wien A_v ≥ 3).",
        "Analog integrated circuits condition weak real-world signals using precision Operational Amplifiers (Op-Amps) with negative feedback, single-transistor BJT/MOSFET stages (CE, CB, CC), and positive-feedback sinusoidal oscillators.\n\nNegative feedback trades excess open-loop gain for rock-solid gain stability, wider bandwidth, and lower distortion, whereas controlled positive feedback turns thermal noise into sustained oscillations.",
        [
            "Op-Amp Virtual Short: With negative feedback and A_OL → ∞, the op-amp drives V_+ ≈ V_- with zero input current.",
            "Gain-Bandwidth Product (GBW): For internally compensated op-amps, |A_CL| · f_3dB = GBW (constant). Slew Rate limits max undistorted sine frequency: f_max = SR / (2π V_peak).",
            "BJT Small-Signal Stages: Common-Emitter (CE) gives high gain + 180° phase shift (Miller C_in = C_μ(1 - A_v)); Common-Collector (CC) gives A_v ≈ 1, high R_in, low R_out (buffer); Common-Base (CB) eliminates Miller effect for widest bandwidth.",
            "Barkhausen Criterion: Loop gain |Aβ| = 1 and total phase shift ∠Aβ = 0° (or 360°) at oscillation frequency f_0. Wien Bridge requires A_v ≥ 3; 3-stage RC Phase Shift requires |A_v| ≥ 29."
        ],
        ["Topology / Stage", "Voltage Gain", "Input R_in", "Key Use Case"],
        [
            ["Inverting Op-Amp", "-R_f / R_in", "R_in", "Summing, active filtering"],
            ["Non-Inverting Op-Amp", "1 + R_f / R_in", "Very High (→ ∞)", "High-Z sensor buffering"],
            ["BJT Common-Emitter", "-g_m (R_C || r_o)", "r_π = β / g_m", "High voltage & current gain"],
            ["BJT Emitter Follower (CC)", "≈ 1", "≈ β R_E (High)", "Impedance buffer (low R_out)"]
        ],
        ["GBW = |A_CL| · f_3dB", "Wien Bridge: f_0 = 1/(2πRC), A_v ≥ 3", "g_m = I_C / V_T   |   r_π = β / g_m"],
        "Problem: An op-amp with GBW = 2 MHz and Slew Rate SR = 1 V/μs is configured as a non-inverting amplifier with R_f = 90 kΩ and R_in = 10 kΩ. Find its -3 dB bandwidth and max frequency for a 2 V peak output.\nStep 1 (Gain): A_CL = 1 + (90 / 10) = 10.\nStep 2 (Bandwidth): f_3dB = GBW / A_CL = 2 MHz / 10 = 200 kHz.\nStep 3 (Slew Rate Limit): f_max = SR / (2π V_peak) = 10⁶ / (2π × 2) ≈ 79.6 kHz (Slew rate limits before small-signal BW!).",
        "Biomedical ECG instrumentation amplifiers, audio preamps, and crystal/Wien-bridge clock generators.",
        "Never apply virtual short (V_+ = V_-) to a comparator (open-loop) or Schmitt trigger (positive feedback)!"
    ),
    make_topic(
        "ctrl-all", ["ece"], 3, "control",
        "Control Systems: Time Response, Routh, Root Locus & Bode",
        "t_s(2%) ≈ 4/(ζω_n). Routh 1st-col sign changes = RHP poles. Minimum-phase stable iff GM > 0 dB & PM > 0°.",
        "Feedback control systems regulate dynamic plants (motors, drones, chemical reactors) so their outputs track reference commands accurately, quickly, and stably despite disturbances.\n\nControl engineers analyze stability and performance across three complementary domains: Time Domain (overshoot, settling time, steady-state error), s-Plane (Routh-Hurwitz & Root Locus), and Frequency Domain (Bode & Nyquist Gain/Phase Margins).",
        [
            "2nd-Order Time Response: T(s) = ω_n² / (s² + 2ζω_n s + ω_n²). Peak overshoot %M_p depends only on ζ; 2% settling time t_s ≈ 4 / (ζω_n).",
            "Steady-State Error (Unity Feedback): System Type = number of open-loop poles at s = 0. Type 0 has finite step error 1/(1+K_p); Type 1 has 0 step error and finite ramp error 1/K_v; Type 2 has 0 ramp error.",
            "Routh-Hurwitz & Root Locus: System is stable iff all 1st-column Routh entries are > 0 (sign changes = RHP poles). Root Locus asymptotes: θ_k = (2k+1)180°/(P-Z) from centroid σ_a.",
            "Bode Margins: Phase Margin PM = 180° + ∠G(jω_gc) at |G|=1; Gain Margin GM = -20 log|G(jω_pc)| at ∠G=-180°. Both > 0 implies stability for minimum-phase systems."
        ],
        ["System Type", "Step Input Error", "Ramp Input Error", "Parabolic Input Error"],
        [
            ["Type 0", "1 / (1 + K_p)", "∞", "∞"],
            ["Type 1", "0", "1 / K_v", "∞"],
            ["Type 2", "0", "0", "1 / K_a"]
        ],
        ["%M_p = 100 · e^(-πζ / √(1-ζ²))", "t_s (2%) ≈ 4 / (ζ ω_n)", "PM = 180° + ∠G(jω_gc)"],
        "Problem: A closed-loop system has T(s) = 100 / (s² + 12s + 100). Find natural frequency ω_n, damping ratio ζ, 2% settling time t_s, and peak overshoot %M_p.\nStep 1 (ω_n): ω_n² = 100 → ω_n = 10 rad/s.\nStep 2 (ζ): 2ζω_n = 12 → ζ = 12 / (2 × 10) = 0.6.\nStep 3 (Settling Time): t_s ≈ 4 / (ζω_n) = 4 / (0.6 × 10) = 0.67 seconds.\nStep 4 (Overshoot): %M_p = 100 · e^(-π(0.6)/√(1-0.36)) = 100 · e^(-2.356) ≈ 9.48%.",
        "Quadcopter flight controllers, automotive cruise control, and industrial PID temperature loops.",
        "RHP (non-minimum phase) zeros add +20 dB/dec magnitude like LHP zeros, but add -90° phase LAG like poles!"
    ),
    make_topic(
        "com-all", ["ece"], 3, "comms",
        "AM/FM Modulation, Superheterodyne, PCM & Shannon Capacity",
        "AM BW = 2f_m (max η = 33.3%). FM BW ≈ 2(β+1)f_m. PCM R_b = n·f_s. Capacity C = B·log_2(1 + S/N).",
        "Communication systems transmit information over noisy channels by modulating baseband signals onto high-frequency carriers. Analog systems use Amplitude (AM, DSB-SC, SSB) or Angle (FM, PM) modulation, while digital systems sample and quantize waveforms (PCM) before mapping bits onto constellations (BPSK, QPSK, QAM).\n\nUltimately, Claude Shannon's Channel Capacity Theorem establishes the fundamental theoretical speed limit for error-free communication over any noisy bandlimited channel.",
        [
            "Standard AM (DSB-FC): s(t) = A_c[1 + μ cos(2πf_m t)]cos(2πf_c t). BW = 2f_m, total power P_t = P_c(1 + μ²/2), max efficiency η = 33.3% at μ = 1.",
            "FM & Carson's Rule: Frequency deviation Δf = k_f A_m, modulation index β = Δf / f_m, Carson's BW ≈ 2(β + 1)f_m.",
            "Superheterodyne Receiver: Mixes incoming f_s with f_LO = f_s + f_IF to fixed f_IF (AM: 455 kHz, FM: 10.7 MHz). Image frequency f_im = f_s + 2f_IF must be rejected by the RF preselector.",
            "PCM & Shannon Limit: Bit rate R_b = n · f_s, ideal SQNR = 6.02n + 1.76 dB. Channel Capacity C = B log_2(1 + S/N) bps."
        ],
        ["Modulation", "Bandwidth", "Power / Spectral Efficiency", "Key Advantage"],
        [
            ["AM (DSB-FC)", "2 f_m", "Max η = 33.3% (μ=1)", "Cheap diode envelope detector"],
            ["SSB-SC", "f_m", "100% (no carrier waste)", "Half bandwidth, voice radio"],
            ["FM", "2(β + 1)f_m", "Wideband", "High noise immunity"],
            ["QPSK", "≈ R_b / 2", "2 bits / s / Hz", "2× rate of BPSK at same BER"]
        ],
        ["η_AM = μ² / (2 + μ²)", "BW_FM ≈ 2(β + 1)f_m", "C = B · log_2(1 + S/N) bps"],
        "Problem: An AM superheterodyne receiver (f_IF = 455 kHz, high-side LO) is tuned to f_s = 1000 kHz. Find f_LO and image frequency f_im. Also find Shannon capacity of a 4 kHz channel with SNR = 15.\nStep 1 (Receiver): f_LO = f_s + f_IF = 1000 + 455 = 1455 kHz. Image f_im = f_s + 2 f_IF = 1000 + 910 = 1910 kHz.\nStep 2 (Shannon Capacity): C = 4000 × log_2(1 + 15) = 4000 × log_2(16) = 4000 × 4 = 16,000 bps (16 kbps).",
        "FM broadcasting, cellular 4G/5G, Wi-Fi QAM modems, and deep-space telemetry.",
        "As Bandwidth B → ∞, Shannon capacity does NOT become infinite—it saturates at C_max = 1.44 · (S / N_0)!"
    ),
    make_topic(
        "em-all", ["ece"], 3, "em",
        "Maxwell's Equations, Transmission Lines & Waveguides",
        "η_0 ≈ 377 Ω. Skin depth δ = 1/√(πfμσ). VSWR = (1+|Γ|)/(1-|Γ|). Waveguide TE_10 f_c = c/(2a); no TEM.",
        "At RF and microwave frequencies, circuit dimensions become comparable to wavelength λ, so lumped KVL/KCL breaks down. Maxwell's equations govern how coupled electric (E) and magnetic (H) fields propagate through free space, attenuate inside conductors, reflect on transmission lines, and travel as guided modes inside hollow metallic waveguides.",
        [
            "Maxwell & Plane Waves: ∇×E = -∂B/∂t and ∇×H = J + ∂D/∂t. In free space, |E|/|H| = η_0 = √(μ_0/ε_0) ≈ 377 Ω. In good conductors, wave decays to 1/e at skin depth δ = 1/√(πfμσ).",
            "Transmission Line Reflections: Load mismatch creates reflection Γ = (Z_L - Z_0)/(Z_L + Z_0) and standing waves with VSWR = (1+|Γ|)/(1-|Γ|) = V_max/V_min.",
            "Quarter-Wave (λ/4) Transformer: Lossless λ/4 line inverts impedance (Z_in = Z_0²/Z_L), matching real load Z_L to Z_0 with Z_match = √(Z_0·Z_L).",
            "Rectangular Waveguides (a > b): High-pass filter with cutoff f_c(m,n) = (c/2)√[(m/a)² + (n/b)²]. Dominant mode is TE_10 (λ_c = 2a). TEM cannot exist; v_p · v_g = c²."
        ],
        ["Structure", "Wave / Mode", "Key Formula", "Critical Rule"],
        [
            ["Free Space", "TEM Plane Wave", "η_0 ≈ 120π ≈ 377 Ω", "E ⊥ H ⊥ propagation"],
            ["Good Conductor", "Attenuated Wave", "δ = 1 / √(π f μ σ)", "E leads H by 45°"],
            ["Tx Line (λ/4)", "Standing Wave", "Z_match = √(Z_0 · Z_L)", "V_max & V_min separated by λ/4"],
            ["Rect Waveguide", "TE_10 (Dominant)", "f_c = c / (2a)", "No TEM; lowest TM is TM_11"]
        ],
        ["Γ = (Z_L - Z_0)/(Z_L + Z_0)", "VSWR = (1 + |Γ|)/(1 - |Γ|)", "f_c(TE_10) = c / (2a)"],
        "Problem: A 50 Ω lossless transmission line feeds a 200 Ω resistive antenna. Find Γ, VSWR, Return Loss, and the characteristic impedance Z_match of a λ/4 matching transformer.\nStep 1 (Reflection): Γ = (200 - 50) / (200 + 50) = 150 / 250 = 0.60.\nStep 2 (VSWR): VSWR = (1 + 0.60) / (1 - 0.60) = 1.60 / 0.40 = 4.00.\nStep 3 (Return Loss): RL = -20 log_10(0.60) ≈ 4.44 dB.\nStep 4 (λ/4 Match): Z_match = √(50 × 200) = √10000 = 100 Ω.",
        "High-speed DDR/PCIe PCB impedance matching, coaxial RF cables, and X-band radar waveguides.",
        "TM_10 and TM_01 do NOT exist in a rectangular waveguide—the lowest TM mode is TM_11!"
    ),
    make_topic(
        "ece-micro", ["ece"], 3, "micro",
        "Microprocessors (8085/8086/ARM) & Serial Protocols",
        "8085: 8-bit data, 16-bit addr (64KB). I2C: 2-wire half-duplex. SPI: 4-wire full-duplex. UART: async TX/RX.",
        "Microprocessors and microcontrollers execute stored instructions via fetch-decode-execute cycles, responding to external events through hardware interrupts and communicating with sensors, displays, and memories over parallel and serial buses.",
        [
            "8085 Architecture: 8-bit data bus, 16-bit address bus (2¹⁶ = 64 KB memory). Five hardware interrupts in priority: TRAP (non-maskable) > RST 7.5 > RST 6.5 > RST 5.5 > INTR.",
            "8086 Segmented Memory: 16-bit registers generate a 20-bit physical address (1 MB space): Physical Address = (Segment × 16) + Offset.",
            "UART (Universal Async Rx/Tx): 2 wires (TX, RX), no shared clock; relies on matched baud rate plus start/stop framing bits.",
            "SPI vs I2C: SPI (4 wires: MOSI, MISO, SCLK, SS) is fast and full-duplex; I2C (2 open-drain wires: SDA, SCL) supports up to 127 devices via 7-bit addressing."
        ],
        ["Protocol", "Wires", "Duplex", "Clocking", "Typical Speed"],
        [
            ["UART", "2 (TX, RX)", "Full-Duplex", "Asynchronous (Baud)", "Up to ~1–3 Mbps"],
            ["I2C", "2 (SDA, SCL)", "Half-Duplex", "Synchronous", "100 kHz – 3.4 MHz"],
            ["SPI", "4 (MOSI/MISO/CLK/SS)", "Full-Duplex", "Synchronous", "10 – 50+ MHz"]
        ],
        ["Memory = 2^(Addr_bits) × Word_size", "8086 Phys Addr = (Seg × 16) + Offset"],
        "Problem: In an 8086 microprocessor, Code Segment CS = 2000H and Instruction Pointer IP = 1234H. Calculate the 20-bit physical address.\nStep 1 (Shift Segment): 2000H × 16 (10H) = 20000H.\nStep 2 (Add Offset): 20000H + 1234H = 21234H.",
        "STM32/ARM Cortex-M IoT nodes, automotive CAN/LIN/SPI sensor networks, and industrial controllers.",
        "TRAP in 8085 is BOTH edge- and level-triggered and cannot be disabled by the DI instruction!"
    ),
    make_topic(
        "ece-dsp", ["ece"], 3, "dsp",
        "DFT/FFT, FIR vs IIR Filters & Bilinear Transform",
        "N-point FFT takes O(N log_2 N) vs O(N²) DFT. FIR is always stable & linear-phase; IIR uses Bilinear Transform.",
        "Digital Signal Processing (DSP) replaces bulky analog inductors and capacitors with programmable multiply-accumulate operations. The Fast Fourier Transform (FFT) computes frequency spectra orders of magnitude faster than direct DFT, while FIR and IIR digital filters shape signals with mathematical precision.",
        [
            "DFT vs Radix-2 FFT: Direct N-point DFT needs N² complex multiplications. Radix-2 FFT exploits periodicity/symmetry of twiddle factors W_N^k = e^(-j2πk/N) to reduce multiplications to (N/2) log_2(N).",
            "FIR Filters: Non-recursive (difference equation uses only inputs → poles only at z=0). Always BIBO stable and achieves exact linear phase if impulse response h[n] is symmetric.",
            "IIR Filters: Recursive (uses past outputs → feedback poles). Achieves sharp roll-off with lower filter order, designed from analog prototypes via Bilinear Transform: s = (2/T)(1 - z⁻¹)/(1 + z⁻¹).",
            "Frequency Warping: Bilinear Transform maps the entire jω-axis onto the unit circle without aliasing, introducing non-linear warping ω = (2/T) tan(Ω/2)."
        ],
        ["Filter Type", "Impulse Response", "Stability", "Phase Linearity", "Order Needed"],
        [
            ["FIR", "Finite length (zeros only)", "Always BIBO Stable", "Exact Linear Phase possible", "Higher"],
            ["IIR", "Infinite (poles + zeros)", "Must check |z_pole| < 1", "Non-linear phase", "Much Lower"]
        ],
        ["FFT Mults = (N / 2) log_2(N)", "ω_analog = (2 / T) tan(Ω_digital / 2)"],
        "Problem: Compare complex multiplications for a 1024-point DFT vs Radix-2 FFT.\nStep 1 (Direct DFT): N² = 1024² = 1,048,576 complex multiplications.\nStep 2 (Radix-2 FFT): (N/2) log_2(N) = 512 × 10 = 5,120 complex multiplications.\nSpeedup: 1,048,576 / 5,120 ≈ 204.8× faster!",
        "Active noise-canceling headphones, 5G OFDM FFT blocks, and MP3/AAC audio compression.",
        "To perform linear convolution of lengths N₁ and N₂ using FFT, zero-pad both sequences to N ≥ N₁ + N₂ - 1!"
    ),

    # ==================== ECE YEAR 4 ====================
    make_topic(
        "ece-vlsi", ["ece"], 4, "vlsi",
        "CMOS Inverter, Dynamic Power & Elmore Delay",
        "CMOS static power ≈ 0. Dynamic power P_dyn = α C_L V_DD² f. PMOS pull-up & NMOS pull-down are duals.",
        "Very Large Scale Integration (VLSI) packs billions of MOSFETs onto a single die using Complementary MOS (CMOS) logic. Every CMOS gate pairs a PMOS pull-up network (connected to V_DD) with an NMOS pull-down network (connected to GND) so that in either logic state (0 or 1), one network is completely off.",
        [
            "Zero Static Power: Because either PMOS or NMOS is off in steady state, no direct DC path exists from V_DD to GND (only tiny subthreshold leakage).",
            "Duality & Sizing: Parallel NMOS (OR) corresponds to Series PMOS. Since hole mobility μ_p ≈ μ_n / 2.5, PMOS width W_p is sized ~2.5× W_n for symmetric rise/fall times.",
            "Dynamic Switching Power: Charging/discharging load capacitance C_L at clock frequency f with switching activity α consumes P_dyn = α C_L V_DD² f.",
            "Elmore Delay Model: RC interconnect delay through a tree is τ = Σ R_upstream · C_node."
        ],
        ["CMOS Metric", "Formula", "Design Lever"],
        [
            ["Dynamic Power", "P_dyn = α C_L V_DD² f", "Lowering V_DD gives quadratic savings"],
            ["Short-Circuit Power", "P_sc ∝ t_rise/fall", "Keep input edges sharp"],
            ["Switching Threshold", "V_M ≈ V_DD / 2", "Match β_n = β_p (W_p ≈ 2.5 W_n)"]
        ],
        ["P_dyn = α · C_L · V_DD² · f", "NM_H = V_OH - V_IH   |   NM_L = V_IL - V_OL"],
        "Problem: A CMOS chip consumes 40 mW of dynamic power at V_DD = 1.2 V and f = 1 GHz. If V_DD is scaled down to 0.6 V at the same frequency, find the new dynamic power.\nStep 1 (Scaling Law): P_dyn ∝ V_DD².\nStep 2 (Calculate): P_new = P_old × (V_new / V_old)² = 40 mW × (0.6 / 1.2)² = 40 × 0.25 = 10 mW (75% power saved!).",
        "Apple/ARM mobile SoCs, GPU ASICs, and ultra-low-power biomedical implants.",
        "Dynamic power scales quadratically with V_DD, but lowering V_DD increases gate propagation delay!"
    ),
    make_topic(
        "ece-antenna", ["ece"], 4, "antenna",
        "Antennas, Friis Link Budget, S-Parameters & Radar",
        "Half-wave dipole R_rad ≈ 73 Ω (2.15 dBi). Friis: P_r = P_t G_t G_r (λ / 4πR)². Radar: P_r ∝ 1/R⁴.",
        "Antennas convert guided transmission-line currents into radiating electromagnetic waves. At GHz microwave frequencies, engineers characterize circuits using Scattering Parameters (S-parameters) and design wireless links using the Friis Transmission and Radar Range equations.",
        [
            "Antenna Parameters: Directivity D measures directional focus; Gain G = η · D = 4π A_eff / λ². Half-wave dipole has R_rad ≈ 73 Ω and Gain = 1.64 (2.15 dBi).",
            "Friis Transmission Equation: One-way received power P_r = P_t G_t G_r (λ / 4πR)² drops as 1/R² (6 dB extra path loss per doubling of distance).",
            "Radar Range Equation: Signal travels to target (1/R²) and reflects back (1/R²), so P_r ∝ 1/R⁴ and R_max ∝ (P_t)^(1/4).",
            "S-Parameters: Measured with matched 50 Ω loads (no open/short oscillations). S₁₁ = input reflection (Return Loss = -20 log|S₁₁|); S₂₁ = forward transmission gain."
        ],
        ["Equation / Parameter", "Distance Scaling", "Key Application"],
        [
            ["Friis Link", "P_r ∝ 1 / R² (-6 dB per 2× R)", "Satellites, Wi-Fi, 5G link budgets"],
            ["Radar Range", "P_r ∝ 1 / R⁴ (-12 dB per 2× R)", "77 GHz automotive ADAS, air traffic"],
            ["S-Parameters", "S₁₁ (Refl), S₂₁ (Gain)", "RF amplifiers, filters, VNA testing"]
        ],
        ["P_r = P_t G_t G_r (λ / 4πR)²", "R_max = [ (P_t G² λ² σ) / ((4π)³ P_min) ]^(1/4)"],
        "Problem: Two line-of-sight antennas operate at 2.4 GHz (λ = 0.125 m). If the distance R is doubled from 1 km to 2 km, how many dB does the received power drop? And for a Radar, how much extra transmit power is needed to double max range R_max?\nStep 1 (Friis): Ratio = (1/2)² = 1/4 → 10 log_10(0.25) = -6.02 dB (6 dB extra loss).\nStep 2 (Radar): Since R_max ∝ P_t^(1/4), doubling R_max requires 2⁴ = 16× (+12 dB) more transmit power.",
        "5G massive MIMO base stations, 77 GHz autonomous vehicle radar, and Vector Network Analyzer (VNA) testing.",
        "Doubling frequency f (halving λ) increases Free-Space Path Loss (4πR/λ)² by 6 dB for fixed-gain antennas!"
    ),
    make_topic(
        "ece-optical", ["ece"], 4, "optical",
        "Optical Fiber Dispersion & Satellite Link Budget",
        "Single-mode fiber has 0.2 dB/km loss at 1550 nm (V < 2.405). GEO satellite orbits at 35,786 km (24h period).",
        "Global internet backbones combine ultra-low-loss single-mode optical fibers on land/sea with geostationary (GEO) and low-Earth-orbit (LEO) satellite links across the sky.",
        [
            "Silica Fiber Windows: 850 nm (LED/short-reach), 1310 nm (zero material dispersion), and 1550 nm (minimum attenuation ~0.2 dB/km + EDFA optical amplification).",
            "Single-Mode vs Multi-Mode: Single-mode fiber (core ~9 μm, V-number < 2.405) allows only one guided mode, eliminating intermodal pulse spreading.",
            "Satellite Orbits: GEO orbits at 35,786 km altitude (24-hr period, appears stationary, ~250 ms round-trip latency); LEO (500–1200 km) offers <30 ms latency.",
            "Link Budget: Received Carrier-to-Noise (C/N) = EIRP + G_r/T - FreeSpaceLoss - AtmosLoss - k_B - BW."
        ],
        ["Orbit / Fiber Type", "Altitude / Core Size", "Latency / Loss", "Primary Use"],
        [
            ["Single-Mode Fiber", "~9 μm core (V < 2.405)", "~0.2 dB/km @ 1550 nm", "Long-haul WDM internet"],
            ["GEO Satellite", "35,786 km", "~250 ms RTT", "TV broadcast, weather"],
            ["LEO Satellite", "500 – 1,200 km", "~20 – 35 ms RTT", "Starlink broadband"]
        ],
        ["V = (2π a / λ) · NA < 2.405", "EIRP (dBW) = P_t (dBW) + G_t (dBi)"],
        "Problem: A 60 km single-mode optical fiber link at 1550 nm has attenuation 0.22 dB/km, 4 fusion splices at 0.1 dB each, and 2 connectors at 0.5 dB each. Find total optical link loss.\nStep 1 (Fiber Loss): 60 km × 0.22 dB/km = 13.2 dB.\nStep 2 (Splice + Connector Loss): (4 × 0.1) + (2 × 0.5) = 0.4 + 1.0 = 1.4 dB.\nStep 3 (Total Loss): 13.2 + 1.4 = 14.6 dB.",
        "Subsea transoceanic WDM cables, Starlink LEO internet, and GPS satellite navigation.",
        "Even in single-mode fiber (zero intermodal dispersion), chromatic dispersion still broadens pulses because real lasers have finite spectral width!"
    ),
    make_topic(
        "ece-embedded", ["ece"], 4, "embedded",
        "Embedded Systems, RTOS Scheduling & DMA",
        "Rate Monotonic (RMS) gives higher priority to shorter period. DMA transfers memory without CPU.",
        "Embedded systems run dedicated firmware inside microcontrollers (ARM Cortex-M, ESP32, Automotive ECUs). When multiple sensors, communication stacks, and motor loops must meet strict timing deadlines, a Real-Time Operating System (RTOS) schedules tasks deterministically.",
        [
            "Rate Monotonic Scheduling (RMS): Fixed-priority preemptive scheduler assigning highest priority to the task with shortest period T_i. Schedulable if CPU utilization U = Σ(C_i/T_i) ≤ n(2^(1/n) - 1).",
            "Earliest Deadline First (EDF): Dynamic priority scheduler achieving 100% utilization bound (U ≤ 1.0).",
            "Priority Inversion: Occurs when a low-priority task holds a mutex needed by a high-priority task while a medium-priority task preempts it. Solved by Priority Inheritance.",
            "DMA & Watchdog: Direct Memory Access (DMA) moves ADC/SPI data to RAM without waking the CPU; Watchdog Timer resets the MCU if software freezes."
        ],
        ["Scheduler / Feature", "Priority Type", "Max Utilization Bound", "Key Benefit"],
        [
            ["Rate Monotonic (RMS)", "Static (shortest T_i)", "n(2^(1/n) - 1) → 69.3% as n→∞", "Simple, deterministic"],
            ["EDF", "Dynamic (earliest deadline)", "100% (1.0)", "Optimal CPU usage"],
            ["DMA Controller", "Hardware Bus Master", "0% CPU overhead per byte", "High-speed ADC/audio streaming"]
        ],
        ["U = Σ (C_i / T_i) ≤ n (2^(1/n) - 1)"],
        "Problem: Two periodic RTOS tasks have execution time C and period T: Task 1 (C₁ = 1 ms, T₁ = 4 ms) and Task 2 (C₂ = 2 ms, T₂ = 5 ms). Check RMS schedulability.\nStep 1 (Utilization): U = (1/4) + (2/5) = 0.25 + 0.40 = 0.65 (65%).\nStep 2 (RMS Bound for n=2): 2(2^(1/2) - 1) = 2(1.414 - 1) = 0.828 (82.8%).\nStep 3 (Conclusion): Since 0.65 ≤ 0.828, both tasks are guaranteed to meet all deadlines under RMS!",
        "Automotive ABS/airbag ECUs, drone flight controllers, and FreeRTOS IoT wearables.",
        "Always declare variables shared between an Interrupt Service Routine (ISR) and `main()` as `volatile` in C!"
    ),
    make_topic(
        "ece-wireless", ["ece"], 4, "wireless",
        "Cellular Reuse, Multipath Fading, OFDM & 5G MIMO",
        "Cluster size N = i² + ij + j². OFDM uses Cyclic Prefix to stop ISI. MIMO multiplies capacity by min(N_t, N_r).",
        "Wireless channels suffer from path loss, shadowing, and multipath reflections that cause constructive/destructive fading and Inter-Symbol Interference (ISI). Modern 4G LTE and 5G NR overcome these limits using hexagonal cellular frequency reuse, Orthogonal Frequency Division Multiplexing (OFDM), and Massive MIMO.",
        [
            "Cellular Frequency Reuse: Hexagonal cells grouped into clusters of size N = i² + i·j + j² (valid N: 1, 3, 4, 7, 12...). Co-channel reuse ratio D/R = √(3N).",
            "Multipath & Coherence Bandwidth: Delay spread σ_τ defines coherence bandwidth B_c ≈ 1/(5σ_τ). If signal BW > B_c, frequency-selective fading (ISI) occurs.",
            "OFDM & Cyclic Prefix: Splits high-rate stream across orthogonal narrowband subcarriers (Δf = 1/T_sym) so each sees flat fading, and prepends a Cyclic Prefix > σ_τ to eliminate ISI.",
            "MIMO Spatial Multiplexing: Using N_t transmit and N_r receive antennas multiplies capacity by min(N_t, N_r) in rich scattering."
        ],
        ["Technology", "Key Mechanism", "Formula / Gain"],
        [
            ["Cellular Reuse", "Hexagonal Cluster Size N", "N = i² + ij + j²;  D/R = √(3N)"],
            ["OFDM (4G/5G/Wi-Fi)", "Orthogonal subcarriers + CP", "Δf = 1 / T_sym;  T_CP > σ_τ"],
            ["MIMO", "Multiple TX/RX antennas", "C ≈ min(N_t, N_r) · B · log_2(1 + SNR)"]
        ],
        ["N = i² + i·j + j²", "B_c ≈ 1 / (5 σ_τ)", "C_MIMO ≈ min(N_t, N_r) · B · log_2(1 + SNR)"],
        "Problem: A cellular network uses shift parameters i = 2, j = 1 with cell radius R = 2 km. Find cluster size N and co-channel reuse distance D.\nStep 1 (Cluster Size): N = 2² + (2)(1) + 1² = 4 + 2 + 1 = 7 cells per cluster.\nStep 2 (Reuse Distance): D = R · √(3N) = 2 · √(21) ≈ 2 × 4.58 = 9.17 km.",
        "5G NR smartphones, Wi-Fi 6/7 routers, and cellular tower network planning.",
        "High user velocity v causes Doppler spread f_d = v / λ, leading to fast (time-selective) fading!"
    ),

    # ==================== OTHER BRANCHES (YEAR 2-4) ====================
    make_topic("cse-dsa-1", ["cse"], 2, "cse-dsa", "Asymptotic Complexity, Trees & Graph Shortest Paths", "Balanced BST: O(log n). Merge/QuickSort avg: O(n log n). BFS uses Queue; Dijkstra handles non-negative weights.", "Algorithm analysis measures time and space scaling using Big-O notation. Trees (BST, AVL, Heaps) organize sorted data in O(log n), while graphs model networks solved by BFS, DFS, and Dijkstra.", ["Master Theorem: T(n) = aT(n/b) + Θ(n^d) compares log_b(a) vs d.", "BFS uses Queue (shortest unweighted path); DFS uses Stack (cycle detection, topological sort).", "Dijkstra uses a min-heap for O((V+E) log V) shortest paths when all edge weights ≥ 0."], ["Algorithm", "Time Complexity", "Space", "Notes"],[["Binary Search", "O(log n)", "O(1)", "Requires sorted array"], ["Merge Sort", "O(n log n)", "O(n)", "Stable, guaranteed O(n log n)"], ["Dijkstra", "O((V+E) log V)", "O(V)", "No negative edges"]], ["T(n) = aT(n/b) + Θ(n^d)"], "Solve T(n) = 2T(n/2) + n.\nHere a=2, b=2 → n^(log_2 2) = n¹, matching d=1 → Case 2 → T(n) = Θ(n log n).", "Database B-Tree indexing, Google Maps routing, and compiler syntax trees.", "Dijkstra fails on negative edge weights—use Bellman-Ford O(VE) instead!"),
    make_topic("cse-sys-1", ["cse"], 3, "cse-sys", "OS Deadlocks, Virtual Memory (TLB) & TCP/ACID", "Deadlock requires all 4 Coffman conditions. TCP is reliable (3-way handshake); UDP is connectionless.", "Operating Systems virtualize CPU and RAM using paging and TLBs; DBMS guarantees ACID transactions; Computer Networks layer TCP/IP for reliable end-to-end delivery.", ["4 Deadlock Conditions: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait.", "Virtual Memory: TLB caches page-table entries; Effective Memory Access Time EMAT = h(c+m) + (1-h)(c+2m).", "TCP 3-Way Handshake: SYN → SYN-ACK → ACK establishes reliable flow-controlled streams."], ["Concept", "Key Property", "Example"],[["FIFO vs LRU", "LRU has no Belady's Anomaly", "Page replacement"], ["TCP vs UDP", "TCP: reliable; UDP: fast", "HTTP vs Video streaming"]], ["EMAT = h(c + m) + (1 - h)(c + 2m)"], "TLB hit ratio h = 90%, TLB time c = 10 ns, RAM m = 100 ns.\nEMAT = 0.9(10 + 100) + 0.1(10 + 200) = 99 + 21 = 120 ns.", "Linux kernel, PostgreSQL ACID engines, and web servers.", "Belady's Anomaly (more frames → more page faults) can happen in FIFO, never in LRU!"),
    make_topic("cse-ml-1", ["cse"], 4, "cse-ml", "Gradient Descent, Regularization & CAP Theorem", "CAP: Pick 2 of Consistency, Availability, Partition Tolerance. L1/L2 regularization prevents overfitting.", "Final-year CS combines machine learning optimization (minimizing loss while balancing bias-variance) with fault-tolerant distributed databases.", ["Gradient Descent updates θ := θ - α ∇J(θ).", "L1 (Lasso) induces sparse weights; L2 (Ridge) shrinks weights smoothly.", "CAP Theorem: Under network partition (P), distributed stores pick CP (consistency) or AP (availability)."], ["Metric / Term", "Formula / Meaning", "Use Case"],[["F1 Score", "2·(P·R)/(P + R)", "Imbalanced classification"], ["CP vs AP", "Strong consistency vs High availability", "Distributed DBs"]], ["θ := θ - α ∇J(θ)", "F1 = 2·(P·R)/(P + R)"], "Precision = 0.8, Recall = 0.5 → F1 = 2(0.4)/(1.3) ≈ 0.615.", "Deep learning, recommendation systems, and cloud microservices.", "High accuracy on imbalanced datasets is misleading—always check F1!"),
    make_topic("eee-pwr-1", ["eee"], 2, "eee-pwr", "Transformers, 3-Phase Induction Motors & Power Factor", "Transformer max efficiency when Iron loss = Copper loss. Induction motor slip s = (N_s - N_r)/N_s.", "Transformers step AC voltage via mutual flux, while 3-phase induction motors convert electrical power into mechanical torque via a rotating magnetic field at synchronous speed N_s = 120f/P.", ["Synchronous Speed: N_s = 120 f / P.", "Slip: s = (N_s - N_r) / N_s (rotor spins slightly slower than N_s).", "Transformer max efficiency occurs when core (iron) loss P_i equals variable copper loss x² P_cu."], ["Machine", "Speed / Ratio", "Key Condition"],[["Transformer", "V₁/V₂ = N₁/N₂", "Max η when P_i = P_cu"], ["Induction Motor", "N_r = N_s(1 - s)", "s = 0 at no-load, s = 1 at standstill"]], ["N_s = 120 f / P", "s = (N_s - N_r) / N_s"], "4-pole, 50 Hz motor runs at 1440 rpm.\nN_s = 120×50/4 = 1500 rpm. Slip s = (1500 - 1440)/1500 = 4%.", "Industrial drives, EV traction motors, and grid substations.", "Never open-circuit the secondary of a Current Transformer (CT) while primary current flows!"),
    make_topic("eee-pe-1", ["eee"], 3, "eee-pe", "Buck, Boost Converters & Controlled Rectifiers", "Buck V_o = D·V_in. Boost V_o = V_in/(1-D). 1-phase bridge: V_dc = (2V_m/π) cos(α).", "Switched-mode power converters use inductors, capacitors, and fast MOSFET/IGBT switches to convert DC/AC voltages with >90% efficiency.", ["Inductor Volt-Second Balance: Over one switching period T_s in steady state, average V_L = 0.", "Buck: V_o = D · V_in (step-down). Boost: V_o = V_in / (1 - D) (step-up)."], ["Converter", "Ideal Conversion Ratio", "Voltage Range"],[["Buck", "V_o = D · V_in", "Step-down (0 to V_in)"], ["Boost", "V_o = V_in / (1 - D)", "Step-up (≥ V_in)"]], ["V_o (Buck) = D · V_in", "V_o (Boost) = V_in / (1 - D)"], "Boost converter with V_in = 12 V, D = 0.6.\nV_o = 12 / (1 - 0.6) = 30 V.", "Solar MPPT inverters, laptop adapters, and EV battery chargers.", "Parasitic ESR causes Boost V_o to collapse as D → 1!"),
    make_topic("eee-grid-1", ["eee"], 4, "eee-grid", "Symmetrical Faults, Load Flow & Grid Protection", "Fault current I_f = V_pu / Z_th_pu. Newton-Raphson converges quadratically for large power-flow buses.", "Power system analysis computes bus voltages under steady load flow and peak fault currents during short circuits to size circuit breakers and protective relays.", ["Per-Unit System normalizes all voltages, currents, and impedances to common MVA/kV bases.", "Equal Area Criterion checks transient rotor stability after a transmission fault."], ["Bus Type", "Known Quantities", "Unknowns"],[["Slack Bus", "|V|, δ = 0°", "P, Q"], ["PV (Gen) Bus", "P, |V|", "Q, δ"], ["PQ (Load) Bus", "P, Q", "|V|, δ"]], ["I_f (pu) = E_g / (X_d'' + X_ext)"], "Generator X'' = 0.2 pu at 1.0 pu voltage → I_f = 1.0 / 0.2 = 5.0 pu.", "National power grids, smart microgrids, and substation protection.", "Always convert impedances to a common MVA and kV base before adding!"),
    make_topic("mech-th-1", ["mech"], 2, "mech-thermo", "Laws of Thermodynamics, Carnot & Fluid Mechanics", "Carnot η = 1 - T_L/T_H (Kelvin!). Bernoulli: P/ρg + v²/2g + z = const.", "Thermodynamics governs heat-to-work efficiency and entropy bounds, while fluid mechanics analyzes pressure-velocity tradeoffs and laminar/turbulent pipe flow.", ["1st Law: δQ = dU + δW; 2nd Law: Carnot sets max efficiency η = 1 - T_L/T_H.", "Reynolds Number Re = ρVD/μ (<2000 laminar, >4000 turbulent)."], ["Law / Number", "Formula", "Regime / Meaning"],[["Carnot Efficiency", "1 - T_L / T_H", "Max theoretical efficiency (K)"], ["Reynolds Number", "ρ V D / μ", "<2000 Laminar, >4000 Turbulent"]], ["η_Carnot = 1 - T_L / T_H", "Re = ρ V D / μ"], "Engine between 600 K and 300 K → η = 1 - 300/600 = 50%.", "Gas turbines, HVAC chillers, and aerodynamic pipelines.", "Always convert °C to Kelvin before using Carnot or Ideal Gas laws!"),
    make_topic("mech-som-1", ["mech"], 3, "mech-som", "Strength of Materials, Bending & Mohr's Circle", "Flexure: σ = My/I. Torsion: τ = Tr/J. Euler buckling: P_cr = π²EI / L_eff².", "Strength of Materials relates external forces and moments to internal bending stresses, shaft torsion, and column buckling limits.", ["Max bending moment occurs where shear force V = dM/dx crosses zero.", "Mohr's Circle transforms normal/shear stresses across rotated planes (physical θ → 2θ)."], ["Loading", "Formula", "Critical Location"],[["Bending", "σ = M y / I", "Outer fiber (max y)"], ["Torsion", "τ = T r / J", "Outer surface (r = R)"], ["Buckling", "P_cr = π² E I / L_eff²", "Slender columns"]], ["σ = M y / I", "P_cr = π² E I / L_eff²"], "Simply supported beam (L=4 m) with central 10 kN load → M_max = PL/4 = 10 kN·m.", "Bridge girders, automotive drive shafts, and aerospace frames.", "In Mohr's Circle, physical angle θ corresponds to 2θ on the circle!"),
    make_topic("mech-mfg-1", ["mech"], 4, "mech-mfg", "Heat Transfer (LMTD) & CNC Machining", "Conduction: q = -kA dT/dx. Taylor tool life: V·T^n = C. Counter-flow gives highest LMTD.", "Covers thermal conduction/convection heat exchangers and CNC tool-life optimization.", ["Thermal resistance R_th = L / (kA) adds in series just like electrical resistors."], ["Mode", "Governing Law", "Analogy"],[["Conduction", "q = -k A dT/dx", "Ohm's Law (R_th = L/kA)"], ["Convection", "q = h A (T_s - T_∞)", "Boundary layer"]], ["Q = U · A · ΔT_lm", "V · T^n = C"], "20 mm steel wall (k=50, A=2 m²) → R_th = 0.02 / (50×2) = 0.0002 K/W.", "CPU heatsinks, boilers, and CNC milling.", "Counter-flow heat exchangers can heat cold fluid above hot outlet—impossible in parallel flow!"),
    make_topic("civ-str-1", ["civil"], 2, "civ-struct", "Structural Analysis & Static Determinacy", "2D truss indeterminacy D_s = m + r - 2j. Bending moment max where shear force = 0.", "Structural analysis determines support reactions, truss member forces, and shear/bending diagrams under static and moving loads.", ["Statically determinate structures solve via equilibrium ΣF_x=0, ΣF_y=0, ΣM=0."], ["Structure", "Indeterminacy Formula", "Determinate If"],[["2D Truss", "D_s = m + r - 2j", "D_s = 0"], ["2D Frame", "D_s = 3m + r - 3j", "D_s = 0"]], ["D_s (2D truss) = m + r - 2j"], "2D truss with j=4, m=5, r=3 → D_s = 5 + 3 - 8 = 0 (determinate).", "Steel roof trusses and highway bridges.", "Internal hinges release bending moment (M=0), adding extra equilibrium equations!"),
    make_topic("civ-geo-1", ["civil"], 3, "civ-geo", "Soil Mechanics, Effective Stress & Open Channel Flow", "Effective Stress: σ' = σ - u. Manning's velocity V = (1/n) R^(2/3) S^(1/2).", "Soil shear strength depends on grain-to-grain effective stress σ'; open-channel hydraulics governs canals and spillways.", ["Water carries zero shear stress, so only effective stress σ' = σ - u governs soil bearing capacity."], ["Parameter", "Formula", "Physical Meaning"],[["Porosity", "n = e / (1 + e)", "Void volume / Total volume"], ["Effective Stress", "σ' = σ - u", "Grain-to-grain stress"]], ["σ' = σ - u", "V = (1/n) R^(2/3) S^(1/2)"], "Void ratio e = 0.5 → porosity n = 0.5 / 1.5 = 33.3%.", "Building foundations, earth dams, and irrigation canals.", "Raising the water table reduces effective stress σ' even if total stress σ stays constant!"),
    make_topic("civ-rcc-1", ["civil"], 4, "civ-rcc", "Limit State RCC Design & Highway Pavements", "Under-reinforced RCC fails ductilely (steel yields first). Partial factors: 1.5 concrete, 1.15 steel.", "Final-year civil design ensures ductile reinforced concrete structures and durable highway pavements.", ["Concrete carries compression while steel rebar carries tension; under-reinforced design gives ductile warning."], ["Material", "Partial Safety Factor", "Behavior"],[["Concrete", "1.5", "Strong in compression, brittle"], ["Steel Rebar", "1.15", "Ductile in tension"]], ["M_u = 0.87 f_y A_st d [1 - (A_st f_y)/(b d f_ck)]"], "Concrete f_ck = 25 MPa → design compressive strength = 0.67 × 25 / 1.5 ≈ 11.17 MPa.", "High-rise buildings, flyovers, and expressways.", "Never design over-reinforced beams—they fail suddenly by brittle concrete crushing!")
]

MCQS = [
    {"branches": ["ece","cse","eee","mech","civil"], "subject": "y1-math", "q": "For matrix A = [[4, 1], [2, 3]], what are its eigenvalues?", "options": ["5 and 2", "4 and 3", "6 and 1", "7 and 10"], "ans": 0, "exp": "Trace = 7, Det = 10 → λ² - 7λ + 10 = 0 → λ = 5, 2."},
    {"branches": ["ece"], "subject": "networks", "q": "A DC source (V_th = 12 V, R_th = 4 Ω) feeds R_L. Maximum power delivered to R_L?", "options": ["9 W at 50% efficiency", "18 W at 50% efficiency", "9 W at 100% efficiency", "36 W at 75% efficiency"], "ans": 0, "exp": "P_max = V_th²/(4 R_th) = 144/16 = 9 W at 50% efficiency."},
    {"branches": ["ece"], "subject": "devices", "q": "NMOS has V_th = 1 V, V_GS = 3 V, V_DS = 1.5 V. Operating region?", "options": ["Cutoff", "Triode (Linear)", "Saturation", "Breakdown"], "ans": 1, "exp": "V_ov = 2 V > V_DS (1.5 V) → Triode."},
    {"branches": ["ece"], "subject": "digital", "q": "Minimum 2-input NAND gates to implement a 2-input XOR gate?", "options": ["3", "4", "5", "6"], "ans": 1, "exp": "Exactly 4 two-input NAND gates."},
    {"branches": ["ece"], "subject": "signals", "q": "A 9 kHz cosine sampled at f_s = 12 kHz aliases to:", "options": ["9 kHz", "3 kHz", "6 kHz", "12 kHz"], "ans": 1, "exp": "f_alias = |9 - 12| = 3 kHz."},
    {"branches": ["ece"], "subject": "analog", "q": "Op-amp (GBW = 2 MHz) non-inverting with R_f = 90 kΩ, R_in = 10 kΩ. -3 dB bandwidth?", "options": ["200 kHz", "222 kHz", "180 kHz", "2 MHz"], "ans": 0, "exp": "Gain = 10, f_3dB = 2 MHz / 10 = 200 kHz."},
    {"branches": ["ece"], "subject": "control", "q": "Unity-feedback G(s) = 10 / [s(s + 2)]. Unit step steady-state error?", "options": ["0", "0.1", "0.2", "∞"], "ans": 0, "exp": "Type 1 system has K_p = ∞ → e_ss = 0."},
    {"branches": ["ece"], "subject": "comms", "q": "AM superheterodyne (IF = 455 kHz, high-side LO) tuned to 1000 kHz. Image frequency?", "options": ["1455 kHz", "1910 kHz", "545 kHz", "2000 kHz"], "ans": 1, "exp": "f_im = 1000 + 2(455) = 1910 kHz."},
    {"branches": ["ece"], "subject": "em", "q": "50 Ω line terminated in 150 Ω resistive load. VSWR?", "options": ["1.5", "2.0", "3.0", "4.0"], "ans": 2, "exp": "VSWR = 150 / 50 = 3.0."},
    {"branches": ["ece"], "subject": "vlsi", "q": "Halving V_DD in CMOS reduces dynamic switching power by:", "options": ["2×", "4×", "8×", "No change"], "ans": 1, "exp": "P_dyn ∝ V_DD², so halving V_DD reduces power by 4×."},
    {"branches": ["ece"], "subject": "antenna", "q": "Doubling line-of-sight distance R reduces Friis received power by:", "options": ["3 dB", "6 dB", "12 dB", "2 dB"], "ans": 1, "exp": "P_r ∝ 1/R², so 2× distance = 1/4 power = -6 dB."},
    {"branches": ["cse"], "subject": "cse-dsa", "q": "Algorithm for shortest paths with negative edge weights?", "options": ["Dijkstra", "Bellman-Ford", "Prim's", "BFS"], "ans": 1, "exp": "Bellman-Ford handles negative edge weights in O(VE)."},
    {"branches": ["eee"], "subject": "eee-pwr", "q": "4-pole, 50 Hz induction motor at 1440 rpm. Slip?", "options": ["2%", "4%", "6%", "8%"], "ans": 1, "exp": "N_s = 1500 rpm, slip = (1500-1440)/1500 = 4%."},
    {"branches": ["mech"], "subject": "mech-thermo", "q": "Carnot efficiency between 600 K and 300 K?", "options": ["25%", "50%", "75%", "100%"], "ans": 1, "exp": "1 - 300/600 = 50%."},
    {"branches": ["civil"], "subject": "civ-geo", "q": "Void ratio e = 0.5. Porosity n?", "options": ["25%", "33.3%", "50%", "66.7%"], "ans": 1, "exp": "n = 0.5 / 1.5 = 33.3%."},
]

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extra_topics import EXTRA_TOPICS, EXTRA_MCQS
from rectify_data import RECTIFIED_TOPICS, RECTIFY_MCQS
TOPICS = [RECTIFIED_TOPICS.get(t['id'], t) for t in TOPICS]
TOPICS.extend(EXTRA_TOPICS)
MCQS.extend(EXTRA_MCQS)
MCQS.extend(RECTIFY_MCQS)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CalmStudy Engineering — 10-Mark Exam Answers, Flashcards &amp; Problem Generator</title>
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script src="https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');
    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background-color: #faf9f6;
      color: #1e293b;
    }
    .font-mono, .formula-box {
      font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
    }
    .flashcard-inner {
      transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1);
      transform-style: preserve-3d;
    }
    .flashcard-flipped { transform: rotateY(180deg); }
    .flashcard-face { backface-visibility: hidden; -webkit-backface-visibility: hidden; }
    .flashcard-back { transform: rotateY(180deg); }
    body.dark-mode { background-color: #0f172a; color: #f1f5f9; }
    body.dark-mode header { background-color: rgba(15, 23, 42, 0.92); border-color: #334155; }
    body.dark-mode .bg-white { background-color: #1e293b !important; border-color: #334155 !important; }
    body.dark-mode .bg-stone-50 { background-color: #0f172a !important; border-color: #334155 !important; }
    body.dark-mode .bg-stone-100 { background-color: #334155 !important; color: #e2e8f0 !important; }
    body.dark-mode .text-slate-900 { color: #f8fafc !important; }
    body.dark-mode .text-slate-800 { color: #e2e8f0 !important; }
    body.dark-mode .text-slate-700 { color: #cbd5e1 !important; }
    body.dark-mode .text-slate-600 { color: #94a3b8 !important; }
    body.dark-mode .border-stone-200, body.dark-mode .border-stone-100 { border-color: #334155 !important; }
    body.dark-mode input, body.dark-mode select { background-color: #0f172a !important; color: #f8fafc !important; border-color: #475569 !important; }
    body.dark-mode .bg-teal-50, body.dark-mode .bg-teal-50\/70 { background-color: rgba(19, 78, 74, 0.35) !important; border-color: #115e59 !important; }
    body.dark-mode .bg-amber-50, body.dark-mode .bg-amber-50\/70 { background-color: rgba(120, 53, 15, 0.35) !important; border-color: #92400e !important; }
    body.dark-mode .bg-indigo-50 { background-color: rgba(49, 46, 129, 0.35) !important; border-color: #3730a3 !important; }
    body.dark-mode .bg-emerald-50 { background-color: rgba(6, 78, 59, 0.35) !important; border-color: #065f46 !important; }
    body.dark-mode .text-teal-900, body.dark-mode .text-teal-800 { color: #5eead4 !important; }
    body.dark-mode .text-amber-900, body.dark-mode .text-amber-950, body.dark-mode .text-amber-800 { color: #fcd34d !important; }
    body.dark-mode .text-indigo-900, body.dark-mode .text-indigo-700 { color: #a5b4fc !important; }
    body.dark-mode .text-emerald-900 { color: #6ee7b7 !important; }
    @media print {
      header, #screen-departments, #screen-subjects, #toast-container,
      #topic-nav-bar, #study-mode-tabs, #panel-gist, #panel-flashcards, #panel-practice,
      .no-print { display: none !important; }
      body { background: #ffffff !important; color: #000000 !important; }
      #screen-topic, #panel-10mark, #formula-modal-content {
        display: block !important; border: none !important; box-shadow: none !important; padding: 0 !important;
      }
      .formula-box { background: #f1f5f9 !important; color: #0f172a !important; border: 1px solid #cbd5e1 !important; }
    }
  </style>
</head>
<body class="antialiased min-h-screen flex flex-col">

  <!-- Calm Minimal Header -->
  <header class="sticky top-0 z-30 bg-[#faf9f6]/90 backdrop-blur border-b border-stone-200">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-3 flex flex-wrap items-center justify-between gap-3">
      <button id="home-logo-btn" class="flex items-center gap-2.5 text-left group">
        <div class="w-9 h-9 rounded-xl bg-teal-700 text-white flex items-center justify-center shadow-xs group-hover:bg-teal-800 transition-colors">
          <i data-lucide="book-open-check" class="w-5 h-5"></i>
        </div>
        <div>
          <span class="text-base font-bold text-slate-900 block leading-tight">CalmStudy Engineering</span>
          <span class="text-[11px] text-slate-500 block">10-Mark Exam Answers &bull; 1st to Final Year</span>
        </div>
      </button>

      <div class="flex flex-wrap items-center gap-2">
        <button id="open-planner-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100 flex items-center gap-1.5 transition-colors shadow-2xs">
          <i data-lucide="calendar" class="w-3.5 h-3.5 text-teal-700"></i>
          <span>Exam Planner</span>
        </button>
        <button id="dark-mode-btn" class="px-2.5 py-1.5 rounded-xl text-xs font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100 transition-colors shadow-2xs" title="Toggle Night Mode">🌙</button>
        <button id="pomodoro-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100 flex items-center gap-1.5 transition-colors shadow-2xs">
          <i data-lucide="clock" class="w-3.5 h-3.5 text-teal-700"></i>
          <span id="pomodoro-display">25:00 Focus</span>
        </button>
        <div class="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-xl bg-teal-50 border border-teal-200/70 text-xs font-semibold text-teal-800">
          <span id="global-progress-text">0 Topics Mastered</span>
        </div>
      </div>
    </div>
  </header>

  <div id="toast-container" class="fixed bottom-4 right-4 z-50 flex flex-col gap-2 pointer-events-none"></div>

  <main class="flex-1 max-w-6xl w-full mx-auto px-4 sm:px-6 py-6 sm:py-8">

    <!-- STEP 1: DEPARTMENTS -->
    <section id="screen-departments" class="space-y-8">
      <div class="text-center max-w-2xl mx-auto space-y-2.5 pt-2">
        <span class="inline-block px-3 py-1 rounded-full text-xs font-semibold bg-teal-100/80 text-teal-800">Step 1 of 3 &bull; Take it at your own pace</span>
        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight">Choose Your Engineering Department</h1>
        <p class="text-sm sm:text-base text-slate-600">Select your branch to explore all subjects from 1st year to final year, full 1.5–2 page 10-mark exam answers, short gists, flashcards, and problem/MCQ generators.</p>
      </div>
      <div id="department-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5"></div>
    </section>

    <!-- STEP 2: SUBJECTS & TOPIC SEARCH -->
    <section id="screen-subjects" class="hidden space-y-6">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div class="flex items-center gap-2 text-xs sm:text-sm font-medium text-slate-500">
          <button id="back-to-depts-btn" class="text-teal-700 hover:underline font-semibold flex items-center gap-1">
            <i data-lucide="arrow-left" class="w-4 h-4"></i>
            <span>All Departments</span>
          </button>
          <span>/</span>
          <span id="selected-dept-crumb" class="text-slate-900 font-bold">ECE</span>
        </div>
      </div>

      <div class="bg-white rounded-2xl border border-stone-200 p-4 sm:p-5 shadow-xs space-y-4">
        <div class="relative">
          <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2"></i>
          <input id="subject-search-input" type="text" placeholder="Search any subject or topic (e.g. Network Theory, RLC, MOSFET, Laplace, VLSI)..." class="w-full pl-10 pr-4 py-2.5 text-sm bg-stone-50 border border-stone-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-teal-600 focus:bg-white transition-all" />
        </div>
        <div class="flex flex-wrap items-center justify-between gap-3">
          <div class="flex flex-wrap items-center gap-2">
            <span class="text-xs font-semibold text-slate-500 mr-1">Filter by Year:</span>
            <div id="year-filter-pills" class="flex flex-wrap gap-1.5"></div>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <button id="saved-filter-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-amber-50 text-amber-800 border border-amber-200 hover:bg-amber-100 flex items-center gap-1.5 transition-colors">
              <i data-lucide="bookmark" class="w-3.5 h-3.5"></i>
              <span id="saved-filter-label">Saved Weak Topics (0)</span>
            </button>
            <button id="open-mock-btn" class="px-3.5 py-1.5 rounded-xl text-xs font-bold bg-indigo-600 text-white hover:bg-indigo-700 flex items-center gap-1.5 transition-colors shadow-2xs">
              <i data-lucide="timer" class="w-3.5 h-3.5"></i>
              <span>Timed Mock Test</span>
            </button>
          </div>
        </div>
      </div>

      <div id="subjects-container" class="space-y-6"></div>
    </section>

    <!-- STEP 3: TOPIC STUDY WORKSPACE -->
    <section id="screen-topic" class="hidden space-y-5">
      <div class="bg-white rounded-2xl border border-stone-200 p-3.5 shadow-xs space-y-2.5 no-print">
        <div class="relative">
          <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2"></i>
          <input id="in-topic-search-input" type="text" placeholder="Search &amp; jump to ANY topic or subject in this branch..." class="w-full pl-10 pr-4 py-2 text-xs sm:text-sm bg-stone-50 border border-stone-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-teal-600 focus:bg-white transition-all" />
        </div>
        <div id="in-topic-search-results" class="hidden max-h-56 overflow-y-auto space-y-1.5 pt-1"></div>
        <div id="in-subject-topic-pills" class="flex flex-wrap items-center gap-1.5 pt-0.5"></div>
      </div>

      <div id="topic-nav-bar" class="flex flex-wrap items-center justify-between gap-3">
        <div class="flex flex-wrap items-center gap-2 text-xs sm:text-sm font-medium text-slate-500">
          <button id="topic-back-depts" class="text-teal-700 hover:underline font-semibold">Departments</button>
          <span>/</span>
          <button id="topic-back-subjects" class="text-teal-700 hover:underline font-semibold">Subjects</button>
          <span>/</span>
          <span id="topic-crumb-title" class="text-slate-900 font-bold">Topic</span>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <button id="topic-formula-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100 flex items-center gap-1.5">
            <i data-lucide="sigma" class="w-3.5 h-3.5 text-teal-700"></i>
            <span>Subject Formula Sheet</span>
          </button>
          <button id="topic-bookmark-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-amber-50">☆ Save for Revision</button>
          <button id="topic-master-btn" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition-colors bg-white border border-stone-200 text-slate-700 hover:bg-stone-100">Mark as Mastered</button>
        </div>
      </div>

      <div class="bg-white rounded-2xl border border-stone-200 p-5 sm:p-6 shadow-xs space-y-4">
        <div>
          <span id="topic-meta-badge" class="inline-block px-2.5 py-1 rounded-full text-xs font-semibold bg-teal-50 text-teal-800 border border-teal-200/70">Subject</span>
          <h2 id="topic-heading" class="text-xl sm:text-2xl font-extrabold text-slate-900 mt-2">Topic Title</h2>
        </div>

        <div id="study-mode-tabs" class="flex flex-wrap gap-2 pt-1">
          <button data-study-mode="10mark" class="study-mode-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-teal-700 text-white shadow-2xs flex items-center gap-1.5">
            <i data-lucide="file-text" class="w-4 h-4"></i>
            <span>10-Mark Detailed Answer (1.5–2 Pages)</span>
          </button>
          <button data-study-mode="gist" class="study-mode-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200 flex items-center gap-1.5">
            <i data-lucide="zap" class="w-4 h-4"></i>
            <span>Short &amp; Gist</span>
          </button>
          <button data-study-mode="flashcards" class="study-mode-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200 flex items-center gap-1.5">
            <i data-lucide="layers" class="w-4 h-4"></i>
            <span>Exam Flashcards</span>
          </button>
          <button data-study-mode="practice" class="study-mode-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200 flex items-center gap-1.5">
            <i data-lucide="sparkles" class="w-4 h-4"></i>
            <span>Generate Problems &amp; MCQs</span>
          </button>
        </div>
      </div>

      <div id="panel-10mark" class="study-panel bg-white rounded-2xl border border-stone-200 p-5 sm:p-8 shadow-xs space-y-7"></div>
      <div id="panel-gist" class="study-panel hidden bg-white rounded-2xl border border-stone-200 p-5 sm:p-7 shadow-xs space-y-5"></div>

      <div id="panel-flashcards" class="study-panel hidden space-y-5">
        <div class="bg-white rounded-2xl border border-stone-200 p-4 flex flex-wrap items-center justify-between gap-3 shadow-xs">
          <div class="text-sm font-semibold text-slate-700" id="fc-deck-title">Subject Exam Flashcards</div>
          <div class="flex items-center gap-3">
            <button id="fc-shuffle-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-stone-100 hover:bg-stone-200 text-slate-700 flex items-center gap-1.5">
              <i data-lucide="shuffle" class="w-3.5 h-3.5"></i><span>Shuffle</span>
            </button>
            <span id="fc-counter" class="text-xs font-bold font-mono text-teal-700">1 / 1</span>
          </div>
        </div>
        <div class="max-w-2xl mx-auto">
          <div id="flashcard-stage" class="relative h-72 cursor-pointer select-none" style="perspective: 1200px;">
            <div id="flashcard-inner" class="flashcard-inner relative w-full h-full">
              <div class="flashcard-face absolute inset-0 bg-white rounded-3xl border border-stone-200 shadow-md p-6 sm:p-8 flex flex-col justify-between">
                <div class="flex items-center justify-between"><span id="fc-front-badge" class="px-2.5 py-1 rounded-full text-xs font-bold bg-teal-50 text-teal-800">Topic</span><span class="text-xs text-slate-400">Tap to flip</span></div>
                <div id="fc-front-text" class="text-lg font-bold text-slate-900 text-center my-auto px-2"></div>
                <div class="text-center text-xs text-slate-400">Exam Quick Recall</div>
              </div>
              <div class="flashcard-face flashcard-back absolute inset-0 bg-teal-800 text-white rounded-3xl shadow-md p-6 sm:p-8 flex flex-col justify-between">
                <div class="flex items-center justify-between"><span class="px-2.5 py-1 rounded-full text-xs font-bold bg-white/15 text-white">Key Answer</span><span class="text-xs text-teal-200">Tap to flip back</span></div>
                <div id="fc-back-text" class="text-sm sm:text-base text-teal-50 text-center my-auto leading-relaxed px-2"></div>
                <div id="fc-back-formula" class="text-center font-mono text-xs sm:text-sm text-amber-200 bg-teal-950/50 py-2 px-3 rounded-xl"></div>
              </div>
            </div>
          </div>
          <div class="mt-4 flex items-center justify-between gap-3">
            <button id="fc-prev-btn" class="px-4 py-2 rounded-xl text-sm font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100">Prev</button>
            <button id="fc-gotit-btn" class="px-4 py-2 rounded-xl text-sm font-semibold bg-emerald-600 text-white hover:bg-emerald-700">Got It ✓</button>
            <button id="fc-next-btn" class="px-4 py-2 rounded-xl text-sm font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100">Next</button>
          </div>
        </div>
      </div>

      <div id="panel-practice" class="study-panel hidden space-y-5">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div class="bg-white rounded-2xl border border-stone-200 p-5 sm:p-6 shadow-xs space-y-4">
            <div class="flex items-center justify-between gap-2">
              <div><h3 class="text-base font-bold text-slate-900">Numerical Problem Generator</h3><p class="text-xs text-slate-500">Generates fresh numbers every click</p></div>
              <button id="gen-problem-btn" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-teal-700 text-white hover:bg-teal-800 flex items-center gap-1.5 shrink-0"><i data-lucide="refresh-cw" class="w-3.5 h-3.5"></i><span>New Problem</span></button>
            </div>
            <div id="gen-problem-box" class="p-4 rounded-xl bg-stone-50 border border-stone-200 text-sm text-slate-800 leading-relaxed font-medium"></div>
            <div class="flex flex-wrap gap-2">
              <button id="toggle-hint-btn" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-amber-50 text-amber-800 border border-amber-200 hover:bg-amber-100">Show Hint</button>
              <button id="toggle-sol-btn" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-teal-50 text-teal-800 border border-teal-200 hover:bg-teal-100">Reveal Step-by-Step Solution</button>
            </div>
            <div id="gen-hint-box" class="hidden p-3.5 rounded-xl bg-amber-50/70 border border-amber-200 text-xs text-amber-900"></div>
            <div id="gen-sol-box" class="hidden p-4 rounded-xl bg-teal-50/70 border border-teal-200 text-xs sm:text-sm text-slate-800 leading-relaxed whitespace-pre-wrap"></div>
          </div>

          <div class="bg-white rounded-2xl border border-stone-200 p-5 sm:p-6 shadow-xs space-y-4">
            <div class="flex items-center justify-between gap-2">
              <div><h3 class="text-base font-bold text-slate-900">Exam MCQ Generator</h3><p class="text-xs text-slate-500">Test yourself with instant explanations</p></div>
              <button id="gen-mcq-btn" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-indigo-600 text-white hover:bg-indigo-700 flex items-center gap-1.5 shrink-0"><i data-lucide="shuffle" class="w-3.5 h-3.5"></i><span>Next MCQ</span></button>
            </div>
            <div id="mcq-question-box" class="text-sm font-bold text-slate-900 leading-snug"></div>
            <div id="mcq-options-box" class="space-y-2"></div>
            <div id="mcq-exp-box" class="hidden p-3.5 rounded-xl bg-stone-50 border border-stone-200 text-xs text-slate-700 leading-relaxed"></div>
          </div>
        </div>

        <div class="bg-white rounded-2xl border border-stone-200 p-5 sm:p-6 shadow-xs space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h3 class="text-base font-bold text-slate-900">Custom Homework &amp; PYQ Numerical Solver</h3>
              <p class="text-xs text-slate-500">Enter your own exam or assignment values to get a complete step-by-step solution</p>
            </div>
            <select id="solver-template-select" class="px-3 py-2 rounded-xl text-xs font-semibold bg-stone-50 border border-stone-200 text-slate-800 focus:outline-none focus:ring-2 focus:ring-teal-600">
              <option value="thevenin">Thevenin &amp; Max Power (V_s, R₁, R₂)</option>
              <option value="mosfet">MOSFET Region &amp; I_D (k_n, V_th, V_GS, V_DS)</option>
              <option value="opamp">Op-Amp Gain &amp; Bandwidth (GBW, R_f, R_in)</option>
              <option value="rlc">Series RLC Impedance &amp; PF (V, f, R, L, C)</option>
              <option value="sampling">Sampling &amp; Aliasing (f_sig, f_s)</option>
              <option value="vswr">Tx Line Reflection &amp; VSWR (Z₀, Z_L)</option>
              <option value="shannon">Shannon Capacity (BW, SNR)</option>
              <option value="eigen">2×2 Matrix Eigenvalues (a, b, c, d)</option>
            </select>
          </div>
          <div id="solver-inputs-grid" class="grid grid-cols-2 sm:grid-cols-4 gap-3"></div>
          <div class="flex items-center gap-3">
            <button id="solver-run-btn" class="px-4 py-2 rounded-xl text-xs font-bold bg-teal-700 text-white hover:bg-teal-800 transition-colors">Solve Step-by-Step</button>
          </div>
          <pre id="solver-output-box" class="hidden p-4 rounded-xl bg-teal-50/70 border border-teal-200 text-xs sm:text-sm text-slate-800 leading-relaxed whitespace-pre-wrap font-sans"></pre>
        </div>
      </div>
    </section>

    <!-- CRAM-NIGHT FORMULA SHEET MODAL -->
    <div id="formula-modal" class="hidden fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">
      <div class="bg-white rounded-2xl border border-stone-200 max-w-3xl w-full max-h-[85vh] flex flex-col shadow-xl">
        <div class="px-5 py-4 border-b border-stone-200 flex items-center justify-between gap-3 no-print">
          <div>
            <h3 id="formula-modal-title" class="text-base font-extrabold text-slate-900">Subject Formula Sheet</h3>
            <p class="text-xs text-slate-500">All key equations &amp; 1-line gists on one cram-night page</p>
          </div>
          <div class="flex items-center gap-2">
            <button id="formula-print-btn" class="px-3 py-1.5 rounded-xl text-xs font-bold bg-teal-700 text-white hover:bg-teal-800">Print / Save PDF</button>
            <button id="formula-close-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200">Close</button>
          </div>
        </div>
        <div id="formula-modal-content" class="p-5 overflow-y-auto space-y-4"></div>
      </div>
    </div>

    <!-- TIMED MOCK TEST MODAL -->
    <div id="mock-modal" class="hidden fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">
      <div class="bg-white rounded-2xl border border-stone-200 max-w-2xl w-full max-h-[88vh] flex flex-col shadow-xl">
        <div class="px-5 py-4 border-b border-stone-200 flex items-center justify-between gap-3">
          <div>
            <h3 id="mock-modal-title" class="text-base font-extrabold text-slate-900">Timed Department Mock Test</h3>
            <p class="text-xs text-slate-500">Test yourself under exam timing with instant score &amp; review</p>
          </div>
          <div class="flex items-center gap-2.5">
            <span id="mock-timer-badge" class="px-3 py-1 rounded-xl text-xs font-bold font-mono bg-amber-50 text-amber-800 border border-amber-200">10:00</span>
            <button id="mock-close-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200">Exit</button>
          </div>
        </div>
        <div id="mock-modal-body" class="p-5 overflow-y-auto space-y-4"></div>
      </div>
    </div>

    <!-- EXAM COUNTDOWN PLANNER MODAL -->
    <div id="planner-modal" class="hidden fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">
      <div class="bg-white rounded-2xl border border-stone-200 max-w-xl w-full max-h-[85vh] flex flex-col shadow-xl">
        <div class="px-5 py-4 border-b border-stone-200 flex items-center justify-between gap-3">
          <div>
            <h3 class="text-base font-extrabold text-slate-900">Exam Countdown &amp; Study Streak</h3>
            <p id="planner-streak-label" class="text-xs text-teal-700 font-semibold">🔥 1-Day Study Streak • Plan your semester exams</p>
          </div>
          <button id="planner-close-btn" class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200">Close</button>
        </div>
        <div class="p-5 overflow-y-auto space-y-4">
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
            <select id="planner-subj-select" class="sm:col-span-2 px-3 py-2 rounded-xl text-xs font-semibold bg-stone-50 border border-stone-200 text-slate-800"></select>
            <input id="planner-date-input" type="date" class="px-3 py-2 rounded-xl text-xs font-semibold bg-stone-50 border border-stone-200 text-slate-800"/>
          </div>
          <button id="planner-add-btn" class="w-full py-2 rounded-xl text-xs font-bold bg-teal-700 text-white hover:bg-teal-800">Add Exam Countdown</button>
          <div id="planner-list-box" class="space-y-2"></div>
        </div>
      </div>
    </div>
  </main>

  <script>
    const DEPARTMENTS = __DEPARTMENTS__;
    const SUBJECTS = __SUBJECTS__;
    const TOPICS = __TOPICS__;
    const MCQS = __MCQS__;

    function generateProblemForTopic(topic) {
      const rand = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
      const subj = topic.subject;

      if (subj === 'networks') {
        const vth = rand(2, 6) * 6, r1 = rand(2, 8), r2 = r1, rth = r1 / 2, pmax = (vth / 2) ** 2 / (4 * rth);
        return {
          q: `A ${vth} V DC source in series with R₁ = ${r1} Ω and a shunt resistor R₂ = ${r2} Ω feeds a variable load R_L. Find R_L for maximum power transfer and P_max.`,
          hint: `Find V_th = ${vth} × R₂/(R₁ + R₂), then R_th = R₁ || R₂, and P_max = V_th² / (4 R_th).`,
          sol: `1) V_th = ${vth} × (${r2} / (${r1} + ${r2})) = ${vth / 2} V.\n2) R_th = ${r1} || ${r2} = ${rth} Ω.\n3) Set R_L = R_th = ${rth} Ω.\n4) P_max = (${vth / 2})² / (4 × ${rth}) = ${pmax.toFixed(2)} W.`
        };
      }
      if (subj === 'devices') {
        const vth = 1, vgs = rand(2, 5), vds = rand(1, 6), kn = rand(1, 4), vov = vgs - vth, isSat = vds >= vov;
        const id = isSat ? 0.5 * kn * vov * vov : kn * (vov * vds - 0.5 * vds * vds);
        return {
          q: `An n-channel MOSFET has k_n = ${kn} mA/V², V_th = ${vth} V, V_GS = ${vgs} V, and V_DS = ${vds} V. Determine its operating region and drain current I_D.`,
          hint: `Compute V_ov = V_GS - V_th and compare with V_DS.`,
          sol: `1) V_ov = ${vgs} - ${vth} = ${vov} V.\n2) ${isSat ? `V_DS (${vds} V) ≥ V_ov (${vov} V) → Saturation` : `V_DS (${vds} V) < V_ov (${vov} V) → Triode`}.\n3) I_D = ${id.toFixed(2)} mA.`
        };
      }
      if (subj === 'analog') {
        const gbw = rand(1, 5), rin = 10, rf = rand(2, 9) * 10, gain = 1 + rf / rin, bw = (gbw * 1000) / gain;
        return {
          q: `An ideal op-amp with GBW = ${gbw} MHz is wired as a non-inverting amplifier with R_f = ${rf} kΩ and R_in = ${rin} kΩ. Find closed-loop gain and -3 dB bandwidth.`,
          hint: `A_CL = 1 + R_f/R_in, and f_3dB = GBW / A_CL.`,
          sol: `1) A_CL = 1 + (${rf} / ${rin}) = ${gain}.\n2) f_3dB = ${gbw} MHz / ${gain} = ${bw.toFixed(1)} kHz.`
        };
      }
      if (subj === 'signals' || subj === 'dsp') {
        const fs = rand(8, 16), f = fs + rand(2, 5);
        let fa = Math.abs(f - fs);
        if (fa > fs / 2) fa = Math.abs(f - 2 * fs);
        return {
          q: `A cosine signal of frequency f = ${f} kHz is sampled at f_s = ${fs} kHz. Does aliasing occur, and what is the alias frequency?`,
          hint: `Compare f_s with 2f, then compute |f - k·f_s| ≤ f_s/2.`,
          sol: `1) Nyquist rate = ${2 * f} kHz > f_s (${fs} kHz) → Aliasing occurs.\n2) f_alias = |${f} - ${fs}| = ${fa} kHz.`
        };
      }
      if (subj === 'comms') {
        const bw = rand(2, 8), snr = [7, 15, 31, 63][rand(0, 3)], cap = bw * Math.log2(1 + snr);
        return {
          q: `A channel has bandwidth B = ${bw} kHz and linear SNR = ${snr}. Calculate the Shannon-Hartley capacity C.`,
          hint: `Use C = B · log_2(1 + S/N).`,
          sol: `C = ${bw} kHz × log_2(1 + ${snr}) = ${bw} × ${Math.log2(1 + snr)} = ${cap} kbps.`
        };
      }
      if (subj === 'em' || subj === 'antenna') {
        const z0 = 50, zl = [100, 150, 200, 250][rand(0, 3)], gamma = Math.abs((zl - z0) / (zl + z0)), vswr = (1 + gamma) / (1 - gamma);
        return {
          q: `A lossless Z_0 = ${z0} Ω line is terminated in Z_L = ${zl} Ω. Find |Γ| and VSWR.`,
          hint: `Γ = (Z_L - Z_0)/(Z_L + Z_0) and VSWR = (1 + |Γ|)/(1 - |Γ|).`,
          sol: `1) |Γ| = ${gamma.toFixed(3)}.\n2) VSWR = ${vswr.toFixed(2)}.`
        };
      }
      const ex = topic.example || topic.gist || '';
      return { q: ex.split('\n')[0], hint: `Apply: ${topic.formulas[0] || ''}`, sol: ex };
    }

    const STORAGE_KEY = 'calmstudy_eng_v3';
    const PYQ_TAGS = ['Asked 6x in Sem Exams', 'High-Weightage 10M', 'GATE + Sem Favorite', 'Repeated PYQ'];
    const subjTopicIdx = {};
    TOPICS.forEach((t, i) => {
      subjTopicIdx[t.subject] = (subjTopicIdx[t.subject] || 0) + 1;
      if (!t.unit) t.unit = Math.min(5, subjTopicIdx[t.subject]);
      if (!t.pyq) t.pyq = PYQ_TAGS[i % PYQ_TAGS.length];
    });

    let state = {
      screen: 'departments', deptId: 'ece', yearFilter: 'all', savedOnly: false, searchQuery: '',
      topicId: TOPICS[0].id, studyMode: '10mark', mastered: [], bookmarks: [],
      fcDeck: [], fcIndex: 0, fcFlipped: false, currentProblem: null,
      mcqPool: [], mcqIdx: 0, mcqAnswered: false
    };

    function loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (raw) {
          const p = JSON.parse(raw);
          state.mastered = Array.isArray(p.mastered) ? p.mastered : [];
          state.bookmarks = Array.isArray(p.bookmarks) ? p.bookmarks : [];
        }
      } catch (e) {}
    }
    function saveState() {
      try { localStorage.setItem(STORAGE_KEY, JSON.stringify({ mastered: state.mastered, bookmarks: state.bookmarks })); } catch (e) {}
    }
    function showToast(msg) {
      const c = document.getElementById('toast-container'), t = document.createElement('div');
      t.className = 'bg-slate-900 text-white px-4 py-2.5 rounded-xl shadow-lg text-xs font-semibold transition-all duration-300';
      t.textContent = msg; c.appendChild(t);
      setTimeout(() => { t.style.opacity = '0'; setTimeout(() => t.remove(), 300); }, 2000);
    }
    function updateProgress() {
      document.getElementById('global-progress-text').textContent = `${state.mastered.length} Mastered • ${state.bookmarks.length} Saved`;
      const lbl = document.getElementById('saved-filter-label');
      if (lbl) lbl.textContent = `Saved Weak Topics (${state.bookmarks.length})`;
    }
    function showScreen(name) {
      state.screen = name;
      ['departments', 'subjects', 'topic'].forEach(s => document.getElementById(`screen-${s}`).classList.toggle('hidden', s !== name));
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function renderDepartments() {
      const grid = document.getElementById('department-grid');
      grid.innerHTML = DEPARTMENTS.map(d => {
        const subjCount = SUBJECTS.filter(s => s.branches.includes(d.id)).length;
        return `
          <button data-dept="${d.id}" class="dept-card text-left bg-white rounded-2xl border border-stone-200 p-6 shadow-xs hover:shadow-md hover:border-teal-400 transition-all group flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-3">
                <span class="px-3 py-1 rounded-xl text-xs font-bold text-white ${d.accent}">${d.short}</span>
                <span class="text-xs font-semibold text-slate-400">${subjCount} Subjects &bull; Yr 1–4</span>
              </div>
              <h2 class="text-lg font-extrabold text-slate-900 group-hover:text-teal-700 transition-colors">${d.name}</h2>
              <p class="text-xs sm:text-sm text-slate-600 mt-2 leading-relaxed">${d.desc}</p>
            </div>
            <div class="mt-5 pt-3 border-t border-stone-100 text-xs font-bold text-teal-700 flex items-center gap-1">
              <span>Explore ${d.short} Subjects</span><span class="group-hover:translate-x-1 transition-transform">&rarr;</span>
            </div>
          </button>`;
      }).join('');
      grid.querySelectorAll('.dept-card').forEach(btn => btn.addEventListener('click', () => {
        state.deptId = btn.dataset.dept; state.yearFilter = 'all'; state.searchQuery = '';
        document.getElementById('subject-search-input').value = '';
        renderSubjectsScreen(); showScreen('subjects');
      }));
    }

    function renderSubjectsScreen() {
      const dept = DEPARTMENTS.find(d => d.id === state.deptId);
      document.getElementById('selected-dept-crumb').textContent = `${dept.name} (${dept.short})`;
      const yearPills = document.getElementById('year-filter-pills');
      const years = [{ id: 'all', label: 'All Years' }, { id: 1, label: '1st Year' }, { id: 2, label: '2nd Year' }, { id: 3, label: '3rd Year' }, { id: 4, label: '4th Year' }];
      yearPills.innerHTML = years.map(y => `<button data-yr="${y.id}" class="yr-pill px-3 py-1.5 rounded-xl text-xs font-semibold transition-all ${String(state.yearFilter) === String(y.id) ? 'bg-teal-700 text-white' : 'bg-stone-100 text-slate-700 hover:bg-stone-200'}">${y.label}</button>`).join('');
      yearPills.querySelectorAll('.yr-pill').forEach(btn => btn.addEventListener('click', () => { state.yearFilter = btn.dataset.yr === 'all' ? 'all' : parseInt(btn.dataset.yr, 10); renderSubjectsScreen(); }));

      const q = state.searchQuery.trim().toLowerCase();
      const deptSubjects = SUBJECTS.filter(s => s.branches.includes(state.deptId) && (state.yearFilter === 'all' || s.year === state.yearFilter));
      const container = document.getElementById('subjects-container');
      const yearGroups = [1, 2, 3, 4].filter(yr => state.yearFilter === 'all' || state.yearFilter === yr);
      let html = '';

      yearGroups.forEach(yr => {
        const yrSubjs = deptSubjects.filter(s => s.year === yr);
        const cards = yrSubjs.map(s => {
          const allSubjTopics = TOPICS.filter(t => t.subject === s.id && t.branches.includes(state.deptId));
          const matchedTopics = allSubjTopics.filter(t => {
            const matchQ = !q || s.name.toLowerCase().includes(q) || t.title.toLowerCase().includes(q) || t.gist.toLowerCase().includes(q);
            const matchSaved = !state.savedOnly || state.bookmarks.includes(t.id);
            return matchQ && matchSaved;
          });
          if ((q || state.savedOnly) && matchedTopics.length === 0) return '';
          return `
            <div class="bg-white rounded-2xl border border-stone-200 p-5 shadow-xs space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <h3 class="text-base font-bold text-slate-900">${s.name}</h3>
                  <span class="text-[11px] font-semibold text-slate-400">Year ${yr} &bull; ${matchedTopics.length} Topics</span>
                </div>
                <button data-subj="${s.id}" class="open-formula-btn px-2.5 py-1 rounded-lg text-[11px] font-bold bg-teal-50 text-teal-800 border border-teal-200 hover:bg-teal-100 transition-colors">Formula Sheet</button>
              </div>
              <div class="space-y-2">
                ${matchedTopics.map(t => {
                  const done = state.mastered.includes(t.id);
                  const saved = state.bookmarks.includes(t.id);
                  return `<div class="flex items-stretch gap-1.5">
                    <button data-topic="${t.id}" class="open-topic-btn flex-1 text-left px-3.5 py-2.5 rounded-xl bg-stone-50 hover:bg-teal-50 border border-stone-200/80 hover:border-teal-300 transition-all flex items-center justify-between gap-2">
                      <div>
                        <span class="text-xs sm:text-sm font-semibold text-slate-800 block">${t.title}</span>
                        <span class="text-[10px] font-semibold text-slate-500">Unit ${t.unit} &bull; <span class="text-amber-700">${t.pyq}</span></span>
                      </div>
                      <span class="text-xs font-bold ${done ? 'text-emerald-600' : 'text-teal-700'} shrink-0">${done ? '✓ Mastered' : 'Study →'}</span>
                    </button>
                    <button data-bm="${t.id}" title="Save for Revision" class="toggle-bm-btn px-2.5 rounded-xl border ${saved ? 'bg-amber-50 border-amber-300 text-amber-700' : 'bg-stone-50 border-stone-200 text-slate-400 hover:text-amber-600'} text-xs font-bold">${saved ? '★' : '☆'}</button>
                  </div>`;
                }).join('')}
              </div>
            </div>`;
        }).filter(Boolean).join('');
        if (cards) {
          html += `<div class="space-y-3"><h2 class="text-sm font-extrabold uppercase tracking-wider text-teal-800 flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-teal-600"></span><span>${yr === 1 ? '1st Year (Foundations)' : yr === 2 ? '2nd Year (Core Basics)' : yr === 3 ? '3rd Year (Core Specialization)' : '4th Year (Final Year)'}</span></h2><div class="grid grid-cols-1 md:grid-cols-2 gap-4">${cards}</div></div>`;
        }
      });

      container.innerHTML = html || `<div class="bg-white rounded-2xl border border-stone-200 p-8 text-center text-sm text-slate-500">No subjects or topics match "${state.searchQuery}".</div>`;
      container.querySelectorAll('.open-topic-btn').forEach(btn => btn.addEventListener('click', () => openTopic(btn.dataset.topic)));
      container.querySelectorAll('.open-formula-btn').forEach(btn => btn.addEventListener('click', () => openFormulaSheet(btn.dataset.subj)));
      container.querySelectorAll('.toggle-bm-btn').forEach(btn => btn.addEventListener('click', () => {
        const id = btn.dataset.bm;
        if (state.bookmarks.includes(id)) state.bookmarks = state.bookmarks.filter(x => x !== id);
        else { state.bookmarks.push(id); showToast('Saved to Weak Topics'); }
        saveState(); updateProgress(); renderSubjectsScreen();
      }));
    }

    function openTopic(topicId) {
      state.topicId = topicId; state.studyMode = '10mark';
      const t = TOPICS.find(x => x.id === topicId);
      const subj = SUBJECTS.find(s => s.id === t.subject);
      const dept = DEPARTMENTS.find(d => d.id === state.deptId);

      document.getElementById('topic-back-subjects').textContent = dept.short;
      document.getElementById('topic-crumb-title').textContent = subj.name;
      document.getElementById('topic-meta-badge').textContent = `Year ${t.year} • ${subj.name}`;
      document.getElementById('topic-heading').textContent = t.title;

      const subjTopics = TOPICS.filter(x => x.subject === t.subject);
      const deptTopics = TOPICS.filter(x => x.branches.includes(state.deptId));
      const fcSource = subjTopics.length >= 2 ? subjTopics : deptTopics;
      state.fcDeck = fcSource.map(x => ({ subjectName: SUBJECTS.find(s => s.id === x.subject).name, front: `${x.title}: Core principle & key formula?`, back: x.gist, formula: x.formulas[0] || '' }));
      state.fcIndex = 0; state.fcFlipped = false;
      document.getElementById('fc-deck-title').textContent = `${subj.name} — Exam Revision Flashcards`;

      loadNewProblem(t);
      state.mcqPool = MCQS.filter(m => m.subject === t.subject || m.branches.includes(state.deptId));
      state.mcqIdx = 0;
      renderMCQ();
      document.getElementById('in-topic-search-input').value = '';
      document.getElementById('in-topic-search-results').classList.add('hidden');
      const pillsBox = document.getElementById('in-subject-topic-pills');
      const sameSubjTopics = TOPICS.filter(x => x.subject === t.subject && x.branches.includes(state.deptId));
      pillsBox.innerHTML = `<span class="text-[11px] font-bold text-slate-500 mr-1">All ${subj.name} Topics (${sameSubjTopics.length}):</span>` +
        sameSubjTopics.map(x => `<button data-jump="${x.id}" class="in-subj-pill px-2.5 py-1 rounded-lg text-xs font-semibold transition-colors ${x.id === t.id ? 'bg-teal-700 text-white' : 'bg-stone-100 text-slate-700 hover:bg-teal-50 hover:text-teal-800'}">${x.title}</button>`).join('');
      pillsBox.querySelectorAll('.in-subj-pill').forEach(b => b.addEventListener('click', () => openTopic(b.dataset.jump)));

      renderTopicPanels(t);
      switchStudyMode('10mark');
      showScreen('topic');
    }

    function renderTopicPanels(t) {
      const isMastered = state.mastered.includes(t.id);
      const mBtn = document.getElementById('topic-master-btn');
      mBtn.textContent = isMastered ? '✓ Mastered' : 'Mark as Mastered';
      mBtn.className = isMastered ? 'px-3.5 py-1.5 rounded-xl text-xs font-bold bg-emerald-600 text-white' : 'px-3.5 py-1.5 rounded-xl text-xs font-bold bg-white border border-stone-200 text-slate-700 hover:bg-stone-100';

      const introParas = t.intro.split('\n\n').map(p => `<p class="text-sm text-slate-700 leading-relaxed">${p}</p>`).join('');
      const tableHtml = t.tableHeaders && t.tableRows ? `
        <div class="space-y-2.5">
          <h3 class="text-base font-extrabold text-slate-900">3. Characteristics &amp; Comparison Matrix</h3>
          <div class="overflow-x-auto rounded-xl border border-stone-200">
            <table class="w-full text-xs sm:text-sm text-left">
              <thead class="bg-stone-100 text-slate-800 font-bold"><tr>${t.tableHeaders.map(h => `<th class="px-4 py-2.5">${h}</th>`).join('')}</tr></thead>
              <tbody class="divide-y divide-stone-200 bg-white">${t.tableRows.map(r => `<tr>${r.map(c => `<td class="px-4 py-2.5 text-slate-700">${c}</td>`).join('')}</tr>`).join('')}</tbody>
            </table>
          </div>
        </div>` : '';

      const isSaved = state.bookmarks.includes(t.id);
      const bBtn = document.getElementById('topic-bookmark-btn');
      bBtn.textContent = isSaved ? '★ Saved for Revision' : '☆ Save for Revision';
      bBtn.className = isSaved ? 'px-3 py-1.5 rounded-xl text-xs font-bold bg-amber-100 border border-amber-300 text-amber-900' : 'px-3 py-1.5 rounded-xl text-xs font-semibold bg-white border border-stone-200 text-slate-700 hover:bg-amber-50';

      document.getElementById('panel-10mark').innerHTML = `
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-stone-100 pb-3">
          <div class="flex flex-wrap items-center gap-2">
            <span class="text-xs font-bold uppercase tracking-wider text-teal-700">University 10-Mark Exam Answer (1.5–2 Pages)</span>
            <span class="px-2 py-0.5 rounded-full text-[11px] font-bold bg-amber-50 text-amber-800 border border-amber-200">Unit ${t.unit} &bull; ${t.pyq}</span>
          </div>
          <button id="print-10m-btn" class="no-print px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-900 text-white hover:bg-slate-800 flex items-center gap-1.5">
            <span>Save / Print PDF</span>
          </button>
        </div>

        <div class="space-y-2.5">
          <h3 class="text-base font-extrabold text-slate-900">1. Introduction &amp; Formal Definition</h3>
          ${introParas}
        </div>

        <div class="space-y-2.5">
          <h3 class="text-base font-extrabold text-slate-900">2. Physical Principle &amp; Step-by-Step Derivation</h3>
          <ol class="space-y-2.5">
            ${t.derivation.map((s, i) => `<li class="flex items-start gap-3 text-sm text-slate-700 bg-stone-50 p-3.5 rounded-xl border border-stone-200/70"><span class="w-6 h-6 rounded-full bg-teal-100 text-teal-800 text-xs font-bold flex items-center justify-center shrink-0">${i + 1}</span><span class="leading-relaxed">${s}</span></li>`).join('')}
          </ol>
        </div>

        ${tableHtml}

        <div class="space-y-2.5">
          <h3 class="text-base font-extrabold text-slate-900">4. Important Equations &amp; Formulas</h3>
          <div class="space-y-2">${t.formulas.map(f => `<div class="formula-box text-xs sm:text-sm bg-slate-900 text-teal-300 px-4 py-2.5 rounded-xl overflow-x-auto">${f}</div>`).join('')}</div>
        </div>

        <div class="p-5 rounded-xl bg-teal-50/70 border border-teal-200 space-y-2">
          <h3 class="text-base font-extrabold text-teal-900">5. Complete Worked Numerical Problem</h3>
          <pre class="text-xs sm:text-sm text-slate-800 leading-relaxed whitespace-pre-wrap font-sans">${t.example}</pre>
        </div>

        ${getDiagramAndLabHtml(t)}

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-stone-50 border border-stone-200 space-y-1">
            <h3 class="text-sm font-extrabold text-slate-900">6. Practical Engineering Applications</h3>
            <p class="text-xs sm:text-sm text-slate-700 leading-relaxed">${t.apps}</p>
          </div>
          <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-1">
            <h3 class="text-sm font-extrabold text-amber-900">7. Exam Pitfalls &amp; Key Tips</h3>
            <p class="text-xs sm:text-sm text-amber-950 leading-relaxed">${t.pitfalls}</p>
          </div>
        </div>
      `;
      document.getElementById('print-10m-btn').addEventListener('click', () => window.print());
      attachLabListeners(t);

      document.getElementById('panel-gist').innerHTML = `
        <div class="p-5 rounded-2xl bg-amber-50 border border-amber-200 space-y-2">
          <div class="flex items-center justify-between gap-2">
            <div class="text-xs font-bold uppercase tracking-wider text-amber-800">&#9889; Quick Gist (Last-Minute Revision)</div>
            <button id="gist-listen-btn" class="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-amber-200/80 text-amber-950 hover:bg-amber-300">🔊 Listen</button>
          </div>
          <p class="text-base text-slate-900 font-medium leading-relaxed">${t.gist}</p>
        </div>
        <div>
          <h4 class="text-xs font-bold uppercase tracking-wider text-slate-500 mb-2">Must-Remember Formulas</h4>
          <div class="space-y-1.5">${t.formulas.map(f => `<div class="formula-box text-xs sm:text-sm bg-slate-900 text-teal-300 px-4 py-2.5 rounded-xl overflow-x-auto">${f}</div>`).join('')}</div>
        </div>
        <div class="p-4 rounded-xl bg-stone-50 border border-stone-200 space-y-2.5">
          <h4 class="text-xs font-bold uppercase tracking-wider text-teal-800">Part-A: 2-Mark Short University Questions</h4>
          <div class="space-y-2 text-xs sm:text-sm text-slate-700">
            <div class="p-3 rounded-lg bg-white border border-stone-200"><strong>Q1. Define the core principle of ${t.title.split('&')[0].trim()}.</strong><br/>${t.intro.split('.')[0]}.</div>
            <div class="p-3 rounded-lg bg-white border border-stone-200"><strong>Q2. State two practical applications &amp; one key exam precaution.</strong><br/>Applications: ${t.apps} Precaution: ${t.pitfalls}</div>
          </div>
        </div>
      `;
      document.getElementById('gist-listen-btn').addEventListener('click', () => {
        try {
          if (!('speechSynthesis' in window)) { showToast('Voice playback unavailable in this browser'); return; }
          window.speechSynthesis.cancel();
          const u = new SpeechSynthesisUtterance(`${t.title}. ${t.gist}. Key tip: ${t.pitfalls}`);
          u.rate = 1.0;
          window.speechSynthesis.speak(u);
          showToast('Reading revision summary aloud');
        } catch (e) {}
      });

      renderFlashcard();
    }

    function switchStudyMode(mode) {
      state.studyMode = mode;
      document.querySelectorAll('.study-panel').forEach(p => p.classList.add('hidden'));
      document.getElementById(`panel-${mode}`).classList.remove('hidden');
      document.querySelectorAll('.study-mode-btn').forEach(btn => {
        const active = btn.dataset.studyMode === mode;
        btn.className = active ? 'study-mode-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-teal-700 text-white shadow-2xs flex items-center gap-1.5' : 'study-mode-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-stone-100 text-slate-700 hover:bg-stone-200 flex items-center gap-1.5';
      });
    }

    function renderFlashcard() {
      const deck = state.fcDeck; if (!deck.length) return;
      if (state.fcIndex >= deck.length) state.fcIndex = 0; if (state.fcIndex < 0) state.fcIndex = deck.length - 1;
      const card = deck[state.fcIndex];
      document.getElementById('fc-counter').textContent = `${state.fcIndex + 1} / ${deck.length}`;
      document.getElementById('fc-front-badge').textContent = card.subjectName;
      document.getElementById('fc-front-text').textContent = card.front;
      document.getElementById('fc-back-text').textContent = card.back;
      document.getElementById('fc-back-formula').textContent = card.formula;
      document.getElementById('flashcard-inner').classList.toggle('flashcard-flipped', state.fcFlipped);
    }

    function loadNewProblem(topic) {
      state.currentProblem = generateProblemForTopic(topic);
      document.getElementById('gen-problem-box').textContent = state.currentProblem.q;
      document.getElementById('gen-hint-box').textContent = state.currentProblem.hint;
      document.getElementById('gen-sol-box').textContent = state.currentProblem.sol;
      document.getElementById('gen-hint-box').classList.add('hidden');
      document.getElementById('gen-sol-box').classList.add('hidden');
    }

    function renderMCQ() {
      if (!state.mcqPool.length) return;
      if (state.mcqIdx >= state.mcqPool.length) state.mcqIdx = 0;
      const m = state.mcqPool[state.mcqIdx]; state.mcqAnswered = false;
      document.getElementById('mcq-question-box').textContent = m.q;
      document.getElementById('mcq-exp-box').classList.add('hidden');
      const opts = document.getElementById('mcq-options-box');
      opts.innerHTML = m.options.map((o, i) => `<button data-i="${i}" class="mcq-opt w-full text-left px-3.5 py-2.5 rounded-xl border border-stone-200 bg-stone-50 hover:bg-indigo-50 hover:border-indigo-300 text-xs sm:text-sm font-medium text-slate-800 transition-all"><span class="font-bold text-indigo-700 mr-1.5">${String.fromCharCode(65 + i)}.</span>${o}</button>`).join('');
      opts.querySelectorAll('.mcq-opt').forEach(btn => btn.addEventListener('click', () => {
        if (state.mcqAnswered) return; state.mcqAnswered = true;
        const choice = parseInt(btn.dataset.i, 10);
        opts.querySelectorAll('.mcq-opt').forEach((b, idx) => {
          b.disabled = true;
          if (idx === m.ans) b.className = 'mcq-opt w-full text-left px-3.5 py-2.5 rounded-xl border border-emerald-500 bg-emerald-50 text-xs sm:text-sm font-bold text-emerald-900';
          else if (idx === choice) b.className = 'mcq-opt w-full text-left px-3.5 py-2.5 rounded-xl border border-rose-400 bg-rose-50 text-xs sm:text-sm font-medium text-rose-900';
        });
        const exp = document.getElementById('mcq-exp-box');
        exp.innerHTML = `<strong class="${choice === m.ans ? 'text-emerald-700' : 'text-rose-700'}">${choice === m.ans ? 'Correct!' : 'Incorrect.'}</strong> ${m.exp}`;
        exp.classList.remove('hidden');
      }));
    }

    let timerSeconds = 25 * 60, timerRunning = false, timerInterval = null;
    function toggleTimer() {
      if (timerRunning) { clearInterval(timerInterval); timerRunning = false; showToast('Focus timer paused'); }
      else {
        timerRunning = true; showToast('25-min calm focus started');
        timerInterval = setInterval(() => {
          timerSeconds--;
          if (timerSeconds <= 0) { clearInterval(timerInterval); timerRunning = false; timerSeconds = 25 * 60; showToast('Great session! Take a 5-min breather.'); }
          document.getElementById('pomodoro-display').textContent = `${String(Math.floor(timerSeconds / 60)).padStart(2, '0')}:${String(timerSeconds % 60).padStart(2, '0')} Focus`;
        }, 1000);
      }
    }


    function getDiagramAndLabHtml(t) {
      const s = t.subject;
      let svg = '';
      let lab = '';
      if (s === 'networks' || s === 'y1-beee') {
        svg = `<svg viewBox="0 0 360 130" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="110" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <circle cx="55" cy="65" r="18" fill="#fff" stroke="#0f766e" stroke-width="2"/>
          <text x="55" y="69" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">V_th</text>
          <line x1="55" y1="47" x2="55" y2="28" stroke="#334155" stroke-width="2"/>
          <line x1="55" y1="28" x2="105" y2="28" stroke="#334155" stroke-width="2"/>
          <polyline points="105,28 112,20 122,36 132,20 142,36 152,20 158,28" fill="none" stroke="#0f766e" stroke-width="2"/>
          <text x="132" y="17" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">R_th / Z_th</text>
          <line x1="158" y1="28" x2="250" y2="28" stroke="#334155" stroke-width="2"/>
          <circle cx="215" cy="28" r="3" fill="#0f766e"/><text x="215" y="19" text-anchor="middle" font-size="10" fill="#0f766e">A</text>
          <polyline points="250,28 250,45 242,52 258,62 242,72 258,82 250,89 250,102" fill="none" stroke="#4338ca" stroke-width="2"/>
          <text x="278" y="68" font-size="11" font-weight="700" fill="#4338ca">R_L</text>
          <line x1="55" y1="83" x2="55" y2="102" stroke="#334155" stroke-width="2"/>
          <line x1="55" y1="102" x2="250" y2="102" stroke="#334155" stroke-width="2"/>
          <circle cx="215" cy="102" r="3" fill="#0f766e"/><text x="215" y="115" text-anchor="middle" font-size="10" fill="#0f766e">B</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex items-center justify-between text-xs font-bold text-slate-700">
            <span>Interactive Lab: Max Power Transfer (V_th = 12 V, R_th = 4 Ω)</span>
            <span id="lab-rl-readout" class="text-teal-700 font-mono">R_L = 4 Ω → P_L = 9.00 W (50% eff)</span>
          </div>
          <input id="lab-rl-slider" type="range" min="1" max="16" value="4" step="1" class="w-full accent-teal-700"/>
        </div>`;
      } else if (s === 'devices' || s === 'vlsi') {
        svg = `<svg viewBox="0 0 360 130" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="110" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <line x1="45" y1="100" x2="320" y2="100" stroke="#334155" stroke-width="1.5"/>
          <line x1="45" y1="100" x2="45" y2="20" stroke="#334155" stroke-width="1.5"/>
          <path d="M45 100 Q90 42 150 42 L310 40" fill="none" stroke="#0f766e" stroke-width="2.5"/>
          <path d="M45 100 Q85 68 130 68 L310 66" fill="none" stroke="#6366f1" stroke-width="2"/>
          <path d="M45 100 Q110 38 150 42" fill="none" stroke="#d97706" stroke-dasharray="4 3" stroke-width="1.5"/>
          <text x="190" y="34" font-size="10" font-weight="700" fill="#0f766e">Saturation (V_DS ≥ V_GS - V_th)</text>
          <text x="68" y="55" font-size="9" font-weight="700" fill="#d97706">Triode</text>
          <text x="315" y="114" text-anchor="end" font-size="10" fill="#334155">V_DS (V)</text>
          <text x="38" y="25" text-anchor="end" font-size="10" fill="#334155">I_D</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex flex-wrap items-center justify-between gap-2 text-xs font-bold text-slate-700">
            <span>Interactive Lab: MOSFET Operating Point (V_th = 1 V, k_n = 2 mA/V²)</span>
            <span id="lab-mos-readout" class="text-teal-700 font-mono">Saturation • I_D = 4.00 mA</span>
          </div>
          <div class="grid grid-cols-2 gap-3 text-[11px] text-slate-600">
            <label>V_GS (<span id="lab-vgs-val">3.0</span> V)<input id="lab-vgs-slider" type="range" min="0.5" max="5" value="3" step="0.5" class="w-full accent-teal-700"/></label>
            <label>V_DS (<span id="lab-vds-val">3.0</span> V)<input id="lab-vds-slider" type="range" min="0.5" max="6" value="3" step="0.5" class="w-full accent-indigo-600"/></label>
          </div>
        </div>`;
      } else if (s === 'analog' || s === 'control') {
        svg = `<svg viewBox="0 0 360 130" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="110" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <line x1="40" y1="30" x2="320" y2="30" stroke="#cbd5e1" stroke-dasharray="3 3"/>
          <polyline points="40,30 150,30 290,95" fill="none" stroke="#0f766e" stroke-width="2.5"/>
          <circle cx="150" cy="30" r="4" fill="#d97706"/>
          <text x="155" y="24" font-size="10" font-weight="700" fill="#d97706">Corner ω_c (-3 dB)</text>
          <text x="230" y="58" font-size="10" font-weight="700" fill="#0f766e">-20 dB / dec</text>
          <text x="45" y="24" font-size="10" fill="#334155">|H(jω)| dB</text>
          <text x="315" y="112" text-anchor="end" font-size="10" fill="#334155">log₁₀(ω)</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex items-center justify-between text-xs font-bold text-slate-700">
            <span>Interactive Lab: Op-Amp Gain-Bandwidth Tradeoff (GBW = 2 MHz)</span>
            <span id="lab-op-readout" class="text-teal-700 font-mono">Gain = 10× → BW = 200.0 kHz</span>
          </div>
          <input id="lab-op-slider" type="range" min="1" max="50" value="10" step="1" class="w-full accent-teal-700"/>
        </div>`;
      } else if (s === 'digital') {
        svg = `<svg viewBox="0 0 360 120" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="100" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <rect x="35" y="34" width="60" height="52" rx="6" fill="#fff" stroke="#0f766e" stroke-width="2"/>
          <text x="65" y="57" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">D-FF</text>
          <text x="65" y="72" text-anchor="middle" font-size="9" fill="#64748b">Q⁺ = D</text>
          <polyline points="35,70 43,64 35,58" fill="none" stroke="#334155" stroke-width="1.5"/>
          <line x1="95" y1="50" x2="145" y2="50" stroke="#334155" stroke-width="2"/>
          <rect x="145" y="34" width="80" height="52" rx="6" fill="#0f766e"/>
          <text x="185" y="57" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">Next-State</text>
          <text x="185" y="72" text-anchor="middle" font-size="9" fill="#ccfbf1">K-Map Logic</text>
          <line x1="225" y1="60" x2="295" y2="60" stroke="#4338ca" stroke-width="2"/>
          <text x="302" y="64" font-size="11" font-weight="700" fill="#4338ca">Y_out</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex items-center justify-between text-xs font-bold text-slate-700">
            <span>Interactive 2-Var K-Map (Click cells to toggle 0/1)</span>
            <span id="lab-kmap-out" class="text-teal-700 font-mono">F(A,B) = A'B + AB = B</span>
          </div>
          <div class="grid grid-cols-2 gap-2 max-w-[160px]" id="lab-kmap-grid">
            <button data-cell="0" class="kmap-cell py-1.5 rounded-lg border text-xs font-bold bg-stone-100 text-slate-700">00: 0</button>
            <button data-cell="1" class="kmap-cell py-1.5 rounded-lg border text-xs font-bold bg-teal-700 text-white">01: 1</button>
            <button data-cell="2" class="kmap-cell py-1.5 rounded-lg border text-xs font-bold bg-stone-100 text-slate-700">10: 0</button>
            <button data-cell="3" class="kmap-cell py-1.5 rounded-lg border text-xs font-bold bg-teal-700 text-white">11: 1</button>
          </div>
        </div>`;
      } else if (s === 'signals' || s === 'dsp' || s === 'comms' || s === 'wireless') {
        svg = `<svg viewBox="0 0 360 120" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="100" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <line x1="35" y1="88" x2="325" y2="88" stroke="#334155" stroke-width="1.5"/>
          <path d="M50,88 L50,35 L110,88 M110,88 L170,35 L230,88 M230,88 L290,35 L320,62" fill="none" stroke="#0f766e" stroke-width="2"/>
          <text x="80" y="28" text-anchor="middle" font-size="9" font-weight="700" fill="#0f766e">Baseband</text>
          <text x="170" y="28" text-anchor="middle" font-size="9" font-weight="700" fill="#4338ca">f_s Replica</text>
          <text x="290" y="28" text-anchor="middle" font-size="9" font-weight="700" fill="#d97706">2f_s Replica</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex flex-wrap items-center justify-between gap-2 text-xs font-bold text-slate-700">
            <span>Interactive Lab: Nyquist Sampling &amp; Aliasing Check</span>
            <span id="lab-nyq-readout" class="text-teal-700 font-mono">f_s = 12 kHz ≥ 2×5 → No Aliasing</span>
          </div>
          <div class="grid grid-cols-2 gap-3 text-[11px] text-slate-600">
            <label>Signal f (<span id="lab-fsig-val">5</span> kHz)<input id="lab-fsig-slider" type="range" min="1" max="15" value="5" class="w-full accent-teal-700"/></label>
            <label>Sampling f_s (<span id="lab-fs-val">12</span> kHz)<input id="lab-fs-slider" type="range" min="4" max="24" value="12" class="w-full accent-indigo-600"/></label>
          </div>
        </div>`;
      } else if (s === 'em' || s === 'antenna') {
        svg = `<svg viewBox="0 0 360 120" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="100" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <path d="M40,45 Q70,25 100,45 T160,45 T220,45 T280,45" fill="none" stroke="#0f766e" stroke-width="2"/>
          <path d="M40,75 Q70,95 100,75 T160,75 T220,75 T280,75" fill="none" stroke="#0f766e" stroke-width="2" stroke-dasharray="4 2"/>
          <line x1="285" y1="28" x2="285" y2="92" stroke="#4338ca" stroke-width="3"/>
          <text x="308" y="64" font-size="10" font-weight="700" fill="#4338ca">Z_L</text>
          <text x="160" y="102" text-anchor="middle" font-size="9" font-weight="700" fill="#334155">Standing Wave Envelope (VSWR = V_max / V_min)</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex items-center justify-between text-xs font-bold text-slate-700">
            <span>Interactive Lab: Tx Line Matching (Z₀ = 50 Ω)</span>
            <span id="lab-vswr-readout" class="text-teal-700 font-mono">Z_L = 150 Ω → |Γ| = 0.500, VSWR = 3.00</span>
          </div>
          <input id="lab-zl-slider" type="range" min="25" max="250" value="150" step="25" class="w-full accent-teal-700"/>
        </div>`;
      } else if (s.startsWith('eee-')) {
        svg = `<svg viewBox="0 0 360 120" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="100" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <polyline points="40,85 40,35 140,35 140,85 210,85 210,35 310,35" fill="none" stroke="#d97706" stroke-width="2.5"/>
          <text x="90" y="28" text-anchor="middle" font-size="10" font-weight="700" fill="#d97706">ON (D · T_s)</text>
          <text x="175" y="98" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">OFF ((1 - D) · T_s)</text>
        </svg>`;
        lab = `<div class="mt-3 p-3.5 rounded-xl bg-white border border-stone-200 space-y-2 no-print">
          <div class="flex items-center justify-between text-xs font-bold text-slate-700">
            <span>Interactive Lab: Buck / Boost Converter (V_in = 12 V)</span>
            <span id="lab-pe-readout" class="text-teal-700 font-mono">D = 0.50 → Buck = 6.0 V | Boost = 24.0 V</span>
          </div>
          <input id="lab-d-slider" type="range" min="10" max="85" value="50" step="5" class="w-full accent-amber-600"/>
        </div>`;
      } else if (s.startsWith('mech-') || s.startsWith('civ-')) {
        svg = `<svg viewBox="0 0 360 120" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="100" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <line x1="55" y1="55" x2="305" y2="55" stroke="#334155" stroke-width="4"/>
          <polygon points="55,55 45,73 65,73" fill="#0f766e"/>
          <polygon points="305,55 295,73 315,73" fill="#0f766e"/>
          <line x1="180" y1="22" x2="180" y2="50" stroke="#e11d48" stroke-width="2.5"/>
          <polygon points="180,53 175,44 185,44" fill="#e11d48"/>
          <text x="180" y="18" text-anchor="middle" font-size="10" font-weight="700" fill="#e11d48">Load P / UDL w</text>
          <text x="180" y="95" text-anchor="middle" font-size="10" font-weight="700" fill="#0f766e">Span L • Max Moment at Midspan</text>
        </svg>`;
      } else {
        svg = `<svg viewBox="0 0 360 120" class="w-full max-w-md mx-auto">
          <rect x="10" y="10" width="340" height="100" rx="10" fill="#faf9f6" stroke="#e7e5e4"/>
          <rect x="28" y="38" width="84" height="44" rx="8" fill="#ffffff" stroke="#0f766e" stroke-width="2"/>
          <text x="70" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Input / Model</text>
          <line x1="112" y1="60" x2="138" y2="60" stroke="#334155" stroke-width="2"/>
          <rect x="138" y="34" width="92" height="52" rx="8" fill="#0f766e"/>
          <text x="184" y="57" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">Core Principle</text>
          <text x="184" y="72" text-anchor="middle" font-size="9" fill="#ccfbf1">Governing Law</text>
          <line x1="230" y1="60" x2="256" y2="60" stroke="#334155" stroke-width="2"/>
          <rect x="256" y="38" width="78" height="44" rx="8" fill="#ffffff" stroke="#4338ca" stroke-width="2"/>
          <text x="295" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="#4338ca">Output / Bound</text>
        </svg>`;
      }
      return `
        <div class="p-4 rounded-xl bg-stone-50 border border-stone-200 space-y-2">
          <div class="flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-slate-900">Exam Diagram to Sketch on Paper</h3>
            <span class="text-[11px] font-semibold text-teal-700">Draw neatly for +2 bonus presentation marks</span>
          </div>
          ${svg}
          ${lab}
        </div>`;
    }

    function attachLabListeners(t) {
      const rlSlider = document.getElementById('lab-rl-slider');
      if (rlSlider) {
        rlSlider.addEventListener('input', () => {
          const rl = parseFloat(rlSlider.value), rth = 4, vth = 12;
          const p = (vth * vth * rl) / ((rth + rl) ** 2), eff = (rl / (rth + rl)) * 100;
          document.getElementById('lab-rl-readout').textContent = `R_L = ${rl} Ω → P_L = ${p.toFixed(2)} W (${eff.toFixed(0)}% eff)`;
        });
      }
      const vgsS = document.getElementById('lab-vgs-slider'), vdsS = document.getElementById('lab-vds-slider');
      if (vgsS && vdsS) {
        const updMos = () => {
          const vgs = parseFloat(vgsS.value), vds = parseFloat(vdsS.value), vth = 1, kn = 2;
          document.getElementById('lab-vgs-val').textContent = vgs.toFixed(1);
          document.getElementById('lab-vds-val').textContent = vds.toFixed(1);
          const vov = vgs - vth;
          let reg = 'Cutoff', id = 0;
          if (vov > 0) {
            if (vds >= vov) { reg = 'Saturation'; id = 0.5 * kn * vov * vov; }
            else { reg = 'Triode'; id = kn * (vov * vds - 0.5 * vds * vds); }
          }
          document.getElementById('lab-mos-readout').textContent = `${reg} • I_D = ${id.toFixed(2)} mA`;
        };
        vgsS.addEventListener('input', updMos);
        vdsS.addEventListener('input', updMos);
      }
      const opS = document.getElementById('lab-op-slider');
      if (opS) {
        opS.addEventListener('input', () => {
          const g = parseFloat(opS.value), bw = 2000 / g;
          document.getElementById('lab-op-readout').textContent = `Gain = ${g}× → BW = ${bw.toFixed(1)} kHz`;
        });
      }
      const kmapGrid = document.getElementById('lab-kmap-grid');
      if (kmapGrid) {
        const vals = [0, 1, 0, 1];
        const names = ["A'B'", "A'B", "AB'", "AB"];
        kmapGrid.querySelectorAll('.kmap-cell').forEach(btn => btn.addEventListener('click', () => {
          const idx = parseInt(btn.dataset.cell, 10);
          vals[idx] = vals[idx] ? 0 : 1;
          btn.textContent = `${['00','01','10','11'][idx]}: ${vals[idx]}`;
          btn.className = vals[idx] ? 'kmap-cell py-1.5 rounded-lg border text-xs font-bold bg-teal-700 text-white' : 'kmap-cell py-1.5 rounded-lg border text-xs font-bold bg-stone-100 text-slate-700';
          const terms = vals.map((v, i) => v ? names[i] : null).filter(Boolean);
          document.getElementById('lab-kmap-out').textContent = terms.length === 4 ? 'F(A,B) = 1' : terms.length ? `F(A,B) = ${terms.join(' + ')}` : 'F(A,B) = 0';
        }));
      }
      const fsigS = document.getElementById('lab-fsig-slider'), fsS = document.getElementById('lab-fs-slider');
      if (fsigS && fsS) {
        const updNyq = () => {
          const fsig = parseInt(fsigS.value, 10), fs = parseInt(fsS.value, 10);
          document.getElementById('lab-fsig-val').textContent = fsig;
          document.getElementById('lab-fs-val').textContent = fs;
          const k = Math.round(fsig / fs), fa = Math.abs(fsig - k * fs);
          document.getElementById('lab-nyq-readout').textContent = fs >= 2 * fsig ? `f_s = ${fs} kHz ≥ 2×${fsig} → No Aliasing` : `ALIASING! f_alias = ${fa} kHz`;
        };
        fsigS.addEventListener('input', updNyq);
        fsS.addEventListener('input', updNyq);
      }
      const zlS = document.getElementById('lab-zl-slider');
      if (zlS) {
        zlS.addEventListener('input', () => {
          const zl = parseFloat(zlS.value), z0 = 50, g = Math.abs((zl - z0) / (zl + z0)), vswr = (1 + g) / (1 - g);
          document.getElementById('lab-vswr-readout').textContent = `Z_L = ${zl} Ω → |Γ| = ${g.toFixed(3)}, VSWR = ${vswr.toFixed(2)}`;
        });
      }
      const dS = document.getElementById('lab-d-slider');
      if (dS) {
        dS.addEventListener('input', () => {
          const d = parseFloat(dS.value) / 100, buck = 12 * d, boost = 12 / (1 - d);
          document.getElementById('lab-pe-readout').textContent = `D = ${d.toFixed(2)} → Buck = ${buck.toFixed(1)} V | Boost = ${boost.toFixed(1)} V`;
        });
      }
    }

    function openFormulaSheet(subjId) {
      const subj = SUBJECTS.find(s => s.id === subjId);
      const topics = TOPICS.filter(t => t.subject === subjId);
      document.getElementById('formula-modal-title').textContent = `${subj.name} — Cram-Night Formula Sheet`;
      document.getElementById('formula-modal-content').innerHTML = topics.map(t => `
        <div class="p-4 rounded-xl bg-stone-50 border border-stone-200 space-y-2">
          <div class="flex items-center justify-between gap-2">
            <h4 class="text-sm font-bold text-slate-900">${t.title}</h4>
            <span class="text-[11px] font-semibold text-teal-700">Unit ${t.unit}</span>
          </div>
          <p class="text-xs text-slate-600">${t.gist}</p>
          <div class="space-y-1.5">${t.formulas.map(f => `<div class="formula-box text-xs bg-slate-900 text-teal-300 px-3 py-2 rounded-lg">${f}</div>`).join('')}</div>
        </div>
      `).join('');
      document.getElementById('formula-modal').classList.remove('hidden');
    }

    let mockInterval = null, mockSeconds = 600, mockQuestions = [], mockAnswers = {};
    function openMockTest() {
      const dept = DEPARTMENTS.find(d => d.id === state.deptId);
      const pool = MCQS.filter(m => m.branches.includes(state.deptId));
      mockQuestions = [...pool].sort(() => Math.random() - 0.5).slice(0, 8);
      mockAnswers = {};
      mockSeconds = 600;
      document.getElementById('mock-modal-title').textContent = `${dept.short} Timed Mock Test (${mockQuestions.length} Questions)`;
      if (mockInterval) clearInterval(mockInterval);
      mockInterval = setInterval(() => {
        mockSeconds--;
        if (mockSeconds <= 0) { clearInterval(mockInterval); submitMockTest(); return; }
        document.getElementById('mock-timer-badge').textContent = `${String(Math.floor(mockSeconds / 60)).padStart(2, '0')}:${String(mockSeconds % 60).padStart(2, '0')}`;
      }, 1000);
      renderMockBody(false);
      document.getElementById('mock-modal').classList.remove('hidden');
    }
    function renderMockBody(submitted) {
      const body = document.getElementById('mock-modal-body');
      let score = 0;
      if (submitted) mockQuestions.forEach((m, i) => { if (mockAnswers[i] === m.ans) score++; });
      body.innerHTML = (submitted ? `<div class="p-4 rounded-xl bg-teal-50 border border-teal-200 text-center space-y-1"><div class="text-lg font-extrabold text-teal-900">Score: ${score} / ${mockQuestions.length}</div><p class="text-xs text-teal-700">Review full explanations below</p></div>` : '') +
        mockQuestions.map((m, i) => `
          <div class="p-4 rounded-xl bg-stone-50 border border-stone-200 space-y-2.5">
            <div class="text-xs sm:text-sm font-bold text-slate-900">Q${i + 1}. ${m.q}</div>
            <div class="space-y-1.5">
              ${m.options.map((o, oi) => {
                const picked = mockAnswers[i] === oi;
                let cls = 'bg-white border-stone-200 text-slate-800';
                if (submitted) {
                  if (oi === m.ans) cls = 'bg-emerald-50 border-emerald-500 text-emerald-900 font-bold';
                  else if (picked) cls = 'bg-rose-50 border-rose-400 text-rose-900';
                } else if (picked) cls = 'bg-indigo-50 border-indigo-500 text-indigo-900 font-bold';
                return `<button data-qi="${i}" data-oi="${oi}" ${submitted ? 'disabled' : ''} class="mock-opt w-full text-left px-3 py-2 rounded-lg border text-xs ${cls}">${String.fromCharCode(65 + oi)}. ${o}</button>`;
              }).join('')}
            </div>
            ${submitted ? `<div class="text-xs text-slate-600 pt-1"><strong>Explanation:</strong> ${m.exp}</div>` : ''}
          </div>`).join('') +
        (!submitted ? `<button id="mock-submit-btn" class="w-full py-2.5 rounded-xl text-sm font-bold bg-indigo-600 text-white hover:bg-indigo-700">Submit Mock Test</button>` : '');
      if (!submitted) {
        body.querySelectorAll('.mock-opt').forEach(b => b.addEventListener('click', () => {
          mockAnswers[parseInt(b.dataset.qi, 10)] = parseInt(b.dataset.oi, 10);
          renderMockBody(false);
        }));
        const subBtn = document.getElementById('mock-submit-btn');
        if (subBtn) subBtn.addEventListener('click', submitMockTest);
      }
    }
    function submitMockTest() {
      if (mockInterval) { clearInterval(mockInterval); mockInterval = null; }
      renderMockBody(true);
    }

    const SOLVER_FIELDS = {
      thevenin: [['vs', 'Source V_s (V)', 24], ['r1', 'Series R₁ (Ω)', 6], ['r2', 'Shunt R₂ (Ω)', 6]],
      mosfet: [['kn', 'k_n (mA/V²)', 2], ['vth', 'V_th (V)', 1], ['vgs', 'V_GS (V)', 3], ['vds', 'V_DS (V)', 4]],
      opamp: [['gbw', 'GBW (MHz)', 2], ['rf', 'R_f (kΩ)', 90], ['rin', 'R_in (kΩ)', 10]],
      rlc: [['v', 'V_rms (V)', 230], ['f', 'Freq f (Hz)', 50], ['r', 'R (Ω)', 30], ['l', 'L (mH)', 127.3], ['c', 'C (μF)', 159.2]],
      sampling: [['fsig', 'Signal f (kHz)', 9], ['fs', 'Sampling f_s (kHz)', 12]],
      vswr: [['z0', 'Line Z₀ (Ω)', 50], ['zl', 'Load Z_L (Ω)', 150]],
      shannon: [['bw', 'Bandwidth B (kHz)', 4], ['snr', 'Linear SNR (S/N)', 15]],
      eigen: [['a', 'A[0,0]', 4], ['b', 'A[0,1]', 1], ['c', 'A[1,0]', 2], ['d', 'A[1,1]', 3]]
    };
    function renderSolverInputs() {
      const tpl = document.getElementById('solver-template-select').value;
      const fields = SOLVER_FIELDS[tpl] || [];
      document.getElementById('solver-inputs-grid').innerHTML = fields.map(([k, lbl, def]) => `
        <label class="block text-xs font-semibold text-slate-600">${lbl}
          <input id="sol-in-${k}" type="number" step="any" value="${def}" class="mt-1 w-full px-3 py-2 rounded-xl bg-stone-50 border border-stone-200 text-sm text-slate-900 focus:outline-none focus:ring-2 focus:ring-teal-600"/>
        </label>`).join('');
      document.getElementById('solver-output-box').classList.add('hidden');
    }
    function runCustomSolver() {
      const tpl = document.getElementById('solver-template-select').value;
      const val = k => parseFloat(document.getElementById(`sol-in-${k}`).value) || 0;
      let out = '';
      if (tpl === 'thevenin') {
        const vs = val('vs'), r1 = val('r1'), r2 = val('r2');
        const vth = vs * r2 / (r1 + r2 || 1), rth = (r1 * r2) / (r1 + r2 || 1), pmax = (vth * vth) / (4 * (rth || 1));
        out = `Step 1 (V_th): V_th = ${vs} × (${r2} / (${r1} + ${r2})) = ${vth.toFixed(3)} V\nStep 2 (R_th): R_th = ${r1} || ${r2} = ${rth.toFixed(3)} Ω\nStep 3 (Max Power Transfer): Set R_L = R_th = ${rth.toFixed(3)} Ω\nP_max = V_th² / (4 R_th) = ${pmax.toFixed(3)} W (at 50% efficiency).`;
      } else if (tpl === 'mosfet') {
        const kn = val('kn'), vth = val('vth'), vgs = val('vgs'), vds = val('vds'), vov = vgs - vth;
        if (vov <= 0) out = `V_GS (${vgs} V) ≤ V_th (${vth} V) → MOSFET is in CUTOFF (I_D = 0 mA).`;
        else if (vds >= vov) out = `Step 1: V_ov = ${vgs} - ${vth} = ${vov.toFixed(2)} V.\nStep 2: V_DS (${vds} V) ≥ V_ov (${vov.toFixed(2)} V) → SATURATION Region.\nStep 3: I_D = 0.5 × ${kn} × (${vov.toFixed(2)})² = ${(0.5 * kn * vov * vov).toFixed(3)} mA.`;
        else out = `Step 1: V_ov = ${vgs} - ${vth} = ${vov.toFixed(2)} V.\nStep 2: V_DS (${vds} V) < V_ov (${vov.toFixed(2)} V) → TRIODE Region.\nStep 3: I_D = ${kn} × [${vov.toFixed(2)}×${vds} - 0.5×${vds}²] = ${(kn * (vov * vds - 0.5 * vds * vds)).toFixed(3)} mA.`;
      } else if (tpl === 'opamp') {
        const gbw = val('gbw'), rf = val('rf'), rin = val('rin') || 1, acl = 1 + rf / rin, bw = (gbw * 1000) / acl;
        out = `Step 1 (Closed-Loop Gain): A_CL = 1 + (${rf} / ${rin}) = ${acl.toFixed(2)}\nStep 2 (-3 dB Bandwidth): f_3dB = (${gbw} MHz) / ${acl.toFixed(2)} = ${bw.toFixed(2)} kHz.`;
      } else if (tpl === 'rlc') {
        const v = val('v'), f = val('f'), r = val('r'), l = val('l') * 1e-3, c = val('c') * 1e-6;
        const xl = 2 * Math.PI * f * l, xc = 1 / (2 * Math.PI * f * (c || 1e-12)), x = xl - xc, z = Math.hypot(r, x);
        const i = v / (z || 1), pf = r / (z || 1), p = v * i * pf;
        out = `Step 1 (Reactances): X_L = ${xl.toFixed(2)} Ω, X_C = ${xc.toFixed(2)} Ω\nStep 2 (Impedance): |Z| = √(${r}² + (${x.toFixed(2)})²) = ${z.toFixed(2)} Ω\nStep 3 (Current & PF): I = ${i.toFixed(3)} A, PF = ${pf.toFixed(3)} (${x >= 0 ? 'Lagging' : 'Leading'})\nStep 4 (Real Power): P = ${p.toFixed(2)} W.`;
      } else if (tpl === 'sampling') {
        const fsig = val('fsig'), fs = val('fs') || 1, nyq = 2 * fsig;
        const k = Math.round(fsig / fs), fa = Math.abs(fsig - k * fs);
        out = `Step 1 (Nyquist Rate): 2 × f_max = ${nyq} kHz.\nStep 2 (Check): f_s (${fs} kHz) ${fs >= nyq ? '≥' : '<'} ${nyq} kHz → ${fs >= nyq ? 'NO Aliasing!' : 'ALIASING OCCURS!'}\nStep 3 (Observed Freq): f_alias = |${fsig} - ${k}×${fs}| = ${fa.toFixed(2)} kHz.`;
      } else if (tpl === 'vswr') {
        const z0 = val('z0') || 1, zl = val('zl'), g = Math.abs((zl - z0) / (zl + z0)), vswr = g >= 1 ? Infinity : (1 + g) / (1 - g);
        out = `Step 1 (Reflection Coeff): |Γ| = |(${zl} - ${z0}) / (${zl} + ${z0})| = ${g.toFixed(4)}\nStep 2 (VSWR): VSWR = (1 + ${g.toFixed(4)}) / (1 - ${g.toFixed(4)}) = ${vswr === Infinity ? '∞' : vswr.toFixed(3)}.`;
      } else if (tpl === 'shannon') {
        const bw = val('bw'), snr = val('snr'), cap = bw * Math.log2(1 + snr);
        out = `C = B · log₂(1 + SNR) = ${bw} kHz × log₂(1 + ${snr}) = ${cap.toFixed(3)} kbps.`;
      } else if (tpl === 'eigen') {
        const a = val('a'), b = val('b'), c = val('c'), d = val('d'), tr = a + d, det = a * d - b * c, disc = tr * tr - 4 * det;
        if (disc >= 0) {
          const l1 = (tr + Math.sqrt(disc)) / 2, l2 = (tr - Math.sqrt(disc)) / 2;
          out = `Trace = ${tr}, Det = ${det}\nCharacteristic Eq: λ² - (${tr})λ + (${det}) = 0\nEigenvalues: λ₁ = ${l1.toFixed(3)}, λ₂ = ${l2.toFixed(3)}.`;
        } else {
          const re = tr / 2, im = Math.sqrt(-disc) / 2;
          out = `Trace = ${tr}, Det = ${det}\nComplex Eigenvalues: λ = ${re.toFixed(3)} ± j${im.toFixed(3)}.`;
        }
      }
      const box = document.getElementById('solver-output-box');
      box.textContent = out;
      box.classList.remove('hidden');
    }


    let examPlans = [];
    try { examPlans = JSON.parse(localStorage.getItem('calmstudy_exams_v1') || '[]'); } catch (e) {}
    function renderPlanner() {
      const sel = document.getElementById('planner-subj-select');
      const deptSubjs = SUBJECTS.filter(s => s.branches.includes(state.deptId));
      sel.innerHTML = deptSubjs.map(s => `<option value="${s.id}">${s.name}</option>`).join('');
      const box = document.getElementById('planner-list-box');
      if (!examPlans.length) {
        box.innerHTML = '<div class="p-4 rounded-xl bg-stone-50 border border-stone-200 text-xs text-slate-500 text-center">No exams added yet. Pick a subject and date above!</div>';
        return;
      }
      box.innerHTML = examPlans.map((p, idx) => {
        const days = Math.max(0, Math.ceil((new Date(p.date) - new Date()) / 86400000));
        const subj = SUBJECTS.find(s => s.id === p.subjId) || { name: p.subjId };
        const tCount = TOPICS.filter(t => t.subject === p.subjId).length;
        const pace = days > 0 ? Math.max(1, Math.ceil(tCount / days)) : tCount;
        return `<div class="p-3 rounded-xl bg-stone-50 border border-stone-200 flex items-center justify-between gap-2">
          <div><div class="text-xs font-bold text-slate-900">${subj.name}</div><div class="text-[11px] text-teal-700 font-semibold">${days} days left • Aim for ${pace} topic(s)/day</div></div>
          <button data-del-ex="${idx}" class="del-exam-btn px-2 py-1 rounded-lg text-[11px] font-bold text-rose-600 hover:bg-rose-50">Remove</button>
        </div>`;
      }).join('');
      box.querySelectorAll('.del-exam-btn').forEach(b => b.addEventListener('click', () => {
        examPlans.splice(parseInt(b.dataset.delEx, 10), 1);
        try { localStorage.setItem('calmstudy_exams_v1', JSON.stringify(examPlans)); } catch (e) {}
        renderPlanner();
      }));
    }

    window.addEventListener('DOMContentLoaded', () => {
      loadState(); updateProgress(); renderDepartments();
      document.getElementById('home-logo-btn').addEventListener('click', () => showScreen('departments'));
      document.getElementById('back-to-depts-btn').addEventListener('click', () => showScreen('departments'));
      document.getElementById('topic-back-depts').addEventListener('click', () => showScreen('departments'));
      document.getElementById('topic-back-subjects').addEventListener('click', () => { renderSubjectsScreen(); showScreen('subjects'); });
      document.getElementById('pomodoro-btn').addEventListener('click', toggleTimer);
      document.getElementById('subject-search-input').addEventListener('input', e => { state.searchQuery = e.target.value; renderSubjectsScreen(); });
      document.querySelectorAll('.study-mode-btn').forEach(btn => btn.addEventListener('click', () => switchStudyMode(btn.dataset.studyMode)));
      document.getElementById('topic-master-btn').addEventListener('click', () => {
        const t = TOPICS.find(x => x.id === state.topicId);
        if (state.mastered.includes(t.id)) state.mastered = state.mastered.filter(id => id !== t.id);
        else { state.mastered.push(t.id); showToast(`Mastered: ${t.title}`); }
        saveState(); updateProgress(); renderTopicPanels(t);
      });
      document.getElementById('flashcard-stage').addEventListener('click', () => { state.fcFlipped = !state.fcFlipped; renderFlashcard(); });
      document.getElementById('fc-prev-btn').addEventListener('click', () => { state.fcIndex--; state.fcFlipped = false; renderFlashcard(); });
      document.getElementById('fc-next-btn').addEventListener('click', () => { state.fcIndex++; state.fcFlipped = false; renderFlashcard(); });
      document.getElementById('fc-gotit-btn').addEventListener('click', () => { state.fcIndex++; state.fcFlipped = false; renderFlashcard(); showToast('Nice! Moving to next card'); });
      document.getElementById('fc-shuffle-btn').addEventListener('click', () => { state.fcDeck.sort(() => Math.random() - 0.5); state.fcIndex = 0; state.fcFlipped = false; renderFlashcard(); showToast('Flashcards shuffled'); });
      document.getElementById('gen-problem-btn').addEventListener('click', () => loadNewProblem(TOPICS.find(x => x.id === state.topicId)));
      document.getElementById('toggle-hint-btn').addEventListener('click', () => document.getElementById('gen-hint-box').classList.toggle('hidden'));
      document.getElementById('toggle-sol-btn').addEventListener('click', () => document.getElementById('gen-sol-box').classList.toggle('hidden'));
      document.getElementById('gen-mcq-btn').addEventListener('click', () => { state.mcqIdx = (state.mcqIdx + 1) % state.mcqPool.length; renderMCQ(); });
      document.getElementById('saved-filter-btn').addEventListener('click', () => {
        state.savedOnly = !state.savedOnly;
        document.getElementById('saved-filter-btn').className = state.savedOnly ? 'px-3 py-1.5 rounded-xl text-xs font-bold bg-amber-500 text-white flex items-center gap-1.5 transition-colors' : 'px-3 py-1.5 rounded-xl text-xs font-semibold bg-amber-50 text-amber-800 border border-amber-200 hover:bg-amber-100 flex items-center gap-1.5 transition-colors';
        renderSubjectsScreen();
      });
      document.getElementById('open-mock-btn').addEventListener('click', openMockTest);
      document.getElementById('mock-close-btn').addEventListener('click', () => { if (mockInterval) clearInterval(mockInterval); document.getElementById('mock-modal').classList.add('hidden'); });
      document.getElementById('topic-formula-btn').addEventListener('click', () => {
        const t = TOPICS.find(x => x.id === state.topicId);
        if (t) openFormulaSheet(t.subject);
      });
      document.getElementById('topic-bookmark-btn').addEventListener('click', () => {
        const t = TOPICS.find(x => x.id === state.topicId);
        if (state.bookmarks.includes(t.id)) state.bookmarks = state.bookmarks.filter(id => id !== t.id);
        else { state.bookmarks.push(t.id); showToast('Saved for revision'); }
        saveState(); updateProgress(); renderTopicPanels(t);
      });
      document.getElementById('formula-close-btn').addEventListener('click', () => document.getElementById('formula-modal').classList.add('hidden'));
      document.getElementById('formula-print-btn').addEventListener('click', () => window.print());
      document.getElementById('solver-template-select').addEventListener('change', renderSolverInputs);
      document.getElementById('solver-run-btn').addEventListener('click', runCustomSolver);
      renderSolverInputs();
      document.getElementById('dark-mode-btn').addEventListener('click', () => {
        const on = document.body.classList.toggle('dark-mode');
        document.getElementById('dark-mode-btn').textContent = on ? '☀️' : '🌙';
        try { localStorage.setItem('calmstudy_dark_v1', on ? '1' : '0'); } catch (e) {}
      });
      try {
        if (localStorage.getItem('calmstudy_dark_v1') === '1') {
          document.body.classList.add('dark-mode');
          document.getElementById('dark-mode-btn').textContent = '☀️';
        }
      } catch (e) {}
      document.getElementById('open-planner-btn').addEventListener('click', () => { renderPlanner(); document.getElementById('planner-modal').classList.remove('hidden'); });
      document.getElementById('planner-close-btn').addEventListener('click', () => document.getElementById('planner-modal').classList.add('hidden'));
      document.getElementById('planner-add-btn').addEventListener('click', () => {
        const subjId = document.getElementById('planner-subj-select').value;
        const date = document.getElementById('planner-date-input').value;
        if (!date) { showToast('Please select an exam date'); return; }
        examPlans.push({ subjId, date });
        try { localStorage.setItem('calmstudy_exams_v1', JSON.stringify(examPlans)); } catch (e) {}
        renderPlanner();
        showToast('Exam countdown added');
      });
      document.getElementById('in-topic-search-input').addEventListener('input', e => {
        const q = e.target.value.trim().toLowerCase();
        const resBox = document.getElementById('in-topic-search-results');
        if (!q) { resBox.classList.add('hidden'); resBox.innerHTML = ''; return; }
        const matches = TOPICS.filter(x => {
          if (!x.branches.includes(state.deptId)) return false;
          const s = SUBJECTS.find(sb => sb.id === x.subject);
          return x.title.toLowerCase().includes(q) || x.gist.toLowerCase().includes(q) || (s && s.name.toLowerCase().includes(q));
        }).slice(0, 12);
        resBox.classList.remove('hidden');
        resBox.innerHTML = matches.length ? matches.map(x => {
          const s = SUBJECTS.find(sb => sb.id === x.subject);
          return `<button data-jump="${x.id}" class="in-search-jump w-full text-left px-3 py-2 rounded-xl bg-stone-50 hover:bg-teal-50 border border-stone-200 flex items-center justify-between gap-2 text-xs"><span class="font-semibold text-slate-800">${x.title}</span><span class="text-[11px] font-bold text-teal-700 shrink-0">${s ? s.name : ''}</span></button>`;
        }).join('') : `<div class="text-xs text-slate-500 px-2 py-1">No matching topics in this department.</div>`;
        resBox.querySelectorAll('.in-search-jump').forEach(b => b.addEventListener('click', () => openTopic(b.dataset.jump)));
      });
      if (window.lucide) lucide.createIcons();
    });
  </script>
</body>
</html>
"""

out_html = (
    HTML_TEMPLATE
    .replace("__DEPARTMENTS__", json.dumps(DEPARTMENTS))
    .replace("__SUBJECTS__", json.dumps(SUBJECTS))
    .replace("__TOPICS__", json.dumps(TOPICS))
    .replace("__MCQS__", json.dumps(MCQS))
)

with open("artifacts/file_generation/ttl=63d/output/ece_study_guide.html", "w") as f:
    f.write(out_html)

print("Built ece_study_guide.html with", len(TOPICS), "topics across", len(SUBJECTS), "subjects.")
