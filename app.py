import streamlit as st
import requests, heapq
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import time

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

# -------------------------------
# Summarization Function
# -------------------------------
def summarize(text, max_sentences=3):
    if not text or text == "Not available":
        return "Not available"
    stop_words = set(stopwords.words("english"))
    words = word_tokenize(text.lower())
    freq = {}
    for word in words:
        if word.isalnum() and word not in stop_words:
            freq[word] = freq.get(word, 0) + 1
    for w in freq:
        freq[w] /= max(freq.values())
    scores = {}
    for sent in sent_tokenize(text):
        for word in word_tokenize(sent.lower()):
            if word in freq:
                scores[sent] = scores.get(sent, 0) + freq[word]
    best = heapq.nlargest(max_sentences, scores, key=scores.get)
    return " ".join(best)

# -------------------------------
# Extract Info from openFDA
# -------------------------------
def get_drug_info(drug_name, progress_callback=None):
    if progress_callback: progress_callback("Step 1: Fetching data from openFDA...")
    url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{drug_name}&limit=1"
    response = requests.get(url).json()
    
    if "results" not in response:
        if progress_callback: progress_callback("Step 2: Drug not found in openFDA database ❌")
        return None
    if progress_callback: progress_callback("Step 2: Data fetched successfully ✅")
    
    info = response["results"][0]

    def extract_field(field_name, fallback="Not available"):
        return " ".join(info.get(field_name, [])) if field_name in info else fallback

    uses = extract_field("indications_and_usage")
    side_effects = extract_field("adverse_reactions", info.get("warnings", ["Not available"])[0] if "warnings" in info else "Not available")
    dosage = extract_field("dosage_and_administration")
    precautions = " ".join([
        extract_field("warnings"),
        extract_field("do_not_use"),
        extract_field("ask_doctor"),
        extract_field("pregnancy_or_breast_feeding")
    ])

    if progress_callback: progress_callback("Step 3: Performing NLP summarization...")

    result = {
        "drug_name": drug_name.capitalize(),
        "uses": summarize(uses, 3),
        "side_effects": summarize(side_effects, 3),
        "dosage": summarize(dosage, 2),
        "precautions": summarize(precautions, 3)
    }

    if progress_callback: progress_callback("Step 4: NLP completed ✅")
    return result

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Drug Info Summarizer", page_icon="💊", layout="centered")
st.title("Drug Info Summarizer")
st.markdown("An AI-powered tool to extract and summarize essential drug information from trusted sources.")

drug_name = st.text_input("Enter a drug name (e.g., ibuprofen, Azathioprine, acetaminophen):")

if st.button("Summarize Drug Info"):
    if not drug_name:
        st.warning("Please enter a drug name")
    else:
        # Placeholder for progress updates
        progress_text = st.empty()

        def update_progress(msg):
            progress_text.text(msg)
            time.sleep(0.5)  # small delay to simulate step-by-step

        # Fetch data + NLP
        data = get_drug_info(drug_name, progress_callback=update_progress)

        if data:
            progress_text.text("Step 5: Displaying results 📝")
            st.subheader(f"Results for {data['drug_name']}")
            with st.expander("🩺 Uses"):
                st.write(data["uses"])
            with st.expander("⚠️ Side Effects"):
                st.write(data["side_effects"])
            with st.expander("💊 Dosage"):
                st.write(data["dosage"])
            with st.expander("📌 Precautions"):
                st.write(data["precautions"])
