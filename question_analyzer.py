import re
import unicodedata

from formula_registry import (
    FORMULA_HINTS,
    FORMULA_KEYWORDS
)


# ==========================================
# CLASSIFICATION PATTERNS
# ==========================================

NUMERICAL_PATTERN = re.compile(
    r"\b("
    r"calculate|compute|solve|determine|"
    r"evaluate|find|how much|how many|"
    r"numerical|work out|estimate"
    r")\b",
    re.IGNORECASE
)

THEORY_PATTERN = re.compile(
    r"\b("
    r"explain|describe|define|compare|"
    r"difference|why|how does|"
    r"what is meant|working principle|"
    r"advantages|disadvantages"
    r")\b",
    re.IGNORECASE
)

UNIT_PATTERN = re.compile(
    r"\d+(?:\.\d+)?"
    r"(?:[eE][+-]?\d+)?"
    r"\s*"
    r"(?:[pnumkKMGTµμ]?\s*)"
    r"(?:"
    r"ohms?|Ω|Ω|"
    r"volts?|amps?|amperes?|"
    r"watts?|farads?|henrys?|henries|"
    r"seconds?|hertz|joules?|"
    r"coulombs?|siemens|"
    r"Hz|V|A|W|F|H|s|J|C|S|dB"
    r")\b",
    re.IGNORECASE
)

ASSIGNMENT_PATTERN = re.compile(
    r"\b[A-Za-z][A-Za-z0-9_]*"
    r"\s*=\s*[+-]?\d"
)


# ==========================================
# NORMALIZATION
# ==========================================

def normalize(question):

    replacements = {

        "Ω": "ohm",

        "Ω": "ohm",

        "µ": "u",

        "μ": "u",

        "β": " beta ",

        "α": " alpha ",

        "τ": " tau ",

        "η": " efficiency ",

        "’": "'",

        "−": "-"

    }

    for original, replacement in replacements.items():

        question = question.replace(
            original,
            replacement
        )

    question = unicodedata.normalize(
        "NFKD",
        question
    )

    question = "".join(

        character

        for character in question

        if not unicodedata.combining(character)

    )

    question = question.lower()

    question = re.sub(
        r"\b([a-z]+)'s\b",
        r"\1",
        question
    )

    question = re.sub(
        r"[-–—]",
        " ",
        question
    )

    question = re.sub(
        r"\s+",
        " ",
        question
    )

    return question.strip()


# ==========================================
# FORMULA SELECTION
# ==========================================

def select_formulas(question):

    normalized = normalize(question)

    scores = {}

    for name, keywords in FORMULA_KEYWORDS.items():

        score = 0

        for keyword in keywords:

            if re.search(
                rf"\b{re.escape(keyword)}\b",
                normalized
            ):

                # Specific multi-word phrases
                # receive a higher score.

                score += len(
                    keyword.split()
                )

        if score > 0:

            scores[name] = score

    # --------------------------------------
    # AMPLIFIER DISAMBIGUATION
    # --------------------------------------

    if (
        "non inverting" in normalized
        or "noninverting" in normalized
    ):

        scores.pop(
            "inverting_amplifier",
            None
        )

        scores["non_inverting_amplifier"] = max(
            scores.get(
                "non_inverting_amplifier", 0
            ),
            5
        )

    elif re.search(
        r"\binverting\b",
        normalized
    ):

        scores.pop(
            "non_inverting_amplifier",
            None
        )

    # --------------------------------------
    # RC / RL DISAMBIGUATION
    # --------------------------------------

    if re.search(
        r"\brc\b|\bcapacitor\b",
        normalized
    ) and not re.search(
        r"\brl\b|\binductor\b",
        normalized
    ):

        scores.pop(
            "rl_time_constant",
            None
        )

    if re.search(
        r"\brl\b|\binductor\b",
        normalized
    ) and not re.search(
        r"\brc\b|\bcapacitor\b",
        normalized
    ):

        scores.pop(
            "rc_time_constant",
            None
        )

    # --------------------------------------
    # POWER CALCULATION SUPPORT
    # --------------------------------------

    power_formulas = {
        "power",
        "power_current",
        "power_voltage"
    }

    if power_formulas.intersection(scores):

        scores.setdefault(
            "ohms_law",
            1
        )

    # --------------------------------------
    # ZENER MULTI-STEP CALCULATIONS
    # --------------------------------------

    if "zener" in normalized:

        for name in (
            "zener_resistor_current",
            "zener_current",
            "zener_power"
        ):

            scores.setdefault(name, 2)

    # --------------------------------------
    # RANK FORMULAS
    # --------------------------------------

    selected = sorted(

        scores,

        key=lambda name: scores[name],

        reverse=True

    )

    return selected


