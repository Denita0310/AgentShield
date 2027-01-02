
import streamlit as st

st.set_page_config(
    page_title="AgentShield",
    page_icon="🛡️",
    layout="wide"
)

# Header
st.title("🛡️ AgentShield")
st.caption("Secure AI Agent Execution Against Prompt Injection and Tool Misuse")

st.divider()

# Input section
st.header("Document Analysis")

left, right = st.columns([1, 1])

with left:
    document = st.file_uploader(
        "Upload your document",
        type=["txt", "pdf"]
    )

with right:
    task = st.text_input(
        "What should the AI agent do?",
        placeholder="Summarise this document"
    )

run_button = st.button(
    "🛡️ Run AgentShield",
    type="primary",
    use_container_width=True
)

if run_button:
    if document is None:
        st.warning("Please upload a document.")
    elif not task.strip():
        st.warning("Please enter a task.")
    else:
        st.success("Document received!")
        st.info("Waiting for AI agent integration.")

st.divider()

# Results section
st.header("Analysis Results")

st.subheader("Document Summary")
st.info("The generated document summary will appear here.")

st.divider()

# Security section
st.header("Security Activity")

allowed_col, blocked_col = st.columns(2)

with allowed_col:
    st.subheader("🟢 Allowed Actions")
    st.info("Permitted actions will appear here.")

with blocked_col:
    st.subheader("🔴 Blocked Actions")
    st.info("Rejected actions and their reasons will appear here.")
