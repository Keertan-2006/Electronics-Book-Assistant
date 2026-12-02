import argparse
import json
import math
import time

from pathlib import Path
from statistics import mean


# ==========================================
# CONFIGURATION
# ==========================================

TOP_K = 5

REPORT_DIR = Path("data/reports")

DC = "Fiore_DC_Electrical_Circuit_Analysis.pdf"

SEMICONDUCTOR = "Fiore_Semiconductor_Devices.pdf"


# ==========================================
# BENCHMARK QUESTIONS
# ==========================================

QUESTIONS = [

    (
        "What is the relationship between resistance and conductance?",
        DC,
        [47]
    ),

    (
        "Explain the relationship between voltage, current and resistance according to Ohm's law.",
        DC,
        [78, 79]
    ),

    (
        "What does Kirchhoff's Voltage Law state?",
        DC,
        [82]
    ),

    (
        "How does Kirchhoff's Current Law apply to a circuit node?",
        DC,
        [115]
    ),

    (
        "How can a linear DC network be replaced by a voltage source and series resistance?",
        DC,
        [181]
    ),

    (
        "How do you determine the Norton equivalent current and resistance?",
        DC,
        [187]
    ),

    (
        "Under what condition does a resistive load receive maximum power?",
        DC,
        [188, 189, 190]
    ),

    (
        "How does forward bias allow current to flow through a PN junction?",
        SEMICONDUCTOR,
        [31, 32]
    ),

    (
        "What happens to the depletion region when a PN junction is reverse biased?",
        SEMICONDUCTOR,
        [32]
    ),

    (
        "Why is a Zener diode normally operated in reverse breakdown?",
        SEMICONDUCTOR,
        [47]
    ),

    (
        "Explain the operation of a half-wave rectifier during positive and negative input cycles.",
        SEMICONDUCTOR,
        [64]
    ),

    (
        "What are the advantages of full-wave rectification over half-wave rectification?",
        SEMICONDUCTOR,
        [72]
    ),

    (
        "How does a Zener regulator stabilize the output voltage of a rectifier?",
        SEMICONDUCTOR,
        [78, 79]
    ),

    (
        "Why does variation in transistor beta affect collector current and thermal stability?",
        SEMICONDUCTOR,
        [104]
    ),

    (
        "Why is DC biasing necessary for BJT amplifiers?",
        SEMICONDUCTOR,
        [116, 117]
    )

]


# ==========================================
# RETRIEVAL EVALUATION
# ==========================================

def evaluate_retrieval():

    from search import search, VERSION

    from bm25_search import bm25_search

    from hybrid_search import hybrid_search

    from rerank import rerank_search

    methods = {

        "Vector only": search,

        "BM25 only": bm25_search,

        "Hybrid RRF": hybrid_search,

        "Hybrid + Reranker": rerank_search

    }

    print("\nDataset:", VERSION)

    print("Benchmark questions:", len(QUESTIONS))

    print("\nWarming up models...")

    for method in methods.values():

        method(
            "What is electrical resistance?",
            top_k=TOP_K
        )

    report = {

        "dataset": VERSION,

        "total_questions": len(QUESTIONS),

        "top_k": TOP_K,

        "methods": {}

    }

    for name, method in methods.items():

        print("\n" + "=" * 70)

        print(name.upper())

        print("=" * 70)

        records = []

        for number, benchmark in enumerate(
            QUESTIONS,
            start=1
        ):

            question, filename, pages = benchmark

            start = time.perf_counter()

            results = method(
                question,
                top_k=TOP_K
            )

            latency = time.perf_counter() - start

            relevant_ranks = []

            retrieved = []

            for rank, result in enumerate(
                results,
                start=1
            ):

                actual_filename = Path(

                    result.get(
                        "filename",
                        result["book"]
                    )

                ).name

                actual_page = int(
                    result["page"]
                )

                relevant = (

                    actual_filename == filename

                    and actual_page in pages

                )

                if relevant:

                    relevant_ranks.append(rank)

                retrieved.append({

                    "rank": rank,

                    "filename": actual_filename,

                    "page": actual_page,

                    "chunk_id": result["id"],

                    "relevant": relevant,

                    "score": result.get(
                        "rerank_score",
                        result.get("score")
                    )

                })

            hit = int(bool(relevant_ranks))

            reciprocal_rank = (

                1 / relevant_ranks[0]

                if relevant_ranks

                else 0.0

            )

            records.append({

                "id": f"Q{number:02d}",

                "question": question,

                "expected_filename": filename,

                "expected_pages": pages,

                "hit": hit,

                "reciprocal_rank": reciprocal_rank,

                "latency_seconds": latency,

                "retrieved": retrieved

            })

            status = "HIT" if hit else "MISS"

            print(

                f"Q{number:02d} | "

                f"{status:4} | "

                f"{latency:.3f}s | "

                f"{question}"

            )

            if not hit:

                print(
                    "  Expected pages:",
                    pages
                )

                print(

                    "  Retrieved:",

                    [
                        (item["filename"], item["page"])
                        for item in retrieved
                    ]

                )

        hits = sum(
            record["hit"]
            for record in records
        )

        report["methods"][name] = {

            "hits": hits,

            "misses": len(QUESTIONS) - hits,

            "hit_at_5": hits / len(QUESTIONS),

            "mrr_at_5": mean(

                record["reciprocal_rank"]

                for record in records

            ),

            "average_latency_seconds": mean(

                record["latency_seconds"]

                for record in records

            ),

            "questions": records

        }

    baseline = report["methods"][
        "Vector only"
    ]["hit_at_5"]

    improved = report["methods"][
        "Hybrid + Reranker"
    ]["hit_at_5"]

    report["improvement_percentage_points"] = (

        100 * (improved - baseline)

    )

    return report


