"""
The decision tree that powers the Solution Finder.

Design philosophy
-----------------
The OPAL-RT website is organised by *product type* (software / hardware /
services) — perfect for someone who already knows the catalog. A sales engine
serves the opposite person: a prospect who knows their *problem* but not the
product. So this tree is organised **objective-first**, and the very first
branch after the objective is the **testing approach** (HIL / RCP / SIL / PHIL),
because that single choice carries the most information — it sets the whole
system architecture and cuts across every product line. From there we narrow by
domain -> fidelity/solver -> scale -> specific product.

Structure
---------
Two node types live in one NODES dict:

  question = {
    "type": "question",
    "title":    str,                # the page headline
    "subtitle": str,                # one supporting sentence
    "image":    str,                # hero image (theme constant)
    "options": [ {"label","desc","next"} , ... ],
  }

  result = {
    "type": "result",
    "primary":   product_id,        # the headline recommendation
    "also":      [product_id, ...],  # "pairs well with"
    "headline":  str,               # short why-line
    "rationale": str,               # 1-2 sentences tying answers -> product
  }

To keep results readable they are written compactly in RESULTS as
``id: (primary, [also...], headline, rationale)`` and expanded programmatically.

Every product in catalog.py is the ``primary`` of at least one result, so the
whole catalog is reachable. Add an offering by adding a result leaf (and a path
to it); the renderer needs no changes.
"""
import theme as T

ROOT = "root"

