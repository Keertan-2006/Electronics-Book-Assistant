import re
import math

from sympy import (
    Rational,
    Symbol,
    solve,
    simplify,
    N
)

from formula_registry import FORMULAS


# ==========================================
# PHYSICAL CONSTRAINTS
# ==========================================

POSITIVE_VARIABLES = {
    "R", "R1", "R2", "Req",
    "Rin", "Rg", "Rth", "RS",
    "C", "L", "tau", "G", "Pin"
}

NON_NEGATIVE_VARIABLES = {
    "t", "beta", "alpha",
    "RL", "Rf", "Pmax"
}


# ==========================================
# VALIDATE NUMERICAL INPUT
# ==========================================

def parse_number(value):

    if isinstance(value, bool):

        raise ValueError(
            "Boolean values are not numerical inputs."
        )

    text = str(value).strip()

    if len(text) > 100:

        raise ValueError(
            "Numerical input is too long."
        )

    pattern = (
        r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"
        r"(?:[eE][+-]?\d+)?"
    )

    fraction_pattern = (
        r"[+-]?\d+/[+-]?\d+"
    )

    if not (
        re.fullmatch(pattern, text)
        or re.fullmatch(fraction_pattern, text)
    ):

        raise ValueError(
            f"Invalid numerical input: {value}. "
            "Convert units before calculation."
        )

    result = Rational(text)

    if result.is_finite is not True:

        raise ValueError(
            "Input must be finite."
        )

    if not math.isfinite(float(result)):

        raise ValueError(
            "Input exceeds numerical range."
        )

    return result


# ==========================================
# PHYSICAL VALIDATION
# ==========================================

def validate_physical_value(name, value):

    if name in POSITIVE_VARIABLES:

        if value.is_positive is not True:

            raise ValueError(
                f"{name} must be greater than zero."
            )

    if name in NON_NEGATIVE_VARIABLES:

        if value.is_nonnegative is not True:

            raise ValueError(
                f"{name} cannot be negative."
            )

    if name == "alpha":

        if not 0 <= float(value) < 1:

            raise ValueError(
                "Alpha must be between 0 and 1, "
                "excluding 1."
            )

    if name == "eta":

        if not 0 <= float(value) <= 100:

            raise ValueError(
                "Efficiency must be between "
                "0 and 100 percent."
            )


# ==========================================
# FORMULA-SPECIFIC VALIDATION
# ==========================================

def validate_formula(formula_name, values):

    if formula_name == "led_resistor":

        if all(
            name in values
            for name in ("Vs", "Vf", "I")
        ):

            if values["Vs"] <= values["Vf"]:

                raise ValueError(
                    "Supply voltage must exceed "
                    "LED forward voltage."
                )

            if values["I"] <= 0:

                raise ValueError(
                    "LED current must be positive."
                )

    if formula_name == "zener_resistor_current":

        if all(
            name in values
            for name in ("Vin", "VZ")
        ):

            if values["Vin"] < values["VZ"]:

                raise ValueError(
                    "Supply voltage is below "
                    "Zener voltage."
                )

    if formula_name == "zener_current":

        if "IZ" in values:

            if values["IZ"] < 0:

                raise ValueError(
                    "Negative Zener current indicates "
                    "the assumed regulation model "
                    "is not valid."
                )

    if formula_name == "voltage_gain_db":

        if "Av" in values:

            if values["Av"] == 0:

                raise ValueError(
                    "Zero voltage gain has no "
                    "finite decibel value."
                )


# ==========================================
# CALCULATOR
# ==========================================

