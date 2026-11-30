
import streamlit as st
import joblib
import re

# Konfigurasi halaman
st.set_page_config(
    page_title="Deteksi SMS Spam",
    page_icon="📩"
)

# Memuat model
model = joblib.load("spam_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# Fungsi preprocessing
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Tampilan aplikasi
st.title("📩 SMS Spam Detection")
st.subheader("Deteksi Pesan Spam dan Non-Spam")

st.write(
    "Masukkan pesan SMS untuk mengetahui "
    "apakah pesan tersebut termasuk spam atau normal."
)

pesan = st.text_area("Masukkan pesan SMS:")

if st.button("Deteksi Pesan"):

    if pesan.strip() == "":
        st.warning("Silakan masukkan pesan terlebih dahulu.")

    else:
        pesan_bersih = clean_text(pesan)
        pesan_tfidf = tfidf.transform([pesan_bersih])
        hasil = model.predict(pesan_tfidf)[0]

        if hasil == "spam":
            st.error("🚨 PESAN TERDETEKSI SPAM")
        else:
            st.success("✅ PESAN NON-SPAM")

st.divider()
st.caption("Proyek Text Mining | Sistem Informasi")