# --------------------------------------------------------------------------- #
#  QUESTION NODES
# --------------------------------------------------------------------------- #
QUESTIONS = {
    # ---- root: the objective split ------------------------------------- #
    "root": {
        "type": "question",
        "title": "Find your OPAL-RT solution",
        "subtitle": "Answer a few quick questions and we'll point you to the right "
                    "product or service. Start with what you're trying to do.",
        "image": T.HERO,
        "options": [
            {"label": "Test & validate a controller or device",
             "desc": "You have (or will have) real hardware to put through its paces.",
             "next": "q_test_what"},
            {"label": "Simulate a system or domain",
             "desc": "Model a grid, converter, drive or vehicle in real time.",
             "next": "q_domain_pick"},
            {"label": "Build a lab or turnkey test bench",
             "desc": "Stand up a ready-to-run bench or have one engineered for you.",
             "next": "q_turnkey_pick"},
            {"label": "Equip a university or teaching lab",
             "desc": "Hardware, kits and courseware for education.",
             "next": "q_academia_pick"},
            {"label": "Get expert help or services",
             "desc": "Studies, integration, training or support from OPAL-RT.",
             "next": "q_services_pick"},
            {"label": "Browse by product type",
             "desc": "Already know the catalog? Jump straight to a category.",
             "next": "q_browse_pick"},
        ],
    },

    # ===================================================================== #
    #  JOURNEY 1 — TEST & VALIDATE
    # ===================================================================== #
    "q_test_what": {
        "type": "question",
        "title": "How do you want to test?",
        "subtitle": "Your testing approach sets the architecture more than anything "
                    "else, so let's pin it down first.",
        "image": T.IMG_PE,
        "options": [
            {"label": "Hardware-in-the-Loop (HIL)",
             "desc": "Connect a real controller/ECU to a virtual plant running in real time.",
             "next": "q_test_domain"},
            {"label": "Rapid Control Prototyping (RCP)",
             "desc": "Run your new control algorithm on real-time hardware against real I/O.",
             "next": "q_rcp_domain"},
            {"label": "Software-in-the-Loop (SIL)",
             "desc": "Validate models and code now — no hardware connected yet.",
             "next": "res_sil"},
            {"label": "Power Hardware-in-the-Loop (PHIL)",
             "desc": "Exchange real power between equipment and the simulation.",
             "next": "res_phil_bench"},
            {"label": "I'm not sure which approach fits",
             "desc": "Answer one question about what you have ready and we'll choose.",
             "next": "q_approach_help"},
        ],
    },
    "q_approach_help": {
        "type": "question",
        "title": "What do you have ready to connect?",
        "subtitle": "This tells us which testing approach is the natural fit.",
        "image": T.IMG_RESEARCH,
        "options": [
            {"label": "A physical controller or ECU to test",
             "desc": "That's classic Hardware-in-the-Loop.",
             "next": "q_test_domain"},
            {"label": "A control algorithm, but no target hardware yet",
             "desc": "Rapid Control Prototyping gets it running in real time.",
             "next": "q_rcp_domain"},
            {"label": "Only models — validating in software first",
             "desc": "Software-in-the-Loop is the place to start.",
             "next": "res_sil"},
            {"label": "Real power equipment (converter, battery, motor)",
             "desc": "Power Hardware-in-the-Loop closes the loop with real power.",
             "next": "res_phil_bench"},
        ],
    },
    "q_test_domain": {
        "type": "question",
        "title": "What are you testing?",
        "subtitle": "The domain decides which solver and hardware you'll want.",
        "image": T.IMG_ENERGY,
        "options": [
            {"label": "Power grid / utility protection & control",
             "desc": "Protection relays, IEDs, wide-area or substation controls.",
             "next": "q_grid_scale"},
            {"label": "Power electronics / converters & inverters",
             "desc": "Fast-switching converter and inverter controllers.",
             "next": "q_pe_fidelity"},
            {"label": "Electric motors & drives / EV powertrain",
             "desc": "Drive and inverter controllers against virtual machines.",
             "next": "res_drive_hil"},
            {"label": "Communication & cybersecurity of a grid",
             "desc": "Protocol behaviour and cyberattack resilience.",
             "next": "res_comms"},
            {"label": "Autonomous vehicle / sensors / perception",
             "desc": "Cameras, LiDAR, radar and the perception stack.",
             "next": "res_autonomy_hil"},
            {"label": "Aerospace / avionics systems",
             "desc": "Avionics controllers and aerospace protocols.",
             "next": "res_aero"},
        ],
    },
    "q_rcp_domain": {
        "type": "question",
        "title": "What will your controller control?",
        "subtitle": "We'll match the prototyping platform and any FPGA models you need.",
        "image": T.IMG_PE,
        "options": [
            {"label": "Power electronics / converter control",
             "desc": "Sub-µs switching models for converter control loops.",
             "next": "res_rcp_pe"},
            {"label": "Electric drive / motor control",
             "desc": "FPGA machine models for drive prototyping.",
             "next": "res_rcp_drive"},
            {"label": "Grid / power-system control",
             "desc": "Detailed grid models, scalable to large networks.",
             "next": "res_rcp_grid"},
            {"label": "General or multi-domain prototype",
             "desc": "A flexible target for any Simulink control law.",
             "next": "res_rcp_general"},
        ],
    },
    "q_grid_scale": {
        "type": "question",
        "title": "How big is the network you need to model?",
        "subtitle": "Scale is the biggest driver of platform choice for grid work.",
        "image": T.IMG_ENERGY,
        "options": [
            {"label": "A national / regional transmission grid",
             "desc": "Very large — thousands of nodes or more.",
             "next": "q_grid_detail"},
            {"label": "A microgrid, campus or distribution feeder",
             "desc": "Medium scale with renewables and storage.",
             "next": "res_grid_micro"},
            {"label": "A few buses around my device under test",
             "desc": "A focused model centred on the equipment you're testing.",
             "next": "res_grid_small"},
        ],
    },
    "q_grid_detail": {
        "type": "question",
        "title": "Which matters more for this study?",
        "subtitle": "Switching detail and wide-area stability point to different solvers.",
        "image": T.IMG_ENERGY,
        "options": [
            {"label": "Fast switching detail (EMT) across the network",
             "desc": "Full electromagnetic-transient fidelity at scale.",
             "next": "res_grid_emt_large"},
            {"label": "Wide-area stability with thousands of buses",
             "desc": "Phasor / RMS transient-stability studies.",
             "next": "res_grid_phasor"},
            {"label": "Both EMT and stability together",
             "desc": "Detailed transients plus large-network behaviour.",
             "next": "res_grid_emt_large"},
        ],
    },
    "q_pe_fidelity": {
        "type": "question",
        "title": "What switching fidelity do you need?",
        "subtitle": "Switching frequency decides whether you need FPGA speed or CPU is enough.",
        "image": T.IMG_PE,
        "options": [
            {"label": "Very high — sub-microsecond FPGA switching",
             "desc": "High-frequency converters that must stay accurate in real time.",
             "next": "q_pe_scale"},
            {"label": "Standard CPU-based EMT is enough",
             "desc": "Moderate switching where CPU fidelity does the job.",
             "next": "res_pe_cpu"},
            {"label": "Modular multilevel converter / HVDC",
             "desc": "Hundreds of submodules — STATCOM, HVDC, large converters.",
             "next": "res_mmc"},
        ],
    },
    "q_pe_scale": {
        "type": "question",
        "title": "How large is the FPGA / channel demand?",
        "subtitle": "This sizes the simulator behind your fast power-electronics models.",
        "image": T.IMG_PE,
        "options": [
            {"label": "A focused converter or two — mid-range is fine",
             "desc": "High fidelity without buying channels you won't use.",
             "next": "res_pe_med"},
            {"label": "Many converters and high channel count",
             "desc": "Maximum FPGA and I/O for dense, demanding setups.",
             "next": "res_pe_high"},
        ],
    },

    # ===================================================================== #
    #  JOURNEY 2 — SIMULATE A DOMAIN
    # ===================================================================== #
    "q_domain_pick": {
        "type": "question",
        "title": "Which domain do you work in?",
        "subtitle": "We'll route you to the platform, solver and hardware built for it.",
        "image": T.IMG_RESEARCH,
        "options": [
            {"label": "Power systems & grids",
             "desc": "Transmission, distribution, microgrids and protection.",
             "next": "q_grid_scale"},
            {"label": "Power electronics & converters",
             "desc": "Inverters, rectifiers and high-frequency switching.",
             "next": "q_pe_fidelity"},
            {"label": "Motors, drives & e-mobility",
             "desc": "Electric machines and EV powertrains.",
             "next": "res_drive_sim"},
            {"label": "Communication networks & cybersecurity",
             "desc": "Comms layer emulation and attack scenarios.",
             "next": "res_comms"},
            {"label": "Autonomous systems & ADAS",
             "desc": "Perception, sensors and 3D scenarios.",
             "next": "q_autonomy"},
            {"label": "Aerospace & defense",
             "desc": "Avionics and aerospace real-time simulation.",
             "next": "res_aero"},
        ],
    },
    "q_autonomy": {
        "type": "question",
        "title": "Which part of the autonomy stack?",
        "subtitle": "From synthetic worlds to direct sensor injection — we have each layer.",
        "image": T.IMG_AUTONOMY,
        "options": [
            {"label": "Perception & sensor-fusion in a 3D world",
             "desc": "Generate environments and synthetic camera/LiDAR/radar.",
             "next": "res_autonomy_sim"},
            {"label": "Camera-ECU testing with image injection",
             "desc": "Feed manipulated imagery straight into the camera ECU.",
             "next": "res_sensor_iface"},
            {"label": "Full vehicle HIL with sensors + dynamics",
             "desc": "Close the loop with sensors, dynamics and real-time hardware.",
             "next": "res_autonomy_hil"},
        ],
    },

    # ===================================================================== #
    #  JOURNEY 3 — BUILD A LAB / TURNKEY BENCH
    # ===================================================================== #
    "q_turnkey_pick": {
        "type": "question",
        "title": "What kind of bench do you need?",
        "subtitle": "Pick a ready-to-run bench, or have OPAL-RT engineer the whole system.",
        "image": T.IMG_PE,
        "options": [
            {"label": "Power-electronics & drives bench",
             "desc": "Ready-to-run for converters, drives and smart-grid work.",
             "next": "res_bench_pe"},
            {"label": "Power hardware-in-the-loop (real power)",
             "desc": "Couple real power equipment to a virtual grid.",
             "next": "res_phil_bench"},
            {"label": "Motor / EV powertrain bench",
             "desc": "Dedicated e-motor and powertrain validation.",
             "next": "res_drive_bench"},
            {"label": "HVDC / transmission bench",
             "desc": "Validate HVDC control and protection at MMC scale.",
             "next": "res_hvdc"},
            {"label": "Engineer the whole system for me",
             "desc": "Turnkey: requirements to handover, built by OPAL-RT.",
             "next": "res_integration"},
        ],
    },

    # ===================================================================== #
    #  JOURNEY 4 — ACADEMIA
    # ===================================================================== #
    "q_academia_pick": {
        "type": "question",
        "title": "What does your teaching program need?",
        "subtitle": "OPAL-RT equips classrooms with the same tools industry uses.",
        "image": T.IMG_RESEARCH,
        "options": [
            {"label": "An affordable simulator for student labs",
             "desc": "OPAL-RT-grade RCP/HIL at the lowest entry price.",
             "next": "res_edu_sim"},
            {"label": "Hands-on power-electronics kits",
             "desc": "Modular kits students build, control and test.",
             "next": "res_imperix"},
            {"label": "Ready-made course material",
             "desc": "Structured content for real-time simulation & power.",
             "next": "res_courseware"},
            {"label": "A complete teaching bench",
             "desc": "A turnkey bench for the lab.",
             "next": "res_bench_pe"},
            {"label": "Training for faculty & students",
             "desc": "On-site, remote and self-paced options.",
             "next": "res_training"},
        ],
    },

    # ===================================================================== #
    #  JOURNEY 5 — SERVICES
    # ===================================================================== #
    "q_services_pick": {
        "type": "question",
        "title": "How can OPAL-RT's team help?",
        "subtitle": "From running the study to keeping you productive day to day.",
        "image": T.IMG_RESEARCH,
        "options": [
            {"label": "Run modelling / EMT / grid-integration studies",
             "desc": "Our engineers do the heavy analysis for you.",
             "next": "res_consulting"},
            {"label": "Engineer and deliver a turnkey simulator",
             "desc": "Custom modelling, software and full integration.",
             "next": "res_integration"},
            {"label": "Train our team",
             "desc": "Build in-house expertise quickly.",
             "next": "res_training"},
            {"label": "Help while we're up and running",
             "desc": "Engineer-backed support, knowledge base and downloads.",
             "next": "res_support"},
        ],
    },

    # ===================================================================== #
    #  JOURNEY 6 — BROWSE BY PRODUCT TYPE
    # ===================================================================== #
    "q_browse_pick": {
        "type": "question",
        "title": "What type of product?",
        "subtitle": "Jump straight into the category you already have in mind.",
        "image": T.HERO,
        "options": [
            {"label": "Software platforms",
             "desc": "RT-LAB, HYPERSIM, SPS, 4DV-Sim.",
             "next": "q_browse_platforms"},
            {"label": "Solvers & toolboxes",
             "desc": "eHS, ARTEMiS, ePHASORSIM, MMC, EXata CPS and more.",
             "next": "q_browse_toolboxes"},
            {"label": "Simulators (hardware)",
             "desc": "The OP4500 / OP5000 XG2 family.",
             "next": "q_browse_sims"},
            {"label": "Test benches",
             "desc": "Turnkey benches for PE, PHIL, drives and HVDC.",
             "next": "q_browse_benches"},
            {"label": "Hardware interfaces & I/O",
             "desc": "Expansion, cards, conditioning and sensor interfaces.",
             "next": "q_browse_io"},
            {"label": "Communication protocols",
             "desc": "IEC 61850, DNP3, CAN, ARINC 429 and others.",
             "next": "res_protocols"},
        ],
    },
    "q_browse_platforms": {
        "type": "question",
        "title": "Which platform fits best?",
        "subtitle": "Each platform targets a different kind of model.",
        "image": T.IMG_RT_LAB,
        "options": [
            {"label": "Multi-domain Simulink platform",
             "desc": "HIL, RCP and SIL across CPU and FPGA — RT-LAB.",
             "next": "res_rt_lab"},
            {"label": "Large-scale power-system platform",
             "desc": "National-grid EMT and SIL — HYPERSIM.",
             "next": "res_hypersim"},
            {"label": "SimPowerSystems community workflow",
             "desc": "Stay in your existing SPS modelling flow.",
             "next": "res_sps"},
            {"label": "3D autonomy simulation platform",
             "desc": "Virtual worlds and synthetic sensors — 4DV-Sim.",
             "next": "res_autonomy_sim"},
        ],
    },
    "q_browse_toolboxes": {
        "type": "question",
        "title": "What do you need the solver to do?",
        "subtitle": "Pick the capability and we'll name the toolbox.",
        "image": T.IMG_PE,
        "options": [
            {"label": "Sub-µs FPGA power electronics",
             "desc": "Fast switching circuits on FPGA — eHS.",
             "next": "res_ehs_tool"},
            {"label": "High-fidelity CPU EMT",
             "desc": "Enhanced fixed-step EMT — ARTEMiS.",
             "next": "res_artemis"},
            {"label": "Large-network phasor / RMS",
             "desc": "Thousands of buses in real time — ePHASORSIM.",
             "next": "res_ephasor"},
            {"label": "Modular multilevel converters",
             "desc": "Hundreds of submodules on FPGA — MMC.",
             "next": "res_mmc"},
            {"label": "Comms & cybersecurity emulation",
             "desc": "Network layer + attack studies — EXata CPS.",
             "next": "res_exata"},
            {"label": "Custom FPGA I/O from Simulink",
             "desc": "Generate FPGA firmware without HDL — RT-XSG.",
             "next": "res_rtxsg"},
            {"label": "Co-simulation across tools",
             "desc": "Synchronize multiple solvers — Orchestra.",
             "next": "res_orchestra"},
            {"label": "Use eHS inside NI VeriStand",
             "desc": "Keep your NI framework — VeriStand add-on.",
             "next": "res_veristand"},
        ],
    },
    "q_browse_sims": {
        "type": "question",
        "title": "Which performance tier?",
        "subtitle": "From compact entry systems to the flagship.",
        "image": T.IMG_OP5707,
        "options": [
            {"label": "Entry / compact",
             "desc": "Sub-µs steps, up to 140 channels — OP4605XG2.",
             "next": "res_sim_entry"},
            {"label": "Mid-range workhorse",
             "desc": "6-core CPU + FPGA, desktop — OP4610XG2.",
             "next": "res_sim_mid"},
            {"label": "CPU co-simulation focused",
             "desc": "Core count over dense I/O — OP5025XG2.",
             "next": "res_sim_cpu"},
            {"label": "High-performance (compute + PCIe)",
             "desc": "Xeon and six PCIe slots — OP5033XG2.",
             "next": "res_sim_perf"},
            {"label": "High-end flagship (max FPGA + I/O)",
             "desc": "Xeon Gold, large FPGA, 8 I/O modules — OP5707XG2.",
             "next": "res_sim_high"},
        ],
    },
    "q_browse_benches": {
        "type": "question",
        "title": "Which bench?",
        "subtitle": "Ready-to-run benches for each kind of program.",
        "image": T.IMG_PE,
        "options": [
            {"label": "Power electronics (OP1300)",
             "desc": "Converters, drives and smart-grid work.",
             "next": "res_bench_pe"},
            {"label": "PHIL (real power)",
             "desc": "Real power exchange with a virtual grid.",
             "next": "res_phil_bench"},
            {"label": "Motor / EV drive",
             "desc": "E-motor and powertrain validation.",
             "next": "res_drive_bench"},
            {"label": "HVDC",
             "desc": "HVDC control and protection at MMC scale.",
             "next": "res_hvdc"},
            {"label": "Teaching kits (IMPERIX)",
             "desc": "Hands-on power-electronics module kits.",
             "next": "res_imperix"},
        ],
    },
    "q_browse_io": {
        "type": "question",
        "title": "What do you need to add?",
        "subtitle": "Grow an existing system or complete your signal chain.",
        "image": T.IMG_RESEARCH,
        "options": [
            {"label": "More channels for an existing simulator",
             "desc": "Expansion units over a high-speed link.",
             "next": "res_io_expansion"},
            {"label": "I/O cards, conditioning & optical links",
             "desc": "High-precision cards and accessories.",
             "next": "res_io_cards"},
            {"label": "Camera-ECU / autonomous sensor interface",
             "desc": "Direct image injection for autonomy.",
             "next": "res_sensor_iface"},
        ],
    },
}

