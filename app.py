# Zapisujemy plik app.py zawierający interfejs użytkownika Streamlit
app_content = """import streamlit as st
import pandas as pd
import sys
import importlib

# Wymuszenie przeładowania modułu magazyn, aby uniknąć problemów z cache Streamlit
import magazyn as mag
importlib.reload(mag)

# Konfiguracja strony głównej
st.set_page_config(
    page_title="System Zarządzania Magazynem",
    page_icon="📦",
    layout="wide"
)

st.title("📦 System Zarządzania Magazynem - Kawa & Herbata")
st.write("Etap 1: Praca w pamięci RAM (brak zapisu na dysku). Dane trzymane w sesji użytkownika.")

# Inicjalizacja danych w st.session_state (tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = mag.generuj_towary(seed=42)

# Tworzenie układu kolumn (lewa: akcje/formularze, prawa: raporty i podgląd tabeli)
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥/📤 Formularz operacji magazynowej")
    
    # Zastosowanie st.form zgodnie z wytycznymi
    with st.form(key="operacja_magazynowa"):
        typ_operacji = st.selectbox(
            "Wybierz rodzaj operacji",
            options=["Przyjęcie zewnętrze (PZ)", "Wydanie zewnętrzne (WZ)"]
        )
        
        # Podpowiedź istniejących towarów lub możliwość wpisania nowego
        lista_towarow = list(st.session_state["towary"]["nazwa"].values)
        nazwa_towaru = st.selectbox(
            "Wybierz istniejący towar (lub wpisz nowy poniżej)",
            options=["--- NOWY TOWAR ---"] + lista_towarow
        )
        
        nowy_towar_nazwa = st.text_input(
            "Nazwa nowego towaru (użyj tylko jeśli wybrano '--- NOWY TOWAR ---')",
            value=""
        )
        
        ilosc = st.number_input(
            "Ilość sztuk",
            min_value=1,
            step=1,
            value=1
        )
        
        submit_button = st.form_submit_button(label="Zatwierdź operację")

    # Obsługa wysłania formularza
    if submit_button:
        # Ustalenie ostatecznej nazwy towaru
        if nazwa_towaru == "--- NOWY TOWAR ---":
            ostateczna_nazwa = nowy_towar_nazwa.strip()
        else:
            ostateczna_nazwa = nazwa_towaru
            
        if not ostateczna_nazwa:
            st.error("Błąd: Nazwa towaru nie może być pusta!")
        else:
            try:
                if typ_operacji == "Przyjęcie zewnętrze (PZ)":
                    st.session_state["towary"] = mag.przyjecie(
                        st.session_state["towary"],
                        ostateczna_nazwa,
                        int(ilosc)
                    )
                    st.success(f"Pomyślnie przyjęto towar: {ostateczna_nazwa} ({ilosc} szt.)")
                else:  # Wydanie zewnętrzne (WZ)
                    st.session_state["towary"] = mag.wydanie(
                        st.session_state["towary"],
                        ostateczna_nazwa,
                        int(ilosc)
                    )
                    st.success(f"Pomyślnie wydano towar: {ostateczna_nazwa} ({ilosc} szt.)")
            except ValueError as e:
                # Pokazanie błędu biznesowego z logiki w st.error
                st.error(f"Błąd operacji: {str(e)}")

with col2:
    st.subheader("📊 Aktualny Stan Magazynowy")
    
    # Wyświetlenie aktualnej tabeli danych
    st.dataframe(st.session_state["towary"], use_container_width=True, hide_index=True)
    
    # Dodatkowa Funkcja Logistyczna: Raport Braków i Ostrzeżeń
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
print("Plik app.py został pomyślnie zresetowany do stabilnej wersji pierwotnej.")
