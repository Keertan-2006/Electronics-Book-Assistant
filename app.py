
import time
import streamlit as st


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Electronics Book Assistant",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM STYLING
# ==========================================

st.markdown("""
<style>

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.stChatMessage {
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stMetricValue"] {
    font-size: 24px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD RAG PIPELINE ONCE
# ==========================================

@st.cache_resource(show_spinner=False)
def load_pipeline():

    from rag import generate_answer

    return generate_answer


# ==========================================
# 4. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ==========================================
# 5. EXAMPLE QUESTIONS
# ==========================================

EXAMPLE_QUESTIONS = [
    "Explain Thévenin's theorem.",
    "What is Kirchhoff's Current Law?",
    "How does a Zener diode regulate voltage?",
    "Calculate the current through a 2 kΩ resistor connected to a 12 V supply.",
    "Calculate the RC time constant for a 10 kΩ resistor and a 100 µF capacitor.",
    "What is the difference between a BJT and a MOSFET?"
]


def select_question(question):

    st.session_state.pending_question = question


# ==========================================
# 6. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("⚡ EBA")

    st.caption(
        "Electronics Book Assistant"
    )

    st.divider()

    st.subheader("Knowledge Base")

    st.markdown("""
    **DC Electrical Circuit Analysis**

    James M. Fiore — 374 pages

    **Semiconductor Devices**

    James M. Fiore — 485 pages
    """)

    st.metric(
        "Total textbook pages",
        859
    )

    st.divider()

    st.subheader("Retrieval Architecture")

    st.markdown("""
    - BGE semantic embeddings
    - FAISS vector search
    - BM25 keyword search
    - Reciprocal Rank Fusion
    - Cross-Encoder reranking
    - Gemini generation
    - SymPy calculations
    """)

    st.divider()

    show_sources = st.checkbox(
        "Show retrieved sources",
        value=True
    )

    show_metrics = st.checkbox(
        "Show performance metrics",
        value=True
    )

    show_calculations = st.checkbox(
        "Show calculation details",
        value=True
    )

    st.divider()

    if st.button(
        "Clear conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.session_state.pending_question = None

        st.rerun()

    st.caption(
        "Grounded in electronics textbooks."
    )


# ==========================================
# 7. MAIN HEADER
# ==========================================

st.title("⚡ Electronics Book Assistant")

st.markdown(
    "Ask electronics questions, explore textbook "
    "concepts, and solve numerical problems "
    "with source-grounded explanations."
)

st.caption(
    "Hybrid Retrieval • Cross-Encoder Reranking "
    "• Textbook Citations • SymPy Verification"
)

st.divider()


# ==========================================
# 8. DISPLAY SOURCES
# ==========================================

def display_sources(result):

    sources = result.get("sources", [])

    if not sources:
        return

    with st.expander(
        f"📚 Retrieved textbook sources ({len(sources)})"
    ):

        for index, source in enumerate(
            sources, start=1
        ):

            book = source.get(
                "book", "Unknown textbook"
            )

            page = source.get(
                "page", "Unknown"
            )

            source_id = source.get(
                "id", f"S{index}"
            )

            st.markdown(
                f"**{source_id} — {book}**"
            )

            st.caption(
                f"PDF Page: {page}"
            )

            section = source.get("section")

            if section:

                st.caption(
                    f"Section: {section}"
                )

            score = source.get(
                "rerank_score",
                source.get("score")
            )

            if isinstance(score, (int, float)):

                st.caption(
                    f"Retrieval score: {score:.4f}"
                )

            text = source.get("text", "")

            if text:

                st.text(text)

            st.divider()


# ==========================================
# 9. DISPLAY CALCULATIONS
# ==========================================

def display_calculations(result):

    calculations = result.get(
        "calculations", []
    )

    if not calculations:
        return

    if result.get("sympy_verified"):

        st.success(
            "SymPy successfully verified "
            "at least one calculation."
        )

    with st.expander(
        "🧮 Calculation details"
    ):

        for index, calculation in enumerate(
            calculations, start=1
        ):

            st.markdown(
                f"**Calculation {index}**"
            )

            formula = calculation.get(
                "formula",
                calculation.get(
                    "formula_name",
                    "Unknown"
                )
            )

            st.write("Formula:", formula)

            values = calculation.get(
                "values",
                calculation.get("values_json")
            )

            if values is not None:

                st.write("Input values:", values)

            unknown = calculation.get(
                "unknown"
            )

            if unknown:

                st.write(
                    "Unknown variable:",
                    unknown
                )

            result_data = calculation.get(
                "result"
            )

            if isinstance(result_data, dict):

                if result_data.get("formula"):

                    st.code(
                        str(result_data["formula"]),
                        language="text"
                    )

                if result_data.get("substituted"):

                    st.code(
                        str(result_data["substituted"]),
                        language="text"
                    )

                if result_data.get(
                    "exact_result"
                ) is not None:

                    st.write(
                        "Exact result:",
                        result_data["exact_result"]
                    )

                if result_data.get(
                    "result"
                ) is not None:

                    st.write(
                        "Numerical result:",
                        result_data["result"]
                    )

            elif result_data is not None:

                st.write(
                    "Result:",
                    result_data
                )

            if calculation.get("error"):

                st.warning(
                    str(calculation["error"])
                )

            st.divider()


# ==========================================
# 10. DISPLAY PERFORMANCE METRICS
# ==========================================

def display_metrics(result):

    def format_time(value):

        if isinstance(value, (int, float)):
            return f"{value:.2f} s"

        return "N/A"

    with st.expander(
        "📊 Performance metrics"
    ):

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Retrieval",
            format_time(
                result.get("retrieval_time")
            )
        )

        col2.metric(
            "Generation",
            format_time(
                result.get("generation_time")
            )
        )

        col3.metric(
            "Total latency",
            format_time(
                result.get("total_time")
            )
        )

        col4, col5, col6 = st.columns(3)

        col4.metric(
            "Input tokens",
            result.get("prompt_tokens") or 0
        )

        col5.metric(
            "Output tokens",
            result.get("output_tokens") or 0
        )

        col6.metric(
            "Total tokens",
            result.get("total_tokens") or 0
        )

        if result.get("llm_called") is False:

            st.info(
                "The LLM was not called because "
                "retrieval confidence was insufficient."
            )


# ==========================================
# 11. DISPLAY COMPLETE ANSWER
# ==========================================

def display_answer(result):

    answer = result.get(
        "answer",
        "No answer was returned."
    )

    st.markdown(answer)

    if result.get("missing_citations"):

        st.warning(
            "The generated answer may be "
            "missing source citations."
        )

    if result.get("invalid_citations"):

        st.warning(
            "Some generated citations could "
            "not be validated."
        )

    if show_calculations:

        display_calculations(result)

    if show_sources:

        display_sources(result)

    if show_metrics:

        display_metrics(result)


# ==========================================
# 12. EXAMPLE QUESTION BUTTONS
# ==========================================

if not st.session_state.messages:

    st.subheader("Explore electronics")

    columns = st.columns(2)

    for index, question in enumerate(
        EXAMPLE_QUESTIONS
    ):

        with columns[index % 2]:

            st.button(
                question,
                key=f"example_{index}",
                use_container_width=True,
                on_click=select_question,
                args=(question,)
            )


# ==========================================
# 13. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        if message["role"] == "user":

            st.markdown(
                message["content"]
            )

        else:

            display_answer(
                message["result"]
            )


# ==========================================
# 14. ACCEPT USER QUESTION
# ==========================================

question = st.chat_input(
    "Ask an electronics question..."
)

if st.session_state.pending_question:

    question = (
        st.session_state.pending_question
    )

    st.session_state.pending_question = None


# ==========================================
# 15. GENERATE ANSWER
# ==========================================

if question and question.strip():

    question = question.strip()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Loading retrieval models..."
            ):

                generate_answer = load_pipeline()

            start_time = time.perf_counter()

            with st.spinner(
                "Searching textbooks and "
                "generating an answer..."
            ):

                result = generate_answer(
                    question
                )

            elapsed = (
                time.perf_counter()
                - start_time
            )

            # Compatibility with a RAG function
            # returning only an answer string.

            if isinstance(result, str):

                result = {
                    "answer": result
                }

            if not isinstance(result, dict):

                raise TypeError(
                    "Unexpected RAG response format"
                )

            result.setdefault(
                "total_time",
                elapsed
            )

            display_answer(result)

            st.session_state.messages.append({
                "role": "assistant",
                "result": result
            })

        except Exception as error:

            st.error(
                "Unable to generate an answer."
            )

            st.exception(error)
