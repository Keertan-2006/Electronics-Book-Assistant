from sympy import symbols, Eq, Rational, exp, log, Abs


# ==========================================
# SYMBOLS
# ==========================================

V, I, R, P = symbols("V I R P")

R1, R2, Req = symbols("R1 R2 Req")

Vin, Vout = symbols("Vin Vout")

C, L, tau = symbols("C L tau")

Vs, Vf = symbols("Vs Vf")

Av, Rf, Rin, Rg = symbols("Av Rf Rin Rg")

E, t, G, Q = symbols("E t G Q")

I1, IT = symbols("I1 IT")

Vth, Rth, IN = symbols("Vth Rth IN")

Pmax, RL, IL = symbols("Pmax RL IL")

eta, Pout, Pin = symbols("eta Pout Pin")

VC, V0 = symbols("VC V0")

IC, IB, IE = symbols("IC IB IE")

beta, alpha = symbols("beta alpha")

IR, IZ, VZ, RS, PZ = symbols("IR IZ VZ RS PZ")

AdB, PD, VCE = symbols("AdB PD VCE")


# ==========================================
# FORMULA REGISTRY
# ==========================================

FORMULA_REGISTRY = {

    # --------------------------------------
    # BASIC ELECTRICAL FORMULAS
    # --------------------------------------

    "ohms_law": {
        "equation": Eq(V, I * R),
        "hint": "V = I * R",
        "keywords": [
            "ohm", "resistance", "resistor",
            "current", "voltage"
        ]
    },

    "power": {
        "equation": Eq(P, V * I),
        "hint": "P = V * I",
        "keywords": [
            "power", "watt", "dissipation",
            "dissipated"
        ]
    },

    "power_current": {
        "equation": Eq(P, I**2 * R),
        "hint": "P = I^2 * R",
        "keywords": [
            "power", "heating", "dissipation",
            "dissipated"
        ]
    },

    "power_voltage": {
        "equation": Eq(P, V**2 / R),
        "hint": "P = V^2 / R",
        "keywords": [
            "power", "dissipation", "dissipated"
        ]
    },

    "electrical_energy": {
        "equation": Eq(E, P * t),
        "hint": "E = P * t",
        "keywords": [
            "energy", "joule", "consumption"
        ]
    },

    "conductance": {
        "equation": Eq(G, 1 / R),
        "hint": "G = 1 / R",
        "keywords": [
            "conductance", "siemens"
        ]
    },

    # --------------------------------------
    # RESISTIVE NETWORKS
    # --------------------------------------

    "series_resistance": {
        "equation": Eq(Req, R1 + R2),
        "hint": "Req = R1 + R2",
        "keywords": [
            "series resistance",
            "resistors in series",
            "connected in series"
        ]
    },

    "parallel_resistance": {
        "equation": Eq(
            Req, R1 * R2 / (R1 + R2)
        ),
        "hint": "Req = R1 * R2 / (R1 + R2)",
        "keywords": [
            "parallel resistance",
            "resistors in parallel",
            "connected in parallel"
        ]
    },

    "voltage_divider": {
        "equation": Eq(
            Vout, Vin * R2 / (R1 + R2)
        ),
        "hint": "Vout = Vin * R2 / (R1 + R2)",
        "keywords": [
            "voltage divider",
            "potential divider",
            "divider circuit"
        ]
    },

    "current_divider": {
        "equation": Eq(
            I1, IT * R2 / (R1 + R2)
        ),
        "hint": "I1 = IT * R2 / (R1 + R2)",
        "keywords": [
            "current divider",
            "branch current"
        ]
    },

    "thevenin_norton": {
        "equation": Eq(IN, Vth / Rth),
        "hint": "IN = Vth / Rth",
        "keywords": [
            "thevenin", "norton",
            "norton current"
        ]
    },

    "maximum_power_transfer": {
        "equation": Eq(
            Pmax, Vth**2 / (4 * Rth)
        ),
        "hint": (
            "Pmax = Vth^2 / (4 * Rth), "
            "when RL = Rth > 0"
        ),
        "keywords": [
            "maximum power",
            "maximum power transfer",
            "matched load"
        ]
    },

    "thevenin_load_current": {
        "equation": Eq(
            IL, Vth / (Rth + RL)
        ),
        "hint": "IL = Vth / (Rth + RL)",
        "keywords": [
            "thevenin", "load current",
            "thevenin equivalent"
        ]
    },

    "efficiency": {
        "equation": Eq(
            eta, 100 * Pout / Pin
        ),
        "hint": "eta = 100 * Pout / Pin (percent)",
        "keywords": [
            "efficiency",
            "input power", "output power"
        ]
    },

    # --------------------------------------
    # CAPACITORS AND INDUCTORS
    # --------------------------------------

    "capacitor_charge": {
        "equation": Eq(Q, C * V),
        "hint": "Q = C * V",
        "keywords": [
            "capacitor charge",
            "charge stored",
            "capacitance", "coulomb"
        ]
    },

    "capacitor_energy": {
        "equation": Eq(
            E, Rational(1, 2) * C * V**2
        ),
        "hint": "E = 0.5 * C * V^2",
        "keywords": [
            "capacitor energy",
            "energy stored",
            "capacitor"
        ]
    },

    "inductor_energy": {
        "equation": Eq(
            E, Rational(1, 2) * L * I**2
        ),
        "hint": "E = 0.5 * L * I^2",
        "keywords": [
            "inductor energy",
            "magnetic energy",
            "inductor"
        ]
    },

    "rc_time_constant": {
        "equation": Eq(tau, R * C),
        "hint": "tau = R * C",
        "keywords": [
            "time constant",
            "rc circuit", "rc network",
            "capacitor charging",
            "capacitor discharging"
        ]
    },

    "rl_time_constant": {
        "equation": Eq(tau, L / R),
        "hint": "tau = L / R",
        "keywords": [
            "time constant",
            "rl circuit", "rl network",
            "inductor"
        ]
    },

    "rc_charging": {
        "equation": Eq(
            VC, Vs * (1 - exp(-t / (R * C)))
        ),
        "hint": (
            "VC = Vs * (1 - exp(-t/(R*C))), "
            "initial capacitor voltage = 0"
        ),
        "keywords": [
            "rc charging",
            "capacitor charging",
            "charging capacitor",
            "charging voltage",
            "capacitor voltage"
        ]
    },

    "rc_discharging": {
        "equation": Eq(
            VC, V0 * exp(-t / (R * C))
        ),
        "hint": "VC = V0 * exp(-t/(R*C))",
        "keywords": [
            "rc discharging",
            "capacitor discharging",
            "discharging capacitor",
            "discharge voltage"
        ]
    },

    # --------------------------------------
    # DIODES AND ZENER DIODES
    # --------------------------------------

    "led_resistor": {
        "equation": Eq(
            R, (Vs - Vf) / I
        ),
        "hint": "R = (Vs - Vf) / I",
        "keywords": [
            "led", "light emitting diode",
            "forward voltage",
            "current limiting resistor"
        ]
    },

    "zener_resistor_current": {
        "equation": Eq(
            IR, (Vin - VZ) / RS
        ),
        "hint": (
            "IR = (Vin - VZ) / RS, "
            "assuming Zener regulation"
        ),
        "keywords": [
            "zener", "series resistor current",
            "zener regulator"
        ]
    },

    "zener_current": {
        "equation": Eq(IZ, IR - IL),
        "hint": "IZ = IR - IL",
        "keywords": [
            "zener", "zener current",
            "zener regulator"
        ]
    },

    "zener_power": {
        "equation": Eq(PZ, VZ * IZ),
        "hint": "PZ = VZ * IZ",
        "keywords": [
            "zener", "zener power",
            "zener dissipation"
        ]
    },

    # --------------------------------------
    # BIPOLAR JUNCTION TRANSISTORS
    # --------------------------------------

    "bjt_collector_current": {
        "equation": Eq(IC, beta * IB),
        "hint": (
            "IC = beta * IB "
            "(forward-active operation)"
        ),
        "keywords": [
            "bjt", "collector current",
            "base current", "beta",
            "current gain", "transistor"
        ]
    },

    "bjt_emitter_current": {
        "equation": Eq(IE, IC + IB),
        "hint": "IE = IC + IB",
        "keywords": [
            "bjt", "emitter current",
            "collector current", "base current"
        ]
    },

    "bjt_alpha": {
        "equation": Eq(
            alpha, beta / (1 + beta)
        ),
        "hint": "alpha = beta / (1 + beta)",
        "keywords": [
            "alpha", "beta",
            "common base current gain"
        ]
    },

    "transistor_power": {
        "equation": Eq(PD, VCE * IC),
        "hint": (
            "PD approximately equals VCE * IC, "
            "neglecting base power"
        ),
        "keywords": [
            "transistor power",
            "transistor dissipation",
            "bjt power", "collector dissipation"
        ]
    },

    # --------------------------------------
    # OPERATIONAL AMPLIFIERS
    # --------------------------------------

    "inverting_amplifier": {
        "equation": Eq(Av, -Rf / Rin),
        "hint": "Av = -Rf / Rin (ideal op-amp)",
        "keywords": [
            "inverting amplifier",
            "inverting op amp",
            "inverting gain",
            "amplifier gain"
        ]
    },

    "non_inverting_amplifier": {
        "equation": Eq(Av, 1 + Rf / Rg),
        "hint": "Av = 1 + Rf / Rg (ideal op-amp)",
        "keywords": [
            "non inverting",
            "noninverting",
            "amplifier gain"
        ]
    },

    "voltage_gain_db": {
        "equation": Eq(
            AdB, 20 * log(Abs(Av), 10)
        ),
        "hint": "AdB = 20 * log10(abs(Av))",
        "keywords": [
            "decibel", "db",
            "voltage gain",
            "gain in decibels"
        ]
    }

}


# ==========================================
# SHARED FORMULA EXPORTS
# ==========================================

FORMULAS = {
    name: entry["equation"]
    for name, entry in FORMULA_REGISTRY.items()
}

FORMULA_HINTS = {
    name: entry["hint"]
    for name, entry in FORMULA_REGISTRY.items()
}

FORMULA_KEYWORDS = {
    name: entry["keywords"]
    for name, entry in FORMULA_REGISTRY.items()
}


if __name__ == "__main__":

    print(
        f"Total supported formulas: "
        f"{len(FORMULA_REGISTRY)}"
    )

    for number, (name, entry) in enumerate(
        FORMULA_REGISTRY.items(),
        start=1
    ):

        print(
            f"{number}. {name}: "
            f"{entry['hint']}"
        )