"""
The OPAL-RT catalog.

One dict, PRODUCTS, keyed by a short id. Each entry is everything the result
page needs to present a recommendation. To add or change an offering, edit
this file only — the decision tree (tree.py) just references these ids.

Fields:
  name      display name
  cat       category label (shown as a badge)
  tag       one-line value proposition
  desc      2-3 sentence plain-language summary
  highlights up to 4 short selling points
  image     hero image URL (theme constants) or "" to use the category fallback
  url       canonical product page for "View product"
"""
import theme as T

PRODUCTS = {
    # ----------------------------- SOFTWARE PLATFORMS ----------------------- #
    "rt_lab": {
        "name": "RT-LAB",
        "cat": "Software platform",
        "tag": "Turn Simulink® models into real-time HIL, RCP and SIL simulations.",
        "desc": "OPAL-RT's core platform. It takes your MATLAB/Simulink models straight to a "
                "real-time target, distributes them across CPU and FPGA, and connects them to I/O "
                "and protocols. The flexible backbone for almost any multi-domain test.",
        "highlights": ["Native Simulink / Simscape workflow", "Scales from 1 core to 64+",
                       "Pairs with eHS, ARTEMiS, ePHASORSIM", "HIL · RCP · SIL ready"],
        "image": T.IMG_RT_LAB,
        "url": "https://www.opal-rt.com/software/software-platforms/rt-lab/",
    },
    "hypersim": {
        "name": "HYPERSIM",
        "cat": "Software platform",
        "tag": "The most advanced platform for large-scale power-system HIL and SIL.",
        "desc": "Built for power utilities and grid research. HYPERSIM runs EMT models of entire "
                "networks — proven past 30,000 nodes — with automatic parallelization and protection, "
                "IBR and wide-area studies in mind.",
        "highlights": ["National-grid scale (30,000+ nodes)", "Automatic multi-core partitioning",
                       "Protection & IBR integration testing", "EMT + phasor in one tool"],
        "image": T.IMG_HYPERSIM,
        "url": "https://www.opal-rt.com/software/software-platforms/hypersim/",
    },
    "sps_software": {
        "name": "SPS Software",
        "cat": "Software platform",
        "tag": "A dedicated home for the SimPowerSystems / Simscape Electrical community.",
        "desc": "Keeps your existing SimPowerSystems modelling flow intact, from first blocks to "
                "hardware-in-the-loop, with full compatibility across OPAL-RT platforms. The smoothest "
                "path to real time if you already model in Simulink power systems.",
        "highlights": ["Stay in the Simulink/SPS flow", "No re-modelling to reach real time",
                       "Full OPAL-RT platform compatibility", "Ideal for existing SPS users"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/software/software-toolboxes/sps-software/",
    },
    "fourdv_sim": {
        "name": "4DV-Sim",
        "cat": "Software platform",
        "tag": "A flexible 3D simulation platform for autonomous systems.",
        "desc": "A virtual proving ground for autonomy. 4DV-Sim generates 3D environments, scenarios "
                "and synthetic sensor data (camera, LiDAR, radar) to develop and validate perception, "
                "decision-making and sensor-fusion stacks before road or field testing.",
        "highlights": ["3D worlds & scenario authoring", "Synthetic camera / LiDAR / radar",
                       "Perception & sensor-fusion testing", "Off-road, robotics & UAV ready"],
        "image": T.IMG_AUTONOMY,
        "url": "https://www.opal-rt.com/industries-and-applications/autonomous-vehicle/",
    },

    # ----------------------------- SOFTWARE TOOLBOXES ---------------------- #
    "ehs": {
        "name": "eHS",
        "cat": "Toolbox · solver",
        "tag": "FPGA-based solver for sub-microsecond power-electronics simulation.",
        "desc": "The go-to engine for fast switching. eHS solves power-electronic circuits on FPGA at "
                "sub-microsecond time steps, so high-frequency converters and inverters stay accurate "
                "in real time. Design circuits in the Schematic Editor, no HDL required.",
        "highlights": ["Sub-µs FPGA time steps", "No HDL coding needed",
                       "Schematic-Editor circuit design", "Also available in NI VeriStand"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/software/software-toolboxes/ehs/",
    },
    "artemis": {
        "name": "ARTEMiS",
        "cat": "Toolbox · solver",
        "tag": "CPU-based solver for high-fidelity, fixed-step electrical EMT simulation.",
        "desc": "Enhanced fixed-step algorithms that keep power-system EMT models fast and accurate on "
                "CPU. ARTEMiS is the precision layer that gets hard-real-time performance out of "
                "Simulink/SPS power-system models.",
        "highlights": ["High-precision fixed-step EMT", "Optimised for real-time CPU solving",
                       "Strengthens SPS / Simulink models", "Pairs with RT-LAB & HYPERSIM"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/software/software-toolboxes/artemis/",
    },
    "ephasorsim": {
        "name": "ePHASORSIM",
        "cat": "Toolbox · solver",
        "tag": "Real-time phasor (RMS) solver for very large power networks.",
        "desc": "When you care about wide-area stability rather than switching detail, ePHASORSIM runs "
                "transient-stability models with thousands of buses in real time. Imports PSS®E, "
                "DIgSILENT and other planning models directly.",
        "highlights": ["Thousands of buses in real time", "Transient & voltage stability",
                       "Imports PSS®E / DIgSILENT models", "Wide-area & EMS testing"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/software/software-toolboxes/ephasorsim/",
    },
    "exata_cps": {
        "name": "EXata CPS",
        "cat": "Toolbox · cyber-physical",
        "tag": "Communication-network emulation for cyber-physical and cybersecurity studies.",
        "desc": "Developed with Keysight and integrated into HYPERSIM/RT-LAB, EXata CPS emulates the "
                "communication layer of a power system so you can study protocol behaviour and the "
                "impact of cyberattacks (e.g. DoS) on a live, simulated grid.",
        "highlights": ["Emulates the comms network layer", "Cyberattack impact studies",
                       "IEC 61850 / DNP3 scenarios", "Integrates with HYPERSIM & RT-LAB"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/software/software-toolboxes/exata-cps/",
    },
    "mmc": {
        "name": "MMC Toolbox",
        "cat": "Toolbox · solver",
        "tag": "FPGA-based modular multilevel converter modelling for HVDC and high-count converters.",
        "desc": "Purpose-built for modular multilevel converters with hundreds of submodules. Runs MMC "
                "topologies on FPGA in real time — essential for HVDC, STATCOM and large-converter HIL.",
        "highlights": ["Hundreds of submodules in real time", "HVDC / STATCOM topologies",
                       "FPGA accuracy at high switching", "Works with eHS & RT-LAB"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/software/software-toolboxes/",
    },
    "orchestra": {
        "name": "Orchestra",
        "cat": "Toolbox · co-simulation",
        "tag": "Co-simulation orchestration across tools and solvers.",
        "desc": "Coordinates multiple simulators and solvers into one synchronized co-simulation, so "
                "specialized models from different environments run together in real time.",
        "highlights": ["Multi-tool co-simulation", "Synchronized real-time execution",
                       "Combine specialized solvers", "Extends RT-LAB workflows"],
        "image": T.IMG_RESEARCH,
        "url": "https://www.opal-rt.com/software/software-toolboxes/",
    },
    "rt_xsg": {
        "name": "RT-XSG",
        "cat": "Toolbox · FPGA I/O",
        "tag": "Design custom FPGA logic, I/O and communication from Simulink.",
        "desc": "For teams that need bespoke FPGA behaviour: RT-XSG generates FPGA firmware for custom "
                "I/O, signal processing and communication directly from a Simulink/Xilinx flow — no "
                "hand-written HDL.",
        "highlights": ["Custom FPGA I/O & logic", "Simulink-to-FPGA flow",
                       "Bespoke signal processing", "Tailored protocol handling"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/software/software-toolboxes/",
    },
    "ni_veristand": {
        "name": "NI VeriStand Add-On (eHS)",
        "cat": "Toolbox · integration",
        "tag": "Bring OPAL-RT FPGA power-electronics solving into NI VeriStand.",
        "desc": "If your test framework is NI VeriStand, this add-on drops eHS's FPGA power-electronics "
                "solver into your existing environment for high-fidelity HIL without leaving NI tooling.",
        "highlights": ["eHS solver inside NI VeriStand", "Keep your NI test framework",
                       "FPGA power-electronics HIL", "Smooth NI + OPAL-RT bridge"],
        "image": T.IMG_VERISTAND,
        "url": "https://www.opal-rt.com/software/software-toolboxes/",
    },
    "protocols": {
        "name": "Communication protocols",
        "cat": "Connectivity",
        "tag": "Broad protocol support to connect simulations to real devices.",
        "desc": "OPAL-RT platforms speak the languages of power, automotive and aerospace systems — "
                "IEC 61850, DNP3, C37.118, Modbus, SAE J1939, ARINC 429 and more — so your simulator "
                "integrates cleanly with real controllers and equipment.",
        "highlights": ["IEC 61850 · DNP3 · C37.118", "Modbus · CAN · J1939",
                       "ARINC 429 and others", "Real-device interoperability"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/software/software-communication-protocols/",
    },

    # ------------------------ DOMAIN SOLUTIONS (HW+SW) --------------------- #
    "efpgasim": {
        "name": "eFPGASIM",
        "cat": "Simulation solution",
        "tag": "FPGA power-electronics & motor-drive simulation solution.",
        "desc": "An FPGA-based solution for very fast power-electronics and motor-drive HIL, combining "
                "the eHS solver with OPAL-RT hardware. Built for high-bandwidth converter and drive "
                "control validation.",
        "highlights": ["FPGA drive & converter models", "Sub-µs control-loop testing",
                       "Motor + inverter HIL", "Scales with OPAL-RT simulators"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/software/software-toolboxes/ehs/",
    },
    "emegasim": {
        "name": "eMEGASIM",
        "cat": "Simulation solution",
        "tag": "Power-grid and microgrid EMT simulation solution.",
        "desc": "A long-standing OPAL-RT solution pairing ARTEMiS-grade EMT solving with real-time "
                "hardware for microgrid, renewable and power-system studies in Simulink.",
        "highlights": ["Microgrid & renewable EMT", "Simulink-based workflow",
                       "Proven in published research", "Foundation for grid HIL"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/software/software-platforms/rt-lab/",
    },

    # ------------------------------ SIMULATORS ---------------------------- #
    "op4512": {
        "name": "OP4512",
        "cat": "Simulator · entry",
        "tag": "Compact, affordable entry simulator for RCP and HIL.",
        "desc": "A 4-core Intel® Core™ i3 with an AMD Kintex-7 410T FPGA in a small footprint — the "
                "lowest-cost way into OPAL-RT-grade RCP and HIL. Perfect for first labs, teaching and "
                "focused projects.",
        "highlights": ["4-core CPU + Kintex-7 FPGA", "Lowest entry price",
                       "Desktop footprint", "RCP & HIL out of the box"],
        "image": T.IMG_OP4605,
        "url": "https://www.opal-rt.com/hardware/simulators/",
    },
    "op4605": {
        "name": "OP4605XG2",
        "cat": "Simulator · entry",
        "tag": "Compact entry simulator with up to 140 high-speed channels.",
        "desc": "Intel® Core™ CPU plus AMD Kintex-7 410T FPGA in a versatile 2U/3U chassis. Delivers "
                "sub-microsecond power-electronics steps and up to 140 conditioned analog/digital "
                "channels — strong performance at an accessible price.",
        "highlights": ["Up to 140 I/O channels", "Sub-µs power-electronics steps",
                       "Desktop or rack mount", "4 SFP optical links"],
        "image": T.IMG_OP4605,
        "url": "https://www.opal-rt.com/hardware/simulators/real-time-simulators/op4605xg2/",
    },
    "op4610": {
        "name": "OP4610XG2",
        "cat": "Simulator · mid-range",
        "tag": "Mid-range CPU+FPGA simulator for demanding HIL and RCP.",
        "desc": "An Intel® Core™ i5 6-core CPU with a Kintex-7 410T FPGA in a desktop form factor. The "
                "balanced workhorse: enough power and I/O for serious converter, drive and grid work "
                "without stepping up to a rack system.",
        "highlights": ["6-core i5 + Kintex-7 FPGA", "Broad protocol support",
                       "Desktop form factor", "Great price-to-performance"],
        "image": T.IMG_OP4610,
        "url": "https://www.opal-rt.com/hardware/simulators/real-time-simulators/op4610xg2/",
    },
    "op5025": {
        "name": "OP5025XG2",
        "cat": "Simulator · CPU co-sim",
        "tag": "CPU-focused simulator for co-simulation and computation-heavy models.",
        "desc": "Part of the OP5000XG series, optimised for CPU-based co-simulation where raw core "
                "count matters more than dense FPGA I/O. A flexible fit for large EMT and stability "
                "models.",
        "highlights": ["CPU-centric architecture", "Co-simulation friendly",
                       "Scales with model size", "Xeon-class compute"],
        "image": T.IMG_OP5707,
        "url": "https://www.opal-rt.com/hardware/simulators/real-time-simulators/op5025xg2/",
    },
    "op5033": {
        "name": "OP5033XG2",
        "cat": "Simulator · high-performance",
        "tag": "Brute-force computing with 6 PCIe slots, Xeon® CPUs and FPGA.",
        "desc": "When models get heavy, the OP5033XG2 brings Xeon® processing, six PCIe slots and FPGA "
                "integration for large, scalable HIL systems. Headroom for complex multi-rate, "
                "high-channel work.",
        "highlights": ["Xeon® CPUs + 6 PCIe slots", "FPGA integration",
                       "Large scalable HIL", "Server-grade reliability"],
        "image": T.IMG_OP5707,
        "url": "https://www.opal-rt.com/hardware/simulators/real-time-simulators/op5025xg2/",
    },
    "op5707": {
        "name": "OP5707XG2",
        "cat": "Simulator · high-end",
        "tag": "Flagship high-speed HIL with large FPGA and up to 8 I/O modules.",
        "desc": "The top of the XG2 line: Intel® Xeon® Gold processors, a large Virtex FPGA and support "
                "for 8 I/O modules with ultra-fast time steps. Built for the most demanding "
                "power-electronics, MMC and large power-system simulations.",
        "highlights": ["Xeon® Gold + large FPGA", "Up to 8 I/O modules",
                       "Ultra-fast time steps", "Maximum channel density"],
        "image": T.IMG_OP5707,
        "url": "https://www.opal-rt.com/hardware/simulators/real-time-simulators/op5707xg2/",
    },

    # ------------------------------ TEST BENCHES -------------------------- #
    "op1300": {
        "name": "OP1300 Power-Electronics Test Bench",
        "cat": "Test bench · turnkey",
        "tag": "Ready-to-run bench for power-electronics, drives and smart-grid work.",
        "desc": "A multi-purpose, ready-to-use test bench that pairs an OPAL-RT simulator with the "
                "interfaces and structure to develop power electronics, drives and smart-grid "
                "applications fast — popular across industry and academia.",
        "highlights": ["Turnkey HIL + RCP setup", "Power electronics & drives",
                       "Industry & academia ready", "Fast time-to-first-test"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/power-electronics-test-bench/",
    },
    "phil_bench": {
        "name": "PHIL Test Bench",
        "cat": "Test bench · power-HIL",
        "tag": "Fully integrated bench for power hardware-in-the-loop testing.",
        "desc": "A modular PHIL bench that couples real power hardware to the simulation through a "
                "power interface/amplifier, so actual converters, storage or microgrid equipment "
                "exchange real power with a high-fidelity virtual grid.",
        "highlights": ["Real power exchange", "Integrated power interface",
                       "Converters, storage, microgrids", "Modular & high-performance"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/hardware/test-benches/",
    },
    "edrivesim": {
        "name": "eDRIVEsim",
        "cat": "Test bench · e-mobility",
        "tag": "Motor-drive and EV-powertrain HIL test bench.",
        "desc": "A dedicated bench for electric motor and EV powertrain validation, combining "
                "FPGA drive models with the I/O and structure to test inverter and drive controllers "
                "against high-fidelity virtual machines.",
        "highlights": ["E-motor & EV powertrain HIL", "FPGA drive fidelity",
                       "Inverter/drive controller testing", "Scales with your program"],
        "image": T.IMG_AUTO,
        "url": "https://www.opal-rt.com/hardware/test-benches/",
    },
    "hvdc_bench": {
        "name": "HVDC Test Bench",
        "cat": "Test bench · transmission",
        "tag": "Validate and prototype HVDC control and protection.",
        "desc": "Purpose-built for verifying new control algorithms and prototyping future HVDC "
                "interconnections, with the FPGA fidelity needed for modular multilevel converters at "
                "scale.",
        "highlights": ["HVDC control validation", "MMC-scale fidelity",
                       "Algorithm prototyping", "Transmission-grade testing"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/hardware/test-benches/",
    },
    "imperix_kits": {
        "name": "IMPERIX Power-Electronics Module Kits",
        "cat": "Test bench · teaching",
        "tag": "Hands-on power-electronics kits (Starter / Light / Power).",
        "desc": "Modular power-electronics hardware kits (OP1310/OP1320/OP1330) ideal for teaching and "
                "lab work — students build, control and test real converters alongside OPAL-RT "
                "simulation.",
        "highlights": ["Starter / Light / Power tiers", "Real converter hardware",
                       "Built for teaching labs", "Pairs with OPAL-RT simulators"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/hardware/test-benches/",
    },

    # --------------------------- HARDWARE INTERFACES ---------------------- #
    "io_expansion": {
        "name": "I/O Expansion Units",
        "cat": "Hardware interface",
        "tag": "Add channels and reach to an existing OPAL-RT simulator.",
        "desc": "Expansion units (such as the OP4815-IO family) extend an existing simulator with more "
                "analog/digital channels and FPGA capacity over a high-speed link — grow your bench "
                "without replacing it.",
        "highlights": ["More I/O for current systems", "High-speed optical link",
                       "Kintex-7 FPGA capacity", "Protect your investment"],
        "image": T.IMG_RESEARCH,
        "url": "https://www.opal-rt.com/hardware/hardware-interfaces/",
    },
    "io_cards": {
        "name": "I/O Cards, Conditioning & Optical Links",
        "cat": "Hardware interface",
        "tag": "High-precision cards, signal conditioning and accessories.",
        "desc": "The components that complete a system: high-precision analog/digital I/O cards, "
                "signal conditioning and SFP optical links for clean, reliable connection to your "
                "device under test.",
        "highlights": ["High-precision I/O cards", "Signal conditioning",
                       "SFP optical links", "Complete your setup"],
        "image": T.IMG_PE,
        "url": "https://www.opal-rt.com/hardware/hardware-interfaces/",
    },
    "sensor_iface": {
        "name": "Autonomous Sensor Interface",
        "cat": "Hardware interface",
        "tag": "Direct camera-ECU testing with image injection.",
        "desc": "A high-performance interface for autonomy: it connects directly to a camera ECU and "
                "injects manipulated imagery, removing over-the-air limitations for comprehensive, "
                "repeatable sensor validation.",
        "highlights": ["Direct camera-ECU testing", "Image injection / manipulation",
                       "No OTA limitations", "Pairs with 4DV-Sim"],
        "image": T.IMG_AUTONOMY,
        "url": "https://www.opal-rt.com/hardware/hardware-interfaces/",
    },

    # -------------------------------- SERVICES ---------------------------- #
    "svc_consulting": {
        "name": "Expert Studies & Consulting",
        "cat": "Service",
        "tag": "Modelling, EMT studies, validation and optimization by OPAL-RT engineers.",
        "desc": "OPAL-RT's consulting team runs the hard studies for you — user-defined modelling, "
                "full-scale EMT under faulted conditions, IBR/grid integration, IED pre-certification, "
                "post-event analysis and control/protection optimization across PSS®E, PSCAD™ and "
                "EMTP-RV as well as OPAL-RT platforms.",
        "highlights": ["EMT & stability studies", "IBR / grid-integration validation",
                       "Independent third-party testing", "On-time, on-budget delivery"],
        "image": T.IMG_ENERGY,
        "url": "https://www.opal-rt.com/services/",
    },
    "svc_integration": {
        "name": "System Integration",
        "cat": "Service",
        "tag": "Turnkey engineered simulators, start to finish.",
        "desc": "Hand the whole build to OPAL-RT or augment your team: requirements, custom modelling, "
                "software development and full system integration to deliver a turnkey real-time "
                "simulator tailored to your application.",
        "highlights": ["Turnkey engineered systems", "Custom modelling & software",
                       "From requirements to handover", "Augments your project team"],
        "image": T.IMG_RESEARCH,
        "url": "https://www.opal-rt.com/services/",
    },
    "svc_training": {
        "name": "Training",
        "cat": "Service",
        "tag": "On-site, remote, self-paced e-Learning, or custom courses.",
        "desc": "Build expertise across your team: in-person sessions at your site or an OPAL-RT "
                "office, live remote training, free self-paced e-Learning for customers, and "
                "tailor-made content co-developed for your needs.",
        "highlights": ["On-site & remote options", "Free e-Learning for customers",
                       "Product & methodology courses", "Custom curricula available"],
        "image": T.IMG_RESEARCH,
        "url": "https://www.opal-rt.com/learning-center/",
    },
    "svc_support": {
        "name": "Technical Support",
        "cat": "Service",
        "tag": "Portal, support cases and a deep knowledge base.",
        "desc": "Get unblocked fast: open a support case to reach an OPAL-RT engineer, browse the "
                "knowledge base for tips from application specialists, and access user guides, manuals "
                "and downloads — all through the customer Portal.",
        "highlights": ["Direct engineer support cases", "Searchable knowledge base",
                       "Manuals, guides & downloads", "Customer Portal access"],
        "image": T.IMG_RESEARCH,
        "url": "https://www.opal-rt.com/support/",
    },
    "courseware": {
        "name": "Courseware",
        "cat": "Academia",
        "tag": "Ready-made teaching material for real-time simulation & power engineering.",
        "desc": "Structured course content that brings real-time simulation, HIL and power-engineering "
                "concepts into the classroom — designed to pair with OPAL-RT lab hardware so students "
                "learn on the same tools industry uses.",
        "highlights": ["Classroom-ready material", "Real-time simulation & HIL",
                       "Pairs with lab hardware", "Industry-aligned skills"],
        "image": T.IMG_RESEARCH,
        "url": "https://www.opal-rt.com/industries-and-applications/academia/courseware/",
    },
}

# Category fallback image if a product's image is "" (kept for safety)
FALLBACK_IMAGE = T.IMG_RESEARCH


def get(pid: str) -> dict:
    """Return a product dict, with a safe default if an id is missing."""
    p = PRODUCTS.get(pid)
    if not p:
        return {"name": pid, "cat": "Product", "tag": "", "desc": "",
                "highlights": [], "image": FALLBACK_IMAGE, "url": T.URL_HOME}
    if not p.get("image"):
        p = {**p, "image": FALLBACK_IMAGE}
    return p
