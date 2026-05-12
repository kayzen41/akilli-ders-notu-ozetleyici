import os

import streamlit as st
from dotenv import load_dotenv

from services.ai_analyzer import analyze_notes
from services.demo_analyzer import analyze_notes_demo
from services.exporter import result_to_json, result_to_markdown
from services.pdf_reader import extract_text_from_pdf

load_dotenv()

st.set_page_config(
    page_title="Akıllı Ders Notu Özetleyici",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Akıllı Ders Notu Özetleyici")
st.write(
    "PDF ders notunu yükle; sistem kısa özet, ana kavramlar ve çoktan seçmeli quiz soruları oluştursun."
)

with st.sidebar:
    st.header("Ayarlar")
    analysis_mode = st.radio("Çalışma modu", ["Demo (API yok)", "OpenAI API"], index=0)
    model = st.text_input("Model", value=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"), disabled=analysis_mode == "Demo (API yok)")
    language = st.selectbox("Çıktı dili", ["Türkçe", "English"], index=0)
    question_count = st.slider("Quiz soru sayısı", min_value=3, max_value=20, value=5, step=1)
    difficulty = st.selectbox("Quiz zorluğu", ["Kolay", "Orta", "Zor"], index=1)

    st.divider()
    st.caption("Demo modunda API key gerekmez. OpenAI API modunda `.env` dosyasına OPENAI_API_KEY eklenir.")

uploaded_file = st.file_uploader("PDF ders notunu yükle", type=["pdf"])

if uploaded_file:
    try:
        text = extract_text_from_pdf(uploaded_file)
        st.success(f"PDF okundu. Yaklaşık {len(text):,} karakter metin çıkarıldı.".replace(",", "."))

        with st.expander("Çıkarılan metnin önizlemesi"):
            st.text_area("Metin", text[:5000], height=250, disabled=True)

        if st.button("Özet ve quiz üret", type="primary"):
            with st.spinner("PDF analiz ediliyor..."):
                if analysis_mode == "Demo (API yok)":
                    result = analyze_notes_demo(
                        text=text,
                        question_count=question_count,
                        difficulty=difficulty,
                        language=language,
                    )
                    st.session_state["analysis_result"] = result
                    st.info("Demo modu kullanıldı. Sonuçlar basit metin analiziyle üretildi; API maliyeti oluşmaz.")
                else:
                    if not os.getenv("OPENAI_API_KEY"):
                        st.error("OPENAI_API_KEY bulunamadı. `.env` dosyasını oluşturup API anahtarını ekle veya Demo modunu kullan.")
                    else:
                        result = analyze_notes(
                            text=text,
                            question_count=question_count,
                            difficulty=difficulty,
                            language=language,
                            model=model,
                        )
                        st.session_state["analysis_result"] = result

    except Exception as exc:
        st.error(str(exc))

result = st.session_state.get("analysis_result")

if result:
    st.divider()
    st.header(result.get("title", "Ders Notu Analizi"))

    tab_summary, tab_concepts, tab_quiz, tab_export = st.tabs(
        ["Özet", "Ana Kavramlar", "Quiz", "Dışa Aktar"]
    )

    with tab_summary:
        st.subheader("Kısa Özet")
        st.write(result.get("short_summary", ""))

        st.subheader("Detaylı Özet")
        for item in result.get("detailed_summary", []):
            st.markdown(f"- {item}")

    with tab_concepts:
        st.subheader("Ana Kavramlar")
        concepts = result.get("key_concepts", [])
        if not concepts:
            st.info("Ana kavram bulunamadı.")
        for concept in concepts:
            with st.container(border=True):
                st.markdown(f"**{concept.get('term', '')}**")
                st.write(concept.get("explanation", ""))

    with tab_quiz:
        st.subheader("Quiz Soruları")
        quiz = result.get("quiz", [])
        if not quiz:
            st.info("Quiz sorusu üretilemedi.")

        for i, q in enumerate(quiz, start=1):
            with st.container(border=True):
                st.markdown(f"**{i}. {q.get('question', '')}**")
                options = q.get("options", [])
                answer_index = q.get("answer_index", 0)

                for j, option in enumerate(options):
                    letter = chr(65 + j)
                    st.write(f"{letter}) {option}")

                if isinstance(answer_index, int) and 0 <= answer_index < len(options):
                    answer_letter = chr(65 + answer_index)
                else:
                    answer_letter = "?"

                st.success(f"Doğru cevap: {answer_letter}) {q.get('answer', '')}")
                st.caption(f"Açıklama: {q.get('explanation', '')}")
                st.caption(f"Zorluk: {q.get('difficulty', '')}")

    with tab_export:
        markdown_output = result_to_markdown(result)
        json_output = result_to_json(result)

        st.download_button(
            "Markdown olarak indir",
            data=markdown_output,
            file_name="ders_notu_ozeti.md",
            mime="text/markdown",
        )
        st.download_button(
            "JSON olarak indir",
            data=json_output,
            file_name="ders_notu_analizi.json",
            mime="application/json",
        )

        st.subheader("Markdown Önizleme")
        st.code(markdown_output[:6000], language="markdown")
else:
    st.info("Başlamak için bir PDF dosyası yükle.")
