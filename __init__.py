"""
Turkey District Livability Dataset Generator

Generates a realistic synthetic dataset for Turkish districts
with livability indicators across multiple dimensions.
"""

import pandas as pd
import numpy as np
import json

np.random.seed(42)


# Major cities and their districts with approximate characteristics
# Population tier: 1=metropolitan, 2=large city, 3=medium, 4=small
DISTRICTS = [
    # Istanbul
    ('İstanbul', 'Kadıköy', 1, 'high'),
    ('İstanbul', 'Beşiktaş', 1, 'high'),
    ('İstanbul', 'Sarıyer', 1, 'high'),
    ('İstanbul', 'Üsküdar', 1, 'medium'),
    ('İstanbul', 'Bakırköy', 1, 'high'),
    ('İstanbul', 'Şişli', 1, 'high'),
    ('İstanbul', 'Fatih', 1, 'medium'),
    ('İstanbul', 'Beyoğlu', 1, 'medium'),
    ('İstanbul', 'Maltepe', 1, 'medium'),
    ('İstanbul', 'Ataşehir', 1, 'medium'),
    ('İstanbul', 'Kartal', 1, 'medium'),
    ('İstanbul', 'Pendik', 1, 'low'),
    ('İstanbul', 'Sultangazi', 1, 'low'),
    ('İstanbul', 'Esenyurt', 1, 'low'),
    ('İstanbul', 'Bağcılar', 1, 'low'),
    ('İstanbul', 'Esenler', 1, 'low'),
    ('İstanbul', 'Gaziosmanpaşa', 1, 'low'),
    ('İstanbul', 'Arnavutköy', 1, 'low'),
    # Ankara
    ('Ankara', 'Çankaya', 1, 'high'),
    ('Ankara', 'Keçiören', 1, 'medium'),
    ('Ankara', 'Yenimahalle', 1, 'medium'),
    ('Ankara', 'Etimesgut', 1, 'medium'),
    ('Ankara', 'Mamak', 1, 'low'),
    ('Ankara', 'Altındağ', 1, 'low'),
    ('Ankara', 'Sincan', 1, 'low'),
    ('Ankara', 'Pursaklar', 1, 'low'),
    # Izmir
    ('İzmir', 'Konak', 2, 'high'),
    ('İzmir', 'Karşıyaka', 2, 'high'),
    ('İzmir', 'Bornova', 2, 'medium'),
    ('İzmir', 'Buca', 2, 'medium'),
    ('İzmir', 'Bayraklı', 2, 'medium'),
    ('İzmir', 'Çiğli', 2, 'low'),
    ('İzmir', 'Gaziemir', 2, 'medium'),
    # Antalya
    ('Antalya', 'Muratpaşa', 2, 'high'),
    ('Antalya', 'Konyaaltı', 2, 'high'),
    ('Antalya', 'Kepez', 2, 'low'),
    ('Antalya', 'Aksu', 2, 'low'),
    # Bursa
    ('Bursa', 'Nilüfer', 2, 'high'),
    ('Bursa', 'Osmangazi', 2, 'medium'),
    ('Bursa', 'Yıldırım', 2, 'low'),
    ('Bursa', 'Mudanya', 2, 'medium'),
    # Other cities
    ('Eskişehir', 'Tepebaşı', 3, 'high'),
    ('Eskişehir', 'Odunpazarı', 3, 'high'),
    ('Trabzon', 'Ortahisar', 3, 'medium'),
    ('Kocaeli', 'İzmit', 2, 'medium'),
    ('Kocaeli', 'Gebze', 2, 'medium'),
    ('Gaziantep', 'Şahinbey', 2, 'medium'),
    ('Gaziantep', 'Şehitkamil', 2, 'medium'),
    ('Konya', 'Selçuklu', 2, 'medium'),
    ('Konya', 'Meram', 2, 'medium'),
    ('Mersin', 'Yenişehir', 2, 'medium'),
    ('Mersin', 'Mezitli', 2, 'medium'),
    ('Samsun', 'Atakum', 3, 'medium'),
    ('Samsun', 'İlkadım', 3, 'medium'),
    ('Diyarbakır', 'Kayapınar', 3, 'low'),
    ('Diyarbakır', 'Bağlar', 3, 'low'),
    ('Artvin', 'Arhavi', 4, 'medium'),
    ('Artvin', 'Merkez', 4, 'medium'),
    ('Rize', 'Merkez', 4, 'medium'),
    ('Çanakkale', 'Merkez', 4, 'medium'),
    ('Muğla', 'Bodrum', 3, 'high'),
    ('Muğla', 'Fethiye', 3, 'medium'),
]


