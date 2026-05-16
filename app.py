import streamlit as st
import pdfplumber
import yake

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

    st.subheader("Important Keywords")

    for keyword in keywords[:10]:
        st.write(keyword[0])