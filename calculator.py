from sympy import symbols, Eq, solve, Rational

# Define mathematical variables
V, I, R, P = symbols("V I R P")
R1, R2, Req = symbols("R1 R2 Req")
Vin, Vout = symbols("Vin Vout")
C, tau = symbols("C tau")
Vs, Vf = symbols("Vs Vf")
Av, Rf, Rin, Rg = symbols("Av Rf Rin Rg")

# Collection of electronics equations
FORMULAS = {
    "ohms_law": Eq(V, I * R),

    "power": Eq(P, V * I),

    "series_resistance": Eq(Req, R1 + R2),

    "parallel_resistance": Eq(
        Req, R1 * R2 / (R1 + R2)
    ),

    "voltage_divider": Eq(
        Vout, Vin * R2 / (R1 + R2)
    ),

    "rc_time_constant": Eq(tau, R * C),

    "led_resistor": Eq(R, (Vs - Vf) / I),

    "inverting_amplifier": Eq(Av, -Rf / Rin),

    "non_inverting_amplifier": Eq(
        Av, 1 + Rf / Rg
    )
}


def calculate(formula_name, values, unknown):

    if formula_name not in FORMULAS:
        raise ValueError("Unsupported formula")

    equation = FORMULAS[formula_name]

    # Convert input names into SymPy variables
    substitutions = {
        symbols(name): Rational(str(value))
        for name, value in values.items()
    }

    target = symbols(unknown)

    required = equation.free_symbols - {target}

    if target not in equation.free_symbols:
        raise ValueError("Invalid unknown variable")

    if set(substitutions) != required:
        raise ValueError("Missing or invalid input values")

    # Substitute known values
    substituted = equation.subs(substitutions)

    # Solve for the unknown
    solutions = solve(substituted, target)

    if len(solutions) != 1:
        raise ValueError("No unique solution")

    result = solutions[0]

    if result.is_real is not True or result.is_finite is not True:
        raise ValueError("Invalid mathematical result")

    return {
        "formula": str(equation),
        "substituted": str(substituted),
        "unknown": unknown,
        "exact_result": str(result),
        "result": float(result)
    }


if __name__ == "__main__":

    result = calculate(
        "ohms_law",
        {"V": 9, "R": 1500},
        "I"
    )

    print(result)