def generate_indicator(base: float, std: float, min_val: float = 0, max_val: float = 100) -> float:
    """Generate a single indicator value with noise."""
    value = np.random.normal(base, std)
    return round(np.clip(value, min_val, max_val), 1)


def get_base_scores(income_level: str, city_tier: int) -> dict:
    """Get base scores based on district characteristics."""
    income_map = {
        'high': {'safety': 75, 'education': 80, 'health': 78, 'transport': 75,
                 'green': 65, 'culture': 72, 'infrastructure': 78, 'air': 60},
        'medium': {'safety': 60, 'education': 65, 'health': 62, 'transport': 60,
                   'green': 55, 'culture': 55, 'infrastructure': 62, 'air': 55},
        'low': {'safety': 40, 'education': 45, 'health': 48, 'transport': 50,
                'green': 35, 'culture': 35, 'infrastructure': 45, 'air': 45},
    }

    scores = income_map[income_level].copy()

    # City tier adjustments
    if city_tier == 1:  # Metropolitan
        scores['transport'] += 10
        scores['health'] += 8
        scores['culture'] += 12
        scores['air'] -= 10
    elif city_tier == 3:  # Medium city
        scores['air'] += 10
        scores['green'] += 8
        scores['transport'] -= 5
    elif city_tier == 4:  # Small city
        scores['air'] += 15
        scores['green'] += 12
        scores['transport'] -= 10
        scores['culture'] -= 10
        scores['safety'] += 10

    return scores


def generate_dataset(output_path: str = 'data/district_livability.csv'):
    """Generate the full district livability dataset."""
    rows = []

    for city, district, tier, income in DISTRICTS:
        base = get_base_scores(income, tier)
        std = 8

        population = int(np.random.lognormal(
            {1: 12.5, 2: 11.5, 3: 11.0, 4: 9.5}[tier],
            0.5
        ))

        row = {
            'city': city,
            'district': district,
            'population': population,
            'safety_score': generate_indicator(base['safety'], std, 10, 95),
            'education_score': generate_indicator(base['education'], std, 15, 95),
            'healthcare_score': generate_indicator(base['health'], std, 15, 95),
            'transportation_score': generate_indicator(base['transport'], std, 10, 95),
            'green_space_score': generate_indicator(base['green'], std, 5, 95),
            'cultural_facilities_score': generate_indicator(base['culture'], std, 5, 95),
            'infrastructure_score': generate_indicator(base['infrastructure'], std, 10, 95),
            'air_quality_score': generate_indicator(base['air'], std, 10, 95),
            'avg_rent_tl': int(np.random.normal(
                {'high': 25000, 'medium': 15000, 'low': 9000}[income] * (1.3 if tier == 1 else 1.0),
                3000
            )),
            'crime_rate_per_1000': round(np.random.normal(
                {'high': 8, 'medium': 15, 'low': 25}[income], 4
            ), 1),
            'hospital_count': max(1, int(np.random.normal(
                {1: 8, 2: 5, 3: 3, 4: 1}[tier], 2
            ))),
            'school_count': max(1, int(np.random.normal(
                {1: 45, 2: 25, 3: 15, 4: 5}[tier], 8
            ))),
            'park_area_m2_per_capita': round(np.random.normal(
                {'high': 12, 'medium': 7, 'low': 3}[income], 3
            ), 1),
        }

        # Ensure non-negative values
        row['crime_rate_per_1000'] = max(1.0, row['crime_rate_per_1000'])
        row['avg_rent_tl'] = max(5000, row['avg_rent_tl'])
        row['park_area_m2_per_capita'] = max(0.5, row['park_area_m2_per_capita'])

        rows.append(row)

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False, encoding='utf-8')

    print(f'Dataset saved: {len(df)} districts across {df["city"].nunique()} cities')
    print(f'\nCities: {sorted(df["city"].unique())}')
    print(f'\nSample rows:')
    print(df[['city', 'district', 'safety_score', 'education_score', 'avg_rent_tl']].head(10))

    return df


if __name__ == '__main__':
    generate_dataset()