# ==========================================
# CALCULATOR TESTS
# ==========================================

def evaluate_calculator():

    from calculator import run_tests

    print("\n" + "=" * 70)

    print("CALCULATOR EVALUATION")

    print("=" * 70)

    try:

        run_tests()

        return True

    except SystemExit:

        return False

    except Exception as error:

        print("Calculator error:", error)

        return False


# ==========================================
# QUESTION ANALYZER TESTS
# ==========================================

def evaluate_analyzer():

    from question_analyzer import run_tests

    print("\n" + "=" * 70)

    print("QUESTION ANALYZER EVALUATION")

    print("=" * 70)

    try:

        run_tests()

        return True

    except SystemExit:

        return False

    except Exception as error:

        print("Analyzer error:", error)

        return False


# ==========================================
# OPTIONAL END-TO-END RAG TESTS
# ==========================================

def evaluate_rag():

    from rag import generate_answer

    tests = [

        {
            "question": "Explain Kirchhoff's Current Law.",
            "type": "theory",
            "expected_result": None
        },

        {
            "question": "How does a Zener diode regulate voltage?",
            "type": "theory",
            "expected_result": None
        },

        {
            "question": "Calculate the current through a 2 kΩ resistor connected to 12 V.",
            "type": "numerical",
            "expected_result": 0.006,
            "expected_formula": "ohms_law",
            "expected_unknown": "I"
        },

        {
            "question": "Calculate the RC time constant for 10 kΩ and 100 µF.",
            "type": "numerical",
            "expected_result": 1.0,
            "expected_formula": "rc_time_constant",
            "expected_unknown": "tau"
        },

        {
            "question": "A BJT operating in its active region has beta = 100 and base current of 20 µA. Calculate collector current.",
            "type": "numerical",
            "expected_result": 0.002,
            "expected_formula": "bjt_collector_current",
            "expected_unknown": "IC"
        },

        {
            "question": "Who won the FIFA World Cup in 2022?",
            "type": "out_of_domain",
            "expected_result": None
        }

    ]

    records = []

    print("\n" + "=" * 70)

    print("END-TO-END RAG EVALUATION")

    print("=" * 70)

    for test in tests:

        question = test["question"]

        print("\nQuestion:", question)

        try:

            result = generate_answer(question)

            citation_valid = (

                bool(result.get("cited_sources"))

                and not result.get(
                    "invalid_citations"
                )

                and not result.get(
                    "missing_citations"
                )

            )

            numerical_correct = None

            if test["type"] == "numerical":

                numerical_correct = False

                for calculation in result.get(
                    "calculations", []
                ):

                    if not calculation.get(
                        "success"
                    ):

                        continue

                    if calculation.get(
                        "formula_name"
                    ) != test["expected_formula"]:

                        continue

                    if calculation.get(
                        "unknown"
                    ) != test["expected_unknown"]:

                        continue

                    actual = calculation.get(
                        "result", {}
                    ).get("result")

                    if actual is not None:

                        if math.isclose(

                            actual,

                            test["expected_result"],

                            rel_tol=1e-6,

                            abs_tol=1e-9

                        ):

                            numerical_correct = True

                            break

            if test["type"] == "out_of_domain":

                passed = (

                    result["status"] == "not_found"

                )

            elif test["type"] == "numerical":

                passed = (

                    citation_valid

                    and numerical_correct

                    and result.get(
                        "sympy_verified", False
                    )

                )

            else:

                passed = (

                    citation_valid

                    and result["status"] == "answered"

                )

            record = {

                "question": question,

                "type": test["type"],

                "passed": bool(passed),

                "status": result["status"],

                "answer": result["answer"],

                "citation_valid": citation_valid,

                "numerical_correct": numerical_correct,

                "sympy_verified": result.get(
                    "sympy_verified", False
                ),

                "retrieval_time": result.get(
                    "retrieval_time"
                ),

                "generation_time": result.get(
                    "generation_time"
                ),

                "total_time": result.get(
                    "total_time"
                ),

                "total_tokens": result.get(
                    "total_tokens"
                ),

                "calculations": result.get(
                    "calculations", []
                )

            }

            records.append(record)

            print(result["answer"])

            print(
                "PASS" if passed else "FAIL"
            )

        except Exception as error:

            records.append({

                "question": question,

                "type": test["type"],

                "passed": False,

                "error": str(error)

            })

            print("ERROR:", error)

    passed = sum(
        record["passed"]
        for record in records
    )

    print(
        f"\nRAG checks passed: "
        f"{passed}/{len(records)}"
    )

    return {

        "total_tests": len(records),

        "passed": passed,

        "tests": records

    }


