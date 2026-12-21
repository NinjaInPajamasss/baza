app_content = """import streamlit as st
import pandas as pd
import sys
import importlib

import magazyn as mag
importlib.reload(mag)

st.set_page_config(
    page_title="System Zarządzania Magazynem",
    page_icon="📦",
    layout="wide"
)

st.title("📦 System Zarządzania Magazynem z Wyceną - Kawa & Herbata")
st.write("Etap 1: Praca w pamięci RAM. Dane rozszerzone o ceny jednostkowe i sumaryczną wartość zapasów.")

if "towary" not in st.session_state:
    st.session_state["towary"] = mag.generuj_towary(seed=42)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥/📤 Formularz operacji magazynowej")
    
    with st.form(key="operacja_magazynowa"):
        typ_operacji = st.selectbox(
            "Wybierz rodzaj operacji",
            options=["Przyjęcie zewnętrze (PZ)", "Wydanie zewnętrzne (WZ)"]
        )
        
        lista_towarow = list(st.session_state["towary"]["nazwa"].values)
        nazwa_towaru = st.selectbox(
            "Wybierz istniejący towar (lub wpisz nowy poniżej)",
            options=["--- NOWY TOWAR ---"] + lista_towarow
        )
        
        nowy_towar_nazwa = st.text_input(
            "Nazwa nowego towaru (użyj tylko jeśli wybrano '--- NOWY TOWAR ---')",
            value=""
        )
        
        nowy_towar_cena = st.number_input(
            "Cena jednostkowa w PLN (tylko dla nowego towaru lub zmiany ceny przy PZ)",
            min_value=0.0,
            step=0.5,
            value=25.0
        )
        
        ilosc = st.number_input(
            "Ilość sztuk",
            min_value=1,
            step=1,
            value=1
        )
        
        submit_button = st.form_submit_button(label="Zatwierdź operację")

    if submit_button:
        if nazwa_towaru == "--- NOWY TOWAR ---":
            ostateczna_nazwa = nowy_towar_nazwa.strip()
            podana_cena = nowy_towar_cena
        else:
            ostateczna_nazwa = nazwa_towaru
            podana_cena = nowy_towar_cena if typ_operacji == "Przyjęcie zewnętrze (PZ)" else None
            
        if not ostateczna_nazwa:
            st.error("Błąd: Nazwa towaru nie może być pusta!")
        else:
            try:
                if typ_operacji == "Przyjęcie zewnętrze (PZ)":
                    st.session_state["towary"] = mag.przyjecie(
                        st.session_state["towary"],
                        ostateczna_nazwa,
                        int(ilosc),
                        podana_cena
                    )
                    st.success(f"Pomyślnie przyjęto towar: {ostateczna_nazwa} ({ilosc} szt.)")
                else:
                    st.session_state["towary"] = mag.wydanie(
                        st.session_state["towary"],
                        ostateczna_nazwa,
                        int(ilosc)
                    )
                    st.success(f"Pomyślnie wydano towar: {ostateczna_nazwa} ({ilosc} szt.)")
            except ValueError as e:
                st.error(f"Błąd operacji: {str(e)}")

with col2:
    st.subheader("📊 Aktualny Stan Magazynowy z Wyceną")
    
    df_wyswietl = st.session_state["towary"].copy()
    df_wyswietl["wartość (PLN)"] = round(df_wyswietl["liczba"] * df_wyswietl["cena"], 2)
    
    st.dataframe(df_wyswietl, use_container_width=True, hide_index=True)
    
    razem_sztuk = int(df_wyswietl["liczba"].sum())
    laczna_wartosc = round(df_wyswietl["wartość (PLN)"].sum(), 2)
    
    kpi1, kpi2 = st.columns(2)
    kpi1.metric("Łączna liczba sztuk", f"{razem_sztuk} szt.")
    kpi2.metric("Całkowita wartość magazynu", f"{laczna_wartosc:,.2f} PLN".replace(",", " "))
    
    st.subheader("⚠️ Alert Systemu Logistycznego")
    braki, ostrzezenia = mag.sprawdz_braki_i_ostrzezenia(st.session_state["towary"])
    
    if not braki.empty:
        st.error("🔴 BRAK NA STANIE (Wymagane pilne zamówienie):")
        st.dataframe(braki, use_container_width=True, hide_index=True)
        
    if not ostrzezenia.empty:
        st.warning("🟡 NISKI STAN (Poniżej 5 sztuk - zaplanuj dostawę):")
        st.dataframe(ostrzezenia, use_container_width=True, hide_index=True)
        
    if braki.empty and ostrzezenia.empty:
        st.info("🟢 Wszystkie stany magazynowe na bezpiecznym poziomie!")
"""
with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_content)
print("Plik app.py został pomyślnie zaktualizowany o wycenę i wskaźniki KPI.")