def calculate(formula_name, values, unknown):

    if formula_name not in FORMULAS:

        raise ValueError(
            f"Unsupported formula: {formula_name}"
        )

    if not isinstance(values, dict):

        raise ValueError(
            "Known values must be a dictionary."
        )

    equation = FORMULAS[formula_name]

    symbol_map = {
        str(symbol): symbol
        for symbol in equation.free_symbols
    }

    if unknown not in symbol_map:

        raise ValueError(
            f"Invalid unknown variable: {unknown}"
        )

    target = symbol_map[unknown]

    required = set(symbol_map) - {unknown}

    supplied = set(values)

    if supplied != required:

        missing = required - supplied

        extra = supplied - required

        raise ValueError(
            f"Missing variables: {sorted(missing)}. "
            f"Unexpected variables: {sorted(extra)}."
        )

    parsed_values = {}

    substitutions = {}

    for name, value in values.items():

        parsed = parse_number(value)

        validate_physical_value(
            name, parsed
        )

        parsed_values[name] = parsed

        substitutions[
            symbol_map[name]
        ] = parsed

    validate_formula(
        formula_name,
        parsed_values
    )

    substituted = equation.subs(
        substitutions
    )

    # Electronics variables are real-valued.
    # This also assists solving absolute-value
    # and logarithmic equations.

    real_target = Symbol(
        unknown,
        real=True
    )

    real_equation = substituted.subs(
        target,
        real_target
    )

    solutions = solve(
        real_equation,
        real_target
    )

    valid_solutions = []

    for solution in solutions:

        solution = simplify(solution)

        if solution.free_symbols:

            continue

        if solution.is_real is not True:

            continue

        if solution.is_finite is not True:

            continue

        try:

            validate_physical_value(
                unknown,
                solution
            )

            completed_values = {
                **parsed_values,
                unknown: solution
            }

            validate_formula(
                formula_name,
                completed_values
            )

            # Substitute the solution back
            # into the original equation.

            verification = equation.subs({
                **substitutions,
                target: solution
            })

            residual = simplify(
                equation.lhs.subs({
                    **substitutions,
                    target: solution
                })
                -
                equation.rhs.subs({
                    **substitutions,
                    target: solution
                })
            )

            if residual != 0:

                if residual.is_finite is not True:

                    continue

                if abs(float(N(residual))) > 1e-9:

                    continue

            if solution not in valid_solutions:

                valid_solutions.append(solution)

        except (
            ValueError,
            TypeError,
            OverflowError
        ):

            continue

    if not valid_solutions:

        raise ValueError(
            "No valid physical solution found."
        )

    if len(valid_solutions) != 1:

        raise ValueError(
            "Multiple valid solutions found. "
            "Additional constraints are required."
        )

    result = valid_solutions[0]

    numerical_result = float(N(result, 15))

    if not math.isfinite(numerical_result):

        raise ValueError(
            "Invalid numerical result."
        )

    return {

        "formula_name": formula_name,

        "formula": str(equation),

        "substituted": str(substituted),

        "unknown": unknown,

        "exact_result": str(result),

        "result": numerical_result,

        "verified": True

    }


# ==========================================
# AUTOMATED CALCULATOR TESTS
# ==========================================

