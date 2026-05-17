import streamlit as st
import pdfplumber
import yake
from streamlit_mermaid import st_mermaid

st.title("AI Mindmap Generator")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted

    st.subheader("Extracted Text")
    st.write(text[:2000])

    kw_extractor = yake.KeywordExtractor()

    keywords = kw_extractor.extract_keywords(text)

    keyword_list = []

    st.subheader("Important Keywords")

    for keyword in keywords[:10]:
        st.write(keyword[0])
        keyword_list.append(keyword[0])

    mermaid_code = "mindmap\n  root((Main Topic))\n"

    for word in keyword_list:
        mermaid_code += f"    {word}\n"

    st.subheader("Generated Mindmap")

    st_mermaid(mermaid_code)