# ==========================================
# GENERATE RESULTS TABLE
# ==========================================

def create_markdown(report):

    lines = [

        "## Retrieval Evaluation",

        "",

        f"Dataset: {report['dataset']}",

        "",

        f"Benchmark questions: "
        f"{report['total_questions']}",

        "",

        "| Method | Hits | Hit@5 | MRR@5 | Average latency |",

        "|---|---:|---:|---:|---:|"

    ]

    for name, result in report["methods"].items():

        lines.append(

            f"| {name} "

            f"| {result['hits']}/{report['total_questions']} "

            f"| {result['hit_at_5']:.2%} "

            f"| {result['mrr_at_5']:.4f} "

            f"| {result['average_latency_seconds']:.3f}s |"

        )

    improvement = report[
        "improvement_percentage_points"
    ]

    lines.extend([

        "",

        f"Hit@5 change: "
        f"{improvement:+.2f} percentage points.",

        "",

        "Both baseline and improved retrieval use "
        "the same dataset and benchmark questions.",

        "",

        "Hit@5 counts a question as successful when "
        "an annotated supporting textbook page "
        "appears among the first five retrieved chunks.",

        "",

        "## Per-question Results",

        "",

        "| Question | Vector | BM25 | Hybrid | Reranked |",

        "|---|---|---|---|---|"

    ])

    methods = report["methods"]

    for index in range(
        report["total_questions"]
    ):

        statuses = []

        for result in methods.values():

            record = result["questions"][index]

            statuses.append(

                "HIT" if record["hit"] else "MISS"

            )

        lines.append(

            f"| Q{index + 1:02d} | "

            + " | ".join(statuses)

            + " |"

        )

    lines.extend([

        "",

        "## Component Tests",

        "",

        f"- Calculator: "
        f"{'PASS' if report['calculator_passed'] else 'FAIL'}",

        f"- Question analyzer: "
        f"{'PASS' if report['analyzer_passed'] else 'FAIL'}"

    ])

    if "rag_evaluation" in report:

        rag = report["rag_evaluation"]

        lines.append(

            f"- End-to-end RAG checks: "

            f"{rag['passed']}/{rag['total_tests']}"

        )

    return "\n".join(lines)


# ==========================================
# MAIN
# ==========================================

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(

        "--rag",

        action="store_true",

        help="Include Gemini end-to-end evaluation"

    )

    args = parser.parse_args()

    REPORT_DIR.mkdir(

        parents=True,

        exist_ok=True

    )

    start = time.perf_counter()

    print("\nELECTRONICS BOOK ASSISTANT")

    print("COMPLETE SYSTEM EVALUATION")

    calculator_passed = evaluate_calculator()

    analyzer_passed = evaluate_analyzer()

    report = evaluate_retrieval()

    report["calculator_passed"] = calculator_passed

    report["analyzer_passed"] = analyzer_passed

    if args.rag:

        report["rag_evaluation"] = evaluate_rag()

    report["execution_time_seconds"] = (

        time.perf_counter() - start

    )

    version = report["dataset"]

    json_path = REPORT_DIR / (

        f"evaluation_{version}.json"

    )

    markdown_path = REPORT_DIR / (

        f"evaluation_{version}.md"

    )

    json_path.write_text(

        json.dumps(

            report,

            indent=2,

            ensure_ascii=False

        ),

        encoding="utf-8"

    )

    markdown = create_markdown(report)

    markdown_path.write_text(

        markdown,

        encoding="utf-8"

    )

    print("\n" + "=" * 70)

    print("FINAL EVALUATION RESULTS")

    print("=" * 70)

    print(markdown)

    print(

        "\nTotal execution time:",

        round(
            report["execution_time_seconds"],
            2
        ),

        "seconds"

    )

    print("\nJSON report:", json_path)

    print("Markdown report:", markdown_path)


if __name__ == "__main__":

    main()