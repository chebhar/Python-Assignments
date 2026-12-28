
import streamlit as st
import streamlit.components.v1 as components

from retrieval.llm_handler import (
    generate_answer,
    is_scheme_count_question
)

from retrieval.retriever import (
    vector_search_with_scores,
    graph_search_detailed
)

from retrieval.graph_visualizer import create_graph_html


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Paddy Schemes AI Assistant",
    page_icon="🌾",
    layout="wide"
)


# ==========================================================
# 2. CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.stApp {
    background: #F3F6FA;
}

.block-container {
    max-width: 1700px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: #E8EEF5;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #172B46;
}

h2, h3 {
    color: #172B46;
}

div[data-testid="stTextArea"] textarea {
    background: #FFFFFF;
    border: 1px solid #CBD7E4;
    border-radius: 10px;
    color: #172B46;
    font-size: 15px;
}

div.stFormSubmitButton > button {
    background: #D7F36A;
    color: #172B46;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    min-height: 42px;
    padding: 8px 22px;
}

div.stFormSubmitButton > button:hover {
    background: #C5E94F;
    color: #172B46;
    border: none;
}

[data-testid="stExpander"] {
    background: #FFFFFF;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. SIDEBAR CONTROLS
# ==========================================================

with st.sidebar:

    st.markdown("## ⚙️ Retrieval Controls")

    st.caption(
        "Choose how the assistant retrieves information."
    )

    use_vector = st.toggle(
        "Document Search",
        value=True
    )

    use_graph = st.toggle(
        "Knowledge Graph",
        value=True
    )

    show_sources = st.toggle(
        "Show Retrieved Sources",
        value=False
    )

    show_inspector = st.toggle(
        "Show Retrieval Inspector",
        value=True
    )

    st.divider()

    st.markdown("### 🎯 Retrieval Configuration")

    top_k = st.slider(
        "Number of results (Top-K)",
        min_value=1,
        max_value=10,
        value=3,
        step=1,
        help=(
            "Maximum number of document chunks and graph "
            "nodes to retrieve independently."
        )
    )

    st.divider()

    st.markdown("### 🌐 Graph Explorer")

    graph_view = st.radio(
        "Visualization mode",
        [
            "Complete Knowledge Graph",
            "Question-specific Graph"
        ],
        key="graph_view_selection"
    )


# ==========================================================
# 4. QUESTION INPUT
# ==========================================================

st.markdown("## 💬 Ask the Agri AI Assistant")

with st.form(
    key="question_form",
    clear_on_submit=True
):

    question = st.text_area(
        "Your question",
        placeholder="Type your question here...",
        height=100,
        label_visibility="collapsed"
    )

    generate = st.form_submit_button(
        "✨ Generate Answer"
    )


# ==========================================================
# 5. PROCESS THE NEW QUESTION
# ==========================================================

if generate:

    st.session_state["latest_result"] = None

    if not question.strip():

        st.warning("Please enter a question.")

    elif not use_vector and not use_graph:

        st.warning(
            "Please enable at least one retrieval method "
            "from the sidebar."
        )

    else:

        with st.spinner(
            "Searching scheme information..."
        ):

            try:

                count_question = is_scheme_count_question(
                    question
                )

                vector_detailed_results = []
                graph_detailed_results = []

                vector_results = []
                graph_results = []

                # ------------------------------------------
                # COUNT QUESTIONS
                # ------------------------------------------

                if not count_question:

                    # --------------------------------------
                    # VECTOR RETRIEVAL
                    # --------------------------------------

                    if use_vector:

                        vector_detailed_results = (
                            vector_search_with_scores(
                                question,
                                k=top_k
                            )
                        )

                        vector_results = [
                            item["content"]
                            for item in vector_detailed_results
                        ]

                    # --------------------------------------
                    # GRAPH RETRIEVAL
                    # --------------------------------------

                    if use_graph:

                        graph_detailed_results = (
                            graph_search_detailed(
                                question,
                                k=top_k
                            )
                        )

                        graph_results = [
                            item["description"]
                            for item in graph_detailed_results
                        ]

                # ------------------------------------------
                # GENERATE ANSWER
                # ------------------------------------------

                answer = generate_answer(
                    question,
                    use_vector=use_vector,
                    use_graph=use_graph,
                    vector_results=vector_results,
                    graph_results=graph_results
                )

                # ------------------------------------------
                # SAVE RESULTS
                # ------------------------------------------

                st.session_state["latest_result"] = {

                    "question": question,

                    "answer": answer,

                    "vector_results": vector_results,

                    "graph_results": graph_results,

                    "vector_detailed_results":
                        vector_detailed_results,

                    "graph_detailed_results":
                        graph_detailed_results,

                    "use_vector": use_vector,

                    "use_graph": use_graph,

                    "count_question": count_question,

                    "top_k": top_k
                }

            except Exception as error:

                st.error(
                    f"Unable to process your question: {error}"
                )


# ==========================================================
# 6. DISPLAY THE LATEST ANSWER AND GRAPH
# ==========================================================

result = st.session_state.get("latest_result")

if result is not None:

    st.divider()

    # ------------------------------------------------------
    # ANSWER
    # ------------------------------------------------------

    st.markdown("### 💡 Answer")

    with st.container(border=True):

        st.caption("AI ASSISTANT RESPONSE")

        st.markdown(result["answer"])

    # ------------------------------------------------------
    # KNOWLEDGE GRAPH
    # ------------------------------------------------------

    if result["use_graph"] and not result["count_question"]:

        st.divider()

        st.markdown("### 🔗 Knowledge Graph")

        category_filter = st.selectbox(
            "Explore category",
            [
                "All categories",
                "Tamil Nadu State Schemes",
                "Central Schemes"
            ],
            key="graph_category_filter"
        )

        if graph_view == "Complete Knowledge Graph":

            st.caption(
                "Explore all scheme categories and relationships."
            )

            graph_html = create_graph_html(
                category_filter=category_filter
            )

            components.html(
                graph_html,
                height=780,
                scrolling=True
            )

        else:

            if result["graph_results"]:

                st.caption(
                    "Showing graph entries matched by the current question."
                )

                graph_html = create_graph_html(
                    graph_results=result["graph_results"],
                    highlight_relevant=True,
                    category_filter=category_filter
                )

                components.html(
                    graph_html,
                    height=780,
                    scrolling=True
                )

            else:

                st.info(
                    "No matching entities were found in the "
                    "Knowledge Graph for this question. "
                    "You can switch to Complete Knowledge Graph "
                    "to explore all available relationships."
                )

    # ------------------------------------------------------
    # COUNT QUESTION EXPLANATION
    # ------------------------------------------------------

    elif result["count_question"] and result["use_graph"]:

        st.info(
            "This is a catalogue count question. "
            "The answer was calculated directly from the structured "
            "scheme catalogue, so Knowledge Graph retrieval was not needed."
        )

    # ======================================================
    # 7. RETRIEVAL INSPECTOR
    # ======================================================

    if show_inspector:

        st.divider()

        st.markdown("### 🔍 Retrieval Inspector")

        st.caption(
            "Inspect what each retrieval method returned "
            "before the information was passed to the LLM."
        )

        if result["count_question"]:

            st.info(
                "Retrieval was bypassed because this was "
                "a catalogue count question."
            )

        else:

            # ----------------------------------------------
            # RETRIEVAL SUMMARY
            # ----------------------------------------------

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Vector chunks retrieved",
                    len(result["vector_detailed_results"])
                )

            with col2:

                st.metric(
                    "Graph nodes retrieved",
                    len(result["graph_detailed_results"])
                )

            st.caption(
                f"Top-K setting used for this question: "
                f"{result['top_k']}"
            )

            # ----------------------------------------------
            # VECTOR SEARCH INSPECTION
            # ----------------------------------------------

            if result["use_vector"]:

                st.markdown("#### 📄 Vector Search – FAISS")

                st.caption(
                    "Document chunks returned by vector similarity search."
                )

                st.info(
                    "FAISS scores are raw distance values, not "
                    "percentages or confidence scores. Their "
                    "interpretation depends on the index metric."
                )

                if result["vector_detailed_results"]:

                    for item in result["vector_detailed_results"]:

                        with st.expander(
                            f"Rank {item['rank']} | "
                            f"Raw FAISS distance: "
                            f"{item['score']:.6f}"
                        ):

                            st.markdown(
                                "**Retrieved document chunk**"
                            )

                            st.write(item["content"])

                            st.markdown("**Source metadata**")

                            st.json(item["metadata"])

                else:

                    st.warning(
                        "No document chunks were retrieved."
                    )

            # ----------------------------------------------
            # GRAPH SEARCH INSPECTION
            # ----------------------------------------------

            if result["use_graph"]:

                st.markdown(
                    "#### 🔗 Knowledge Graph – NetworkX"
                )

                st.caption(
                    "Matching Scheme and Component nodes "
                    "and the keywords responsible for each match."
                )

                st.info(
                    "Graph scores are lexical keyword-matching "
                    "scores, not semantic similarity percentages."
                )

                if result["graph_detailed_results"]:

                    for item in result["graph_detailed_results"]:

                        with st.expander(
                            f"Rank {item['rank']} | "
                            f"{item['name']} | "
                            f"Score: {item['score']}"
                        ):

                            st.write(
                                "**Node ID:**",
                                item["node_id"]
                            )

                            st.write(
                                "**Node name:**",
                                item["name"]
                            )

                            st.write(
                                "**Node type:**",
                                item["node_type"]
                            )

                            st.write(
                                "**Matched keywords:**",
                                ", ".join(item["matched_keywords"])
                            )

                            st.write(
                                "**Number of matches:**",
                                item["matches"]
                            )

                            st.write(
                                "**Keyword matching score:**",
                                item["score"]
                            )

                            if item["parent_scheme"]:

                                st.write(
                                    "**Parent scheme:**",
                                    item["parent_scheme"]
                                )

                            st.write(
                                "**Retrieved description:**",
                                item["description"]
                            )

                else:

                    st.warning(
                        "No matching Scheme or Component nodes "
                        "were retrieved."
                    )

            # ----------------------------------------------
            # CONTEXT SUPPLIED TO LLM
            # ----------------------------------------------

            st.divider()

            st.markdown(
                "#### 📦 Context supplied to the LLM"
            )

            if result["use_vector"]:

                with st.expander(
                    "Vector retrieval context"
                ):

                    if result["vector_results"]:

                        for index, item in enumerate(
                            result["vector_results"],
                            start=1
                        ):

                            st.markdown(
                                f"**Document {index}**"
                            )

                            st.write(item)

                    else:

                        st.info(
                            "No vector context was supplied."
                        )

            if result["use_graph"]:

                with st.expander(
                    "Knowledge Graph retrieval context"
                ):

                    if result["graph_results"]:

                        for index, item in enumerate(
                            result["graph_results"],
                            start=1
                        ):

                            st.markdown(
                                f"**Graph result {index}**"
                            )

                            st.write(item)

                    else:

                        st.info(
                            "No graph context was supplied."
                        )

    # ======================================================
    # 8. RETRIEVED SOURCES
    # ======================================================

    if show_sources:

        st.divider()

        with st.expander("📚 View Retrieved Sources"):

            if result["count_question"]:

                st.info(
                    "The count was calculated from the structured "
                    "scheme catalogue rather than document or graph retrieval."
                )

            else:

                if result["use_vector"]:

                    st.markdown(
                        "#### 📄 Document Search Results"
                    )

                    if result["vector_results"]:

                        for index, item in enumerate(
                            result["vector_results"],
                            start=1
                        ):

                            st.markdown(
                                f"**Document {index}**"
                            )

                            st.write(item)

                            st.divider()

                    else:

                        st.info(
                            "No relevant document content was retrieved."
                        )

                if result["use_graph"]:

                    st.markdown(
                        "#### 🔗 Knowledge Graph Results"
                    )

                    if result["graph_results"]:

                        for index, item in enumerate(
                            result["graph_results"],
                            start=1
                        ):

                            st.markdown(
                                f"**Graph Result {index}**"
                            )

                            st.write(item)

                            st.divider()

                    else:

                        st.info(
                            "No relevant graph entries were retrieved."
                        )
