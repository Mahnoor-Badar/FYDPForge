
import streamlit as st
from pypdf import PdfReader
from common import apply_theme, page_header

st.set_page_config(page_title="Document Upload", layout="wide")
apply_theme()

page_header(
    "Document Upload",
    "Upload your final year project documentation."
)

uploaded_file = st.file_uploader(
    "Choose your project PDF",
    type=["pdf"]
)

if uploaded_file:
    st.success(f"Selected: {uploaded_file.name}")

    if st.button("Validate and Extract Text"):
        try:
            pdf_bytes = uploaded_file.getvalue()
            reader = PdfReader(uploaded_file)

            extracted_text = ""

            for page in reader.pages:
                extracted_text += page.extract_text() or ""

            if extracted_text.strip():
                st.session_state["project_text"] = extracted_text
                st.session_state["project_filename"] = uploaded_file.name
                st.session_state["uploaded_pdf_bytes"] = pdf_bytes

                st.success("PDF text extracted successfully!")

                st.text_area(
                    "Extraction Preview",
                    extracted_text[:3000],
                    height=250
                )

                st.info(f"Total pages processed: {len(reader.pages)}")

            else:
                st.warning("No readable text found in this PDF.")

        except Exception as e:
            st.error(f"Unable to process PDF: {e}")

if st.button("Continue to Project Analysis"):
    st.switch_page("pages/projectanalysis.py")
