import streamlit as st
from pypdf import PdfReader

st.title("Traffic Challan Assistant")
st.write("Ask a question about traffic rules.")

pdf = PdfReader("data/motor_vehicle_act.pdf.pdf")

question = st.text_input("Enter your question")

if question:
    words = [
        word.lower()
        for word in question.split()
        if len(word) > 3 and word.lower() not in {"what", "when", "where", "which", "about"}
    ]

    matches = []

    for page_number, page in enumerate(pdf.pages, start=1):
        page_text = page.extract_text() or ""

        matching_lines = [
            line.strip()
            for line in page_text.splitlines()
            if all(word in line.lower() for word in words)
        ]

        if matching_lines:
            matches.append((page_number, matching_lines))

    if matches:
        st.write("Information found in the Motor Vehicles Act PDF:")

        for page_number, lines in matches[:3]:
            st.write(f"**Page {page_number}**")
            st.write(" ".join(lines[:3]))
    else:
        st.info("No matching text found. Try different words.")