# ==========================================
# QUESTION CLASSIFICATION
# ==========================================

def analyze_question(question):

    normalized = normalize(question)

    numerical_intent = bool(

        NUMERICAL_PATTERN.search(
            normalized
        )

    )

    theory_intent = bool(

        THEORY_PATTERN.search(
            normalized
        )

    )

    has_values = bool(

        UNIT_PATTERN.search(question)

        or UNIT_PATTERN.search(normalized)

        or ASSIGNMENT_PATTERN.search(question)

    )

    has_numbers = bool(

        re.search(
            r"\d",
            question
        )

    )

    formulas = select_formulas(question)

    if theory_intent and (
        numerical_intent or has_values
    ):

        question_type = "mixed"

    elif numerical_intent or has_values:

        question_type = "numerical"

    elif theory_intent:

        question_type = "theory"

    elif (
        normalized.startswith("what is")
        and not has_numbers
    ):

        question_type = "theory"

    else:

        question_type = "uncertain"

    use_calculator = question_type in (

        "numerical",

        "mixed",

        "uncertain"

    )

    if not use_calculator:

        formulas = []

    elif not formulas:

        # No reliable keyword match.
        # Keep the complete formula catalogue
        # available as a fallback.

        formulas = list(
            FORMULA_HINTS
        )

    hints = {

        name: FORMULA_HINTS[name]

        for name in formulas

    }

    return {

        "question_type": question_type,

        "use_calculator": use_calculator,

        "selected_formulas": formulas,

        "formula_hints": hints,

        "has_numeric_values": has_values

    }


# ==========================================
# AUTOMATED CLASSIFICATION TESTS
# ==========================================

def run_tests():

    tests = [

        (
            "What is Kirchhoff's Current Law?",
            "theory",
            None
        ),

        (
            "Explain Thevenin's theorem.",
            "theory",
            None
        ),

        (
            "Calculate current for 12 V and 2 kΩ.",
            "numerical",
            "ohms_law"
        ),

        (
            "Calculate the power dissipated by "
            "a 100 ohm resistor carrying 2 A.",
            "numerical",
            "power_current"
        ),

        (
            "Find the RC time constant for "
            "10 kΩ and 100 µF.",
            "numerical",
            "rc_time_constant"
        ),

        (
            "Find the RL time constant for "
            "100 mH and 10 ohms.",
            "numerical",
            "rl_time_constant"
        ),

        (
            "Calculate Zener current.",
            "numerical",
            "zener_current"
        ),

        (
            "Calculate BJT collector current "
            "with beta = 100 and IB = 0.00002.",
            "numerical",
            "bjt_collector_current"
        ),

        (
            "Calculate non-inverting amplifier gain.",
            "numerical",
            "non_inverting_amplifier"
        ),

        (
            "Explain and calculate capacitor energy.",
            "mixed",
            "capacitor_energy"
        ),

        (
            "What is the current when V = 12 "
            "and R = 1000?",
            "numerical",
            "ohms_law"
        ),

        (
            "Calculate voltage gain in decibels.",
            "numerical",
            "voltage_gain_db"
        )

    ]

    passed = 0

    for question, expected_type, expected_formula in tests:

        result = analyze_question(question)

        correct_type = (

            result["question_type"]

            == expected_type

        )

        correct_formula = (

            expected_formula is None

            or expected_formula in

            result["selected_formulas"]

        )

        if correct_type and correct_formula:

            passed += 1

            status = "PASS"

        else:

            status = "FAIL"

        print(f"\n{status} | {question}")

        print(
            "Type:",
            result["question_type"]
        )

        print(
            "Formulas:",
            result["selected_formulas"]
        )

    print(
        f"\nPassed: {passed}/{len(tests)}"
    )

    if passed != len(tests):

        raise SystemExit(1)


# ==========================================
# TERMINAL INTERFACE
# ==========================================

if __name__ == "__main__":

    import sys
    import json

    if "--test" in sys.argv:

        run_tests()

    else:

        while True:

            question = input(
                "\nQuestion (exit to quit): "
            )

            if question.strip().lower() == "exit":

                break

            if not question.strip():

                continue

            print(

                json.dumps(

                    analyze_question(question),

                    indent=2,

                    ensure_ascii=False

                )

            )