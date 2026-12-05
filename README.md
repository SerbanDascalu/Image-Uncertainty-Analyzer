# Image-Uncertainty-Analyzer

## Fazele proiectului

### Faza 1: Încărcare imagine și mască clasică
Încarcă imagini (PNG/JPG), validează dimensiunile și fișierul, tratează erorile și generează o mască 2D de clase printr-o metodă clasică (ex. K-Means sau praguri pe intensitate/culoare).  
**Rezultat funcțional:** Imagine validată și mască 2D de segmentare generată fără model AI.

### Faza 2: Probabilități și entropie pe pixel
Simulează distribuții de probabilitate pe clase pentru fiecare pixel (normalizate la suma 1), calculează entropia, normalizează pe `[0, 1]` și previne cazurile limită numerice.  
**Rezultat funcțional:** Matrice 2D de incertitudine validă, mai ridicată pe zonele ambigue.

### Faza 3: Heatmap și prag de incertitudine
Randează harta de incertitudine ca heatmap colorat și permite ajustarea unui prag (valoare) pentru a evidenția prin overlay zonele incerte (candidat pentru verificare umană).  
**Rezultat funcțional:** Heatmap și overlay actualizate dinamic la schimbarea pragului.

### Faza 4: Statistici rezumative
Calculează entropia medie, deviația standard, minimul/maximul, procentul de pixeli peste prag și statistici per clasă (pondere și entropie medie).  
**Rezultat funcțional:** Metrici globale și per clasă calculate corect pentru imaginea și pragul curent.

### Faza 5: Interfață grafică (Tkinter)
Integrează încărcarea imaginii, controalele de segmentare/prag, vizualizările (imagine, mască, heatmap/overlay) și panoul de statistici într-o interfață responsivă cu mesaje de eroare/status.  
**Rezultat funcțional:** GUI funcțional și neblocant pentru explorarea interactivă a rezultatelor.

### Faza 6: Export, modularitate
Exportă imaginile și statisticile (PNG/CSV/JSON), separă logica de calcul de GUI cu interfețe clare pentru predicțiile viitoare ale modelului de licență și adaugă logging și teste de bază.  
**Rezultat funcțional:** Export fiabil și cod modular/testabil.