def run_tests():

    tests = [

        (
            "ohms_law",
            {"V": 12, "R": 2000},
            "I",
            0.006
        ),

        (
            "power",
            {"V": 12, "I": 0.5},
            "P",
            6
        ),

        (
            "power_current",
            {"I": 2, "R": 5},
            "P",
            20
        ),

        (
            "power_voltage",
            {"V": 10, "R": 5},
            "P",
            20
        ),

        (
            "electrical_energy",
            {"P": 10, "t": 60},
            "E",
            600
        ),

        (
            "conductance",
            {"R": 1000},
            "G",
            0.001
        ),

        (
            "series_resistance",
            {"R1": 100, "R2": 200},
            "Req",
            300
        ),

        (
            "parallel_resistance",
            {"R1": 100, "R2": 100},
            "Req",
            50
        ),

        (
            "voltage_divider",
            {"Vin": 12, "R1": 1000, "R2": 1000},
            "Vout",
            6
        ),

        (
            "current_divider",
            {"IT": 0.01, "R1": 100, "R2": 100},
            "I1",
            0.005
        ),

        (
            "thevenin_norton",
            {"Vth": 10, "Rth": 100},
            "IN",
            0.1
        ),

        (
            "maximum_power_transfer",
            {"Vth": 12, "Rth": 6},
            "Pmax",
            6
        ),

        (
            "thevenin_load_current",
            {"Vth": 12, "Rth": 100, "RL": 200},
            "IL",
            0.04
        ),

        (
            "efficiency",
            {"Pout": 80, "Pin": 100},
            "eta",
            80
        ),

        (
            "capacitor_charge",
            {"C": 0.0001, "V": 10},
            "Q",
            0.001
        ),

        (
            "capacitor_energy",
            {"C": 0.0001, "V": 10},
            "E",
            0.005
        ),

        (
            "inductor_energy",
            {"L": 0.1, "I": 2},
            "E",
            0.2
        ),

        (
            "rc_time_constant",
            {"R": 10000, "C": 0.0001},
            "tau",
            1
        ),

        (
            "rl_time_constant",
            {"L": 0.1, "R": 100},
            "tau",
            0.001
        ),

        (
            "rc_charging",
            {
                "Vs": 10,
                "R": 1000,
                "C": 0.001,
                "t": 1
            },
            "VC",
            10 * (1 - math.exp(-1))
        ),

        (
            "rc_discharging",
            {
                "V0": 10,
                "R": 1000,
                "C": 0.001,
                "t": 1
            },
            "VC",
            10 * math.exp(-1)
        ),

        (
            "led_resistor",
            {"Vs": 5, "Vf": 2, "I": 0.02},
            "R",
            150
        ),

        (
            "zener_resistor_current",
            {"Vin": 12, "VZ": 5.1, "RS": 1000},
            "IR",
            0.0069
        ),

        (
            "zener_current",
            {"IR": 0.01, "IL": 0.004},
            "IZ",
            0.006
        ),

        (
            "zener_power",
            {"VZ": 5.1, "IZ": 0.02},
            "PZ",
            0.102
        ),

        (
            "bjt_collector_current",
            {"beta": 100, "IB": 0.00002},
            "IC",
            0.002
        ),

        (
            "bjt_emitter_current",
            {"IC": 0.002, "IB": 0.00002},
            "IE",
            0.00202
        ),

        (
            "bjt_alpha",
            {"beta": 100},
            "alpha",
            100 / 101
        ),

        (
            "transistor_power",
            {"VCE": 5, "IC": 0.02},
            "PD",
            0.1
        ),

        (
            "inverting_amplifier",
            {"Rf": 10000, "Rin": 1000},
            "Av",
            -10
        ),

        (
            "non_inverting_amplifier",
            {"Rf": 9000, "Rg": 1000},
            "Av",
            10
        ),

        (
            "voltage_gain_db",
            {"Av": 100},
            "AdB",
            40
        )

    ]

    passed = 0

    print("\nCALCULATOR TESTS\n")

    for name, values, unknown, expected in tests:

        try:

            result = calculate(
                name,
                values,
                unknown
            )

            actual = result["result"]

            if math.isclose(
                actual,
                expected,
                rel_tol=1e-8,
                abs_tol=1e-10
            ):

                passed += 1

                print(
                    f"PASS | {name} | "
                    f"{actual:.8g}"
                )

            else:

                print(
                    f"FAIL | {name} | "
                    f"Expected {expected}, "
                    f"got {actual}"
                )

        except Exception as error:

            print(
                f"FAIL | {name} | {error}"
            )

    print(
        f"\nPassed: {passed}/{len(tests)}"
    )

    print(
        f"Accuracy on test cases: "
        f"{100 * passed / len(tests):.2f}%"
    )

    if passed != len(tests):

        raise SystemExit(1)


if __name__ == "__main__":

    run_tests()