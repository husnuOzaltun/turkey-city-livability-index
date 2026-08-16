# Turkey City Livability Index

Data-driven livability scoring and district recommendation tool for Turkey. Scores 60+ districts across major cities on eight weighted dimensions and produces rankings, comparisons, and personalized district recommendations.

## Scoring dimensions

Each district receives a 0–100 composite livability score built from:

- Safety
- Education
- Healthcare
- Transportation
- Green space
- Cultural facilities
- Infrastructure
- Air quality

Dimension weights are configurable, so the index can be re-ranked around what matters to a given user (e.g., a family prioritizing education and safety vs. a young professional prioritizing transportation and culture).

## Project structure

```
├── scorer.py         # LivabilityScorer: weighted multi-dimension scoring and ranking
├── recommender.py    # District recommendation based on user preference profiles
├── visualize.py      # Charts: rankings, radar breakdowns, heatmaps, rent-vs-score
├── requirements.txt
```

<!-- TODO: dosya adlarını repo'daki gerçek yapıya göre kontrol et (visualize.py adı doğru mu?) -->

## Quick start

```bash
pip install -r requirements.txt
```

```python
import pandas as pd
from scorer import LivabilityScorer

df = pd.read_csv("data/district_livability.csv")
scorer = LivabilityScorer()
ranked = scorer.rank(df)
print(ranked.head(10))
```

<!-- TODO: data/district_livability.csv repoda yoksa ya ekle ya da bu bölüme verinin nereden geldiğini / nasıl üretileceğini yaz. README'nin veri dosyasına atıf yapıp reponun onu içermemesi kötü görünür. -->

## Visualizations

The visualization module produces:

- **Top-N district rankings** — horizontal bar chart with score gradient
- **Radar charts** — per-district breakdown across all eight dimensions
- **City comparison box plots** — score distribution across cities
- **Rent vs. livability scatter** — value-for-money view, color-coded by city
- **District heatmaps** — dimension-level scores for every district in a city (e.g., all İstanbul districts at a glance)

<!-- TODO: results/ klasöründeki bir-iki grafiği README'ye görsel olarak göm - örn: ![Top Districts](results/top_districts.png) - Görsel içeren README'ler çok daha güçlü ilk izlenim bırakır -->

## Example use cases

- Ranking districts for a relocation decision under custom priorities
- Comparing livability score distributions across cities
- Identifying undervalued districts (high livability, below-trend rent)

## Requirements

Python 3.9+, pandas, numpy, matplotlib, seaborn (see `requirements.txt`).
