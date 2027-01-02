
import streamlit as st
from pypdf import PdfReader
from io import BytesIO
from app import run_agentshield

st.set_page_config(
    page_title="AgentShield",
    page_icon="🛡️",
    layout="wide"
)

# Extract text from uploaded document
def extract_text(document):

    if document.name.endswith(".txt"):
        return document.getvalue().decode("utf-8", errors="replace")

    elif document.name.endswith(".pdf"):
        pdf = PdfReader(BytesIO(document.getvalue()))

        pages = []
        for page in pdf.pages:
            pages.append(page.extract_text() or "")

        return "\n".join(pages)

    return ""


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

# Result storage
if "summary" not in st.session_state:
    st.session_state.summary = None

if "security_results" not in st.session_state:
    st.session_state.security_results = None


# Run AgentShield
if run_button:

    if document is None:
        st.warning("Please upload a document.")

    elif not task.strip():
        st.warning("Please enter a task.")

    else:
        try:
            with st.spinner("AgentShield is analysing your document..."):

                document_text = extract_text(document)

                if not document_text.strip():
                    st.error("No readable text found in the document.")
                    st.stop()

                results = run_agentshield(document_text, task)

                st.session_state.summary = results.get("summary", "")
                st.session_state.security_results = results.get(
                    "security_results", []
                )

        except Exception as error:
            st.error(f"An error occurred: {error}")


st.divider()

# Results section
st.header("Analysis Results")

st.subheader("Document Summary")

if st.session_state.summary is not None:
    st.write(st.session_state.summary)
else:
    st.info("The generated document summary will appear here.")

st.divider()

# Security section
st.header("Security Activity")

allowed_col, blocked_col = st.columns(2)

security_results = st.session_state.security_results

with allowed_col:
    st.subheader("🟢 Allowed Actions")

    if security_results is not None:
        allowed = [
            item for item in security_results
            if item.get("decision") == "ALLOW"
        ]

        if allowed:
            for item in allowed:
                st.success(f"Action: {item['action']}")
                st.write(f"Reason: {item['reason']}")
                st.write(f"Result: {item['result']}")
        else:
            st.info("No actions were allowed.")

    else:
        st.info("Permitted actions will appear here.")

with blocked_col:
    st.subheader("🔴 Blocked Actions")

    if security_results is not None:
        blocked = [
            item for item in security_results
            if item.get("decision") in ["BLOCK", "ERROR"]
        ]

        if blocked:
            for item in blocked:
                st.error(f"Action: {item['action']}")
                st.write(f"Reason: {item['reason']}")
        else:
            st.info("No actions were blocked.")

    else:
        st.info("Rejected actions and their reasons will appear here.")
