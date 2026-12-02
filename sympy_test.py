from sympy import symbols, Eq, solve

V, I, R = symbols("V I R")

equation = Eq(V, I * R)

equation = equation.subs({
    V: 9,
    R: 1500
})

result = solve(equation, I)

print("Equation:", equation)
print("Exact answer:", result[0])
print("Decimal answer:", float(result[0]))