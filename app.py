import streamlit as st

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="PBIE Prompt Generator",
    page_icon="📚",
    layout="wide"
)

# -------------------------------------------------------
# Session State
# -------------------------------------------------------

if "generated_prompt" not in st.session_state:
    st.session_state.generated_prompt = ""

# -------------------------------------------------------
# Header
# -------------------------------------------------------

st.title("📚 PBIE Prompt Generator")

st.caption(
    "Prototype created by Anish during the Packt interview process. "
    "This proof of concept demonstrates how AI can standardize and accelerate publishing intelligence workflows."
)

st.write(
    "Complete a research request and instantly generate a standardized PBIE prompt."
)

# -------------------------------------------------------
# Tabs
# -------------------------------------------------------

tab1, tab2, tab3 = st.tabs(
    [
        "📝 New Request",
        "📄 Generated Prompt",
        "💡 About"
    ]
)

# =======================================================
# TAB 1
# =======================================================

with tab1:

    st.subheader("Research Request")

    col1, col2 = st.columns(2)

    with col1:

        book_url = st.text_input(
            "Book URL",
            placeholder="https://www.packtpub.com/..."
        )

        analysis_purpose = st.selectbox(
            "Analysis Purpose",
            [
                "Competitor Benchmarking",
                "Acquisition Evaluation",
                "Market Validation",
                "Portfolio Review",
                "New Edition Evaluation",
                "Marketing Research",
                "Other"
            ]
        )

        report_audience = st.selectbox(
            "Report Audience",
            [
                "Portfolio Director",
                "Content Engineer",
                "Marketing Team",
                "Editorial Team",
                "Author",
                "Other"
            ]
        )

        analysis_depth = st.selectbox(
            "Analysis Depth",
            [
                "Light",
                "Standard",
                "Comprehensive"
            ]
        )

    with col2:

        business_objective = st.multiselect(
            "Business Objectives",
            [
                "Increase Sales",
                "Improve Discoverability",
                "Identify Content Gaps",
                "Improve Reader Satisfaction",
                "Create Marketing Assets",
                "Evaluate for New Edition"
            ]
        )

        priority_areas = st.multiselect(
            "Priority Areas",
            [
                "Competitor Analysis",
                "Reader Feedback",
                "Marketing Opportunities",
                "Commercial Potential",
                "Author Background",
                "SEO & Discoverability",
                "Pricing Strategy"
            ]
        )

    internal_insights = st.text_area(
        "Internal Insights",
        placeholder="Example: Sales have declined over the past six months. Readers requested more practical examples..."
    )

    additional_notes = st.text_area(
        "Additional Notes",
        placeholder="Any additional context or instructions..."
    )

    st.divider()

    if st.button("🚀 Generate PBIE Prompt", use_container_width=True):

        with open("pbie_template.md", "r", encoding="utf-8") as file:
            template = file.read()

        replacements = {

            "{{BOOK_URL}}": book_url,

            "{{ANALYSIS_PURPOSE}}": analysis_purpose,

            "{{BUSINESS_OBJECTIVE}}": ", ".join(business_objective),

            "{{REPORT_AUDIENCE}}": report_audience,

            "{{INTERNAL_INSIGHTS}}": internal_insights,

            "{{PRIORITY_AREAS}}": ", ".join(priority_areas),

            "{{ANALYSIS_DEPTH}}": analysis_depth,

            "{{ADDITIONAL_NOTES}}": additional_notes

        }

        for placeholder, value in replacements.items():

            if value == "":
                value = "NO USER INPUT PROVIDED"

            template = template.replace(
                placeholder,
                str(value)
            )

        st.session_state.generated_prompt = template

        st.success("✅ Prompt generated successfully!")

        st.info("Open the 'Generated Prompt' tab to copy or download it.")

# =======================================================
# TAB 2
# =======================================================

with tab2:

    st.subheader("Generated PBIE Prompt")

    if st.session_state.generated_prompt == "":

        st.info(
            "No prompt has been generated yet.\n\n"
            "Complete the form in **New Request** and click **Generate PBIE Prompt**."
        )

    else:

        st.text_area(
            "Prompt",
            st.session_state.generated_prompt,
            height=650
        )

        st.download_button(
            "⬇️ Download Prompt",
            data=st.session_state.generated_prompt,
            file_name="PBIE_Prompt.md",
            mime="text/markdown",
            use_container_width=True
        )

# =======================================================
# TAB 3
# =======================================================

with tab3:

    st.subheader("About this Prototype")

    st.markdown("""
### Why was this built?

Publishing teams often perform market research before acquiring, updating, or marketing a book. Creating detailed prompts manually is repetitive and can lead to inconsistent research quality.

This prototype standardizes the intake process by converting a few business requirements into a reusable PBIE prompt.

---

### Benefits

- ⏱️ Reduces manual prompt writing
- 📚 Standardizes research requests
- 🤖 Makes AI-assisted research easier to scale
- 📈 Produces more consistent outputs
- 👥 Enables non-prompt-engineers to use PBIE effectively

---

### Future Roadmap

With access to an LLM API (e.g. OpenAI), this workflow could automatically generate the complete market research report instead of only producing the prompt.

Potential future capabilities include:

- Automated competitor benchmarking
- Reader sentiment analysis
- SEO opportunity detection
- Commercial opportunity scoring
- PDF/Markdown report export
- Research history and collaboration
""")