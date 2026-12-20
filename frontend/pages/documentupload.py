
import streamlit as st
from pypdf import PdfReader
from common import apply_theme, page_header

st.set_page_config(
    page_title="Document Upload",
    layout="wide"
)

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
    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Validate and Extract Text"):

        try:
            # Read the uploaded PDF
            reader = PdfReader(uploaded_file)

            extracted_text = ""

            # Extract text from every page
            for page in reader.pages:
                extracted_text += page.extract_text() or ""

            if extracted_text.strip():

                st.session_state["project_text"] = extracted_text
                st.session_state["project_filename"] = uploaded_file.name

                st.success("Text extracted successfully!")

                st.write("### Extraction Preview")

                st.text_area(
                    "Extracted Text",
                    extracted_text[:3000],
                    height=250
                )

                st.info(
                    f"Total pages processed: {len(reader.pages)}"
                )

            else:
                st.warning(
                    "No readable text found. "
                    "This PDF may contain scanned pages."
                )

        except Exception as e:
            st.error(f"Unable to process PDF: {e}")

if st.button("Continue to Project Analysis"):
    st.switch_page("pages/projectanalysis.py")