# --------------------------------------------------------------------------- #
#  RESULT LEAVES   id: (primary, [also...], headline, rationale)
#  Every catalog product id appears as a `primary` at least once.
# --------------------------------------------------------------------------- #
RESULTS = {
    # ---- Journey 1: test & validate ----------------------------------- #
    "res_sil": ("rt_lab", ["artemis", "hypersim"],
        "Start in software — no hardware required",
        "You're validating models and code before committing to hardware. RT-LAB runs "
        "your Simulink models in SIL today and moves to HIL or RCP on the very same "
        "platform when your hardware is ready."),
    "res_phil_bench": ("phil_bench", ["op5707", "ehs"],
        "Exchange real power with a virtual grid",
        "PHIL couples real power equipment to the simulation through a power amplifier. "
        "This integrated bench gives you that closed loop safely and at high fidelity."),
    "res_drive_hil": ("efpgasim", ["op5707", "edrivesim"],
        "Sub-microsecond motor & inverter HIL",
        "Testing a real drive or inverter controller needs FPGA-fast machine models. "
        "eFPGASIM pairs the eHS solver with OPAL-RT hardware to keep the control loop "
        "accurate in real time."),
    "res_comms": ("exata_cps", ["hypersim", "protocols"],
        "Test the grid and its network together",
        "You care about communication behaviour and cybersecurity, not just power. "
        "EXata CPS emulates the network layer inside HYPERSIM/RT-LAB so you can study "
        "protocols and the impact of attacks on a live simulated grid."),
    "res_autonomy_hil": ("fourdv_sim", ["sensor_iface", "op5707"],
        "A virtual proving ground for autonomy",
        "Full vehicle HIL needs synthetic worlds plus real sensor signals. 4DV-Sim "
        "generates the 3D environment and sensor data; pair it with the sensor "
        "interface and a high-end simulator to close the loop."),
    "res_aero": ("rt_lab", ["op4610", "protocols"],
        "Real-time HIL for avionics & aerospace",
        "RT-LAB drives aerospace HIL with the right interfaces and avionics protocols "
        "such as ARINC 429, on hardware sized to your rig."),
    "res_grid_micro": ("emegasim", ["op4610", "artemis"],
        "EMT for microgrids & renewables",
        "At microgrid or feeder scale you want detailed EMT without national-grid "
        "overhead. eMEGASIM delivers that in Simulink, on a mid-range simulator."),
    "res_grid_small": ("rt_lab", ["op4610", "artemis"],
        "A few buses around your device",
        "When the network is small and centred on your device under test, RT-LAB with "
        "ARTEMiS gives you accurate EMT on an efficient simulator — no large-scale "
        "platform required."),
    "res_grid_emt_large": ("hypersim", ["op5707", "artemis"],
        "EMT at national-grid scale",
        "Modelling switching detail across a very large network is exactly what "
        "HYPERSIM was built for — proven past 30,000 nodes with automatic "
        "parallelization and protection in mind."),
    "res_grid_phasor": ("ephasorsim", ["hypersim", "op5025"],
        "Wide-area stability, thousands of buses",
        "Stability rather than switching detail points to a phasor/RMS solver. "
        "ePHASORSIM runs huge networks in real time and imports your PSS®E or "
        "DIgSILENT models directly."),
    "res_pe_cpu": ("artemis", ["op4610", "rt_lab"],
        "High-fidelity EMT on CPU",
        "When standard CPU EMT is enough, ARTEMiS gets hard-real-time accuracy from "
        "your Simulink/SPS power-electronics models without FPGA complexity."),
    "res_mmc": ("mmc", ["op5707", "ehs"],
        "Modular multilevel converters in real time",
        "Hundreds of submodules — HVDC, STATCOM, large converters — demand FPGA. The "
        "MMC toolbox models these topologies in real time, typically on a high-end "
        "simulator."),
    "res_pe_med": ("ehs", ["op5033", "rt_lab"],
        "Sub-µs converter HIL, right-sized",
        "For a focused converter or two at FPGA speed, eHS on a capable simulator gives "
        "you sub-microsecond fidelity without over-buying channels."),
    "res_pe_high": ("op5707", ["ehs", "mmc"],
        "FPGA power electronics at maximum scale",
        "Many converters and dense I/O call for the flagship simulator's large FPGA and "
        "channel count, driven by the eHS and MMC solvers."),
    "res_rcp_pe": ("rt_lab", ["op4610", "ehs"],
        "Prototype converter control on real-time hardware",
        "RCP runs your new control law on an OPAL-RT target wired to your converter. "
        "RT-LAB is the prototyping backbone; add eHS for fast power-electronics models."),
    "res_rcp_drive": ("rt_lab", ["op4610", "efpgasim"],
        "Prototype drive control fast",
        "Run your motor-control algorithm in real time with RT-LAB and FPGA drive "
        "models, then connect straight to your inverter."),
    "res_rcp_grid": ("rt_lab", ["op5025", "hypersim"],
        "Prototype grid & power-system control",
        "RT-LAB executes your control algorithm in real time against detailed grid "
        "models — step up to HYPERSIM for large networks."),
    "res_rcp_general": ("rt_lab", ["op4512", "op4610"],
        "A flexible real-time prototyping target",
        "For a general or multi-domain prototype, RT-LAB on a compact simulator is the "
        "fastest path from a Simulink model to real-time control."),

    # ---- Journey 2: simulate a domain --------------------------------- #
    "res_drive_sim": ("efpgasim", ["op5707", "edrivesim"],
        "FPGA drive & powertrain simulation",
        "Simulating motors and EV powertrains at high bandwidth points to eFPGASIM's "
        "FPGA machine models, scaled on OPAL-RT hardware."),
    "res_autonomy_sim": ("fourdv_sim", ["sensor_iface", "op5025"],
        "Synthetic worlds & sensor data",
        "Developing perception and sensor-fusion is exactly 4DV-Sim's job — author 3D "
        "scenarios and generate synthetic camera, LiDAR and radar before any road test."),
    "res_sensor_iface": ("sensor_iface", ["fourdv_sim", "op4610"],
        "Inject imagery straight into the camera ECU",
        "Bypass over-the-air limits: the autonomous sensor interface feeds manipulated "
        "images directly to the camera ECU for repeatable validation, paired with "
        "4DV-Sim."),

    # ---- Journey 3: build a bench ------------------------------------- #
    "res_bench_pe": ("op1300", ["ehs", "op4610"],
        "Ready-to-run power-electronics bench",
        "The OP1300 bench pairs a simulator with the interfaces and structure to start "
        "power-electronics, drives and smart-grid testing fast."),
    "res_drive_bench": ("edrivesim", ["op5707", "ehs"],
        "Motor & EV powertrain bench",
        "eDRIVEsim is a dedicated bench for e-motor and EV powertrain validation with "
        "FPGA drive fidelity."),
    "res_hvdc": ("hvdc_bench", ["mmc", "op5707"],
        "Validate HVDC control & protection",
        "The HVDC bench brings MMC-scale FPGA fidelity for verifying control algorithms "
        "and prototyping future interconnections."),
    "res_integration": ("svc_integration", ["svc_consulting", "op5707"],
        "Hand us the whole build",
        "OPAL-RT's integration team takes you from requirements to a turnkey simulator "
        "— custom modelling, software and full system integration."),

    # ---- Journey 4: academia ------------------------------------------ #
    "res_edu_sim": ("op4512", ["op4605", "courseware"],
        "An affordable simulator for student labs",
        "The OP4512 is the lowest-cost route into OPAL-RT-grade RCP and HIL — ideal for "
        "teaching, with courseware to match."),
    "res_imperix": ("imperix_kits", ["op1300", "courseware"],
        "Hands-on power-electronics kits",
        "IMPERIX module kits let students build, control and test real converters "
        "alongside OPAL-RT simulation."),
    "res_courseware": ("courseware", ["imperix_kits", "svc_training"],
        "Classroom-ready course material",
        "Courseware brings real-time simulation and HIL concepts into the classroom, "
        "designed to pair with lab hardware."),
    "res_training": ("svc_training", ["svc_support", "courseware"],
        "Build your team's expertise",
        "Training spans on-site, remote, free e-Learning and custom curricula so your "
        "team gets productive quickly."),

    # ---- Journey 5: services ------------------------------------------ #
    "res_consulting": ("svc_consulting", ["svc_integration", "hypersim"],
        "Let our engineers run the study",
        "Expert consulting covers modelling, full EMT studies, IBR and grid integration "
        "and validation across PSS®E, PSCAD and EMTP-RV as well as OPAL-RT platforms."),
    "res_support": ("svc_support", ["svc_training", "svc_consulting"],
        "Stay unblocked",
        "Technical support gives you engineer-backed cases, a deep knowledge base and "
        "every manual and download through the customer Portal."),

    # ---- Journey 6: browse by product type ---------------------------- #
    "res_protocols": ("protocols", ["rt_lab", "hypersim"],
        "Speak your devices' languages",
        "OPAL-RT supports IEC 61850, DNP3, C37.118, Modbus, CAN/J1939, ARINC 429 and "
        "more, so your simulator connects cleanly to real equipment."),
    "res_rt_lab": ("rt_lab", ["ehs", "artemis"],
        "The multi-domain real-time backbone",
        "RT-LAB takes Simulink models to HIL, RCP and SIL and scales across CPU and "
        "FPGA — the flexible core for almost any project."),
    "res_hypersim": ("hypersim", ["ephasorsim", "exata_cps"],
        "Large-scale power-system platform",
        "HYPERSIM is purpose-built for utility-scale EMT and SIL, with automatic "
        "parallelization and protection/IBR studies in mind."),
    "res_sps": ("sps_software", ["artemis", "rt_lab"],
        "Stay in your SimPowerSystems flow",
        "SPS Software keeps your existing SimPowerSystems modelling intact all the way "
        "to hardware-in-the-loop."),
    "res_ehs_tool": ("ehs", ["efpgasim", "ni_veristand"],
        "Sub-µs FPGA power-electronics solver",
        "eHS solves switching circuits on FPGA at sub-microsecond steps — design in the "
        "Schematic Editor, no HDL required."),
    "res_artemis": ("artemis", ["rt_lab", "hypersim"],
        "High-fidelity CPU EMT solver",
        "ARTEMiS' enhanced fixed-step algorithms get hard-real-time accuracy from your "
        "Simulink/SPS power-system models."),
    "res_ephasor": ("ephasorsim", ["hypersim", "op5025"],
        "Real-time phasor solver for big networks",
        "ePHASORSIM runs thousands of buses in real time for wide-area stability, "
        "importing PSS®E and DIgSILENT models."),
    "res_exata": ("exata_cps", ["hypersim", "protocols"],
        "Network emulation & cybersecurity",
        "EXata CPS emulates the communication layer inside HYPERSIM/RT-LAB for protocol "
        "and cyberattack studies."),
    "res_rtxsg": ("rt_xsg", ["rt_lab", "io_cards"],
        "Custom FPGA I/O from Simulink",
        "RT-XSG generates FPGA firmware for bespoke I/O, signal processing and "
        "protocols straight from a Simulink/Xilinx flow."),
    "res_orchestra": ("orchestra", ["rt_lab", "hypersim"],
        "Orchestrate multi-tool co-simulation",
        "Orchestra synchronizes simulators and solvers from different environments into "
        "one real-time co-simulation."),
    "res_veristand": ("ni_veristand", ["ehs", "efpgasim"],
        "eHS inside NI VeriStand",
        "Keep your NI VeriStand framework and add OPAL-RT's FPGA power-electronics "
        "solving via the eHS add-on."),
    "res_sim_entry": ("op4605", ["op4512", "op4610"],
        "Compact entry simulator",
        "The OP4605XG2 delivers sub-µs steps and up to 140 channels at an accessible "
        "price — a strong first system."),
    "res_sim_mid": ("op4610", ["op4605", "op5033"],
        "The mid-range workhorse",
        "The OP4610XG2 balances a 6-core CPU and FPGA for serious converter, drive and "
        "grid work in a desktop box."),
    "res_sim_cpu": ("op5025", ["op5033", "op5707"],
        "CPU co-simulation simulator",
        "The OP5025XG2 favours core count over dense FPGA I/O — a flexible fit for large "
        "EMT and stability models."),
    "res_sim_perf": ("op5033", ["op5707", "op5025"],
        "Compute-heavy, PCIe-expandable",
        "The OP5033XG2 brings Xeon processing and six PCIe slots for large, scalable "
        "HIL systems."),
    "res_sim_high": ("op5707", ["op5033", "op5025"],
        "Flagship high-speed HIL",
        "The OP5707XG2 tops the line with Xeon Gold, a large FPGA and up to 8 I/O "
        "modules for the most demanding work."),
    "res_io_expansion": ("io_expansion", ["io_cards", "op4610"],
        "Add channels without replacing your system",
        "Expansion units extend an existing simulator with more I/O and FPGA capacity "
        "over a high-speed link."),
    "res_io_cards": ("io_cards", ["io_expansion", "rt_xsg"],
        "Complete your signal chain",
        "High-precision I/O cards, signal conditioning and SFP optical links for clean, "
        "reliable connection to your device under test."),
}


