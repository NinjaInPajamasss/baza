# Zapisujemy plik magazyn.py zawierający czystą logikę biznesową w pandas
magazyn_content = """import pandas as pd
import random

def generuj_towary(seed=42):
    """
    Generuje początkowy stan magazynowy wraz z cenami w sposób powtarzalny.
    Zwraca DataFrame z kolumnami 'nazwa', 'liczba' oraz 'cena' (cena jedn. w PLN).
    """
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
    
    rng = random.Random(seed)
    
    dane = []
    for nazwa in przykladowe_nazwy:
        liczba = rng.randint(3, 25)
        # Losowa cena jednostkowa od 15.00 do 120.00 PLN
        cena = round(rng.uniform(15.0, 120.0), 2)
        dane.append({"nazwa": nazwa, "liczba": liczba, "cena": cena})
        
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int, cena: float = None) -> pd.DataFrame:
    """
    Zwiększa stan magazynowy towaru. Dla nowego towaru dodaje również cenę.
    """
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera!")
        
    nowy_df = df.copy()
    nazwa_strip = nazwa.strip()
    maska = nowy_df['nazwa'].str.lower() == nazwa_strip.lower()
    
    if maska.any():
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, 'liczba'] += n
        # Jeśli podano nową cenę przy przyjęciu, opcjonalnie aktualizujemy
        if cena is not null and cena > 0:
            nowy_df.loc[indeks, 'cena'] = round(cena, 2)
    else:
        # Dla nowego towaru wymagana jest cena
        ostateczna_cena = round(cena, 2) if (cena is not None and cena > 0) else 20.0
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_strip, "liczba": n, "cena": ostateczna_cena}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Zmniejsza stan magazynowy towaru.
    """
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
        
    nowy_df.loc[indeks, 'liczba'] -= n
    return nowy_df

def sprawdz_braki_i_ostrzezenia(df: pd.DataFrame, prog: int = 5):
    braki = df[df['liczba'] == 0]
    ostrzezenia = df[(df['liczba'] > 0) & (df['liczba'] < prog)]
    return braki, ostrzezenia
"""
with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_content)
print("Plik magazyn.py został zaktualizowany o wartości towarów.")
