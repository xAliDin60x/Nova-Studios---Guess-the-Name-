import streamlit as st
import random

# Sayfa Ayarları ve Yeni İsim
st.set_page_config(page_title="Nova Studios - Sayı Tahmin", page_icon="🎮", layout="centered")

# Gemini/Nova Teması CSS
st.markdown("""
    <style>
    .stApp { background-color: #000000; color: #ffffff; }
    .stChatMessage { border-radius: 20px; border: 1px solid #333; }
    h1 { color: #4285F4; font-family: 'Open Sans', sans-serif; }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 Nova Studios")
st.subheader("Sayı Tahmin Yarışması")

# Paylaşımlı Hafıza
if "hedef_sayi" not in st.session_state:
    st.session_state.hedef_sayi = random.randint(1, 100)
if "mesajlar" not in st.session_state:
    st.session_state.mesajlar = [{"rol": "assistant", "icerik": "Nova Studios'a hoş geldin! 1-100 arası bir sayı tuttum. İlk bulan kazanır!"}]

# Sohbet Akışı
for mesaj in st.session_state.mesajlar:
    with st.chat_message(mesaj["rol"]):
        st.markdown(mesaj["icerik"])

# Tahmin Girişi
if tahmin := st.chat_input("Tahminini buraya yaz..."):
    st.session_state.mesajlar.append({"rol": "user", "icerik": tahmin})
    
    try:
        sayi = int(tahmin)
        if sayi < st.session_state.hedef_sayi:
            cevap = "Daha YÜKSEK! ⬆️"
        elif sayi > st.session_state.hedef_sayi:
            cevap = "Daha DÜŞÜK! ⬇️"
        else:
            cevap = "🎉 İNANILMAZ! Nova Studios şampiyonu sensin!"
            st.balloons()
        
        st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap})
        st.rerun()
    except ValueError:
        st.error("Lütfen sadece sayı gir.")