def _expand_results(results: dict) -> dict:
    """Turn the compact RESULTS tuples into full result nodes."""
    nodes = {}
    for nid, (primary, also, headline, rationale) in results.items():
        nodes[nid] = {
            "type": "result",
            "primary": primary,
            "also": also,
            "headline": headline,
            "rationale": rationale,
        }
    return nodes


# The complete graph the app walks.
NODES = {**QUESTIONS, **_expand_results(RESULTS)}


def validate(catalog_ids) -> list:
    """Return a list of integrity problems (empty list == healthy tree).

    Checks that (a) every option points to a real node, (b) every result's
    primary/also reference real catalog ids, and (c) every catalog product is
    reachable as some result's primary.
    """
    problems = []
    primaries = set()
    for nid, node in NODES.items():
        if node["type"] == "question":
            for i, opt in enumerate(node["options"]):
                if opt["next"] not in NODES:
                    problems.append(f"{nid} option {i} -> missing node '{opt['next']}'")
        else:
            primaries.add(node["primary"])
            for pid in [node["primary"], *node["also"]]:
                if pid not in catalog_ids:
                    problems.append(f"{nid} references unknown product '{pid}'")
    for pid in catalog_ids:
        if pid not in primaries:
            problems.append(f"product '{pid}' is never a primary recommendation")
    return problems


if __name__ == "__main__":
    # Smoke test: run `python tree.py` to verify tree integrity.
    import catalog
    issues = validate(set(catalog.PRODUCTS.keys()))
    if issues:
        print(f"FOUND {len(issues)} ISSUE(S):")
        for p in issues:
            print("  -", p)
    else:
        q = sum(1 for n in NODES.values() if n["type"] == "question")
        r = sum(1 for n in NODES.values() if n["type"] == "result")
        print(f"OK — tree healthy: {q} questions, {r} results, "
              f"{len(catalog.PRODUCTS)} products all reachable.")
