magazyn_content = """import pandas as pd
import random

def generuj_towary(seed=42):
    \"\"\"
    Generuje początkowy stan magazynowy w sposób powtarzalny przy użyciu ziarna (seed).
    Zwraca DataFrame z kolumnami 'nazwa' oraz 'liczba'.
    \"\"\"
    # Przykładowe towary dla magazynu kawy i herbaty
    przykladowe_nazwy = [
        "Matcha Latte Grade A",
        "Matcha Cherry Blossom",
        "Hojicha Roasted Tea",
        "Czarna Herbata Yunnan",
        "Matcha Podlaska Premium",
        "Kawa Arabica Kolumbia",
        "Zielona Sencha z Jaśminem",
        "Herbata Earl Grey Classic"
    ]
    
    # Inicjalizacja generatora losowego ze stałym seedem
    rng = random.Random(seed)
    
    dane = []
    for nazwa in przykladowe_nazwy:
        # Losowa liczba sztuk od 3 do 25, aby zasymulować stany niskie i normalne
        liczba = rng.randint(3, 25)
        dane.append({"nazwa": nazwa, "liczba": liczba})
        
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    \"\"\"
    Zwiększa stan magazynowy wybranego towaru lub dodaje nowy towar, jeśli go nie ma.
    Zwraca nowy DataFrame (kopia).
    \"\"\"
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera!")
        
    # Pracujemy na kopii zgodnie z wymaganiami
    nowy_df = df.copy()
    nazwa_strip = nazwa.strip()
    
    # Sprawdzenie czy towar już istnieje w magazynie (ignorujemy wielkość liter przy porównaniu)
    maska = nowy_df['nazwa'].str.lower() == nazwa_strip.lower()
    
    if maska.any():
        # Aktualizujemy ilość dla istniejącego towaru
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, 'liczba'] += n
    else:
        # Dodajemy nowy wiersz za pomocą pd.concat (nie loc[len])
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_strip, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    \"\"\"
    Zmniejsza stan magazynowy towaru. Zgłasza ValueError, jeśli brak towaru lub stan stałby się ujemny.
    Zwraca nowy DataFrame (kopia).
    \"\"\"
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera!")
        
    nowy_df = df.copy()
    nazwa_strip = nazwa.strip()
    
    maska = nowy_df['nazwa'].str.lower() == nazwa_strip.lower()
    
    if not maska.any():
        raise ValueError(f"Towar '{nazwa_strip}' nie istnieje w magazynie!")
        
    indeks = nowy_df[maska].index[0]
    obecna_ilosc = nowy_df.loc[indeks, 'liczba']
    
    if obecna_ilosc < n:
        raise ValueError(f"Niewystarczająca ilość towaru! Dostępne: {obecna_ilosc}, żądano: {n}.")
        
    # Zmniejszenie stanu (przy wartości 0 towar zostaje w tabeli ze stanem 0)
    nowy_df.loc[indeks, 'liczba'] -= n
    return nowy_df

def sprawdz_braki_i_ostrzezenia(df: pd.DataFrame, prog: int = 5):
    \"\"\"
    Dodatkowa funkcja logistyczna:
    Zwraca podzbiory towarów, które wymagają zamówienia (stan poniżej progu) lub mają stan równy 0.
    \"\"\"
    braki = df[df['liczba'] == 0]
    ostrzezenia = df[(df['liczba'] > 0) & (df['liczba'] < prog)]
    return braki, ostrzezenia
"""
with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_content)
print("Plik magazyn.py został zapisany.")
