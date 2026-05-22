"""
Visualization Module

Charts and plots for district livability analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional, List

# Use a clean style
plt.style.use('seaborn-v0_8-whitegrid')


def plot_top_districts(
    df: pd.DataFrame,
    score_col: str = 'livability_score',
    top_n: int = 15,
    title: str = 'Top Districts by Livability Score',
    save_path: Optional[str] = None,
):
    """Horizontal bar chart of top-N districts."""
    top = df.nlargest(top_n, score_col).sort_values(score_col)

    fig, ax = plt.subplots(figsize=(10, 8))
    colors = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top)))

    bars = ax.barh(
        [f'{r["district"]} ({r["city"]})' for _, r in top.iterrows()],
        top[score_col],
        color=colors,
    )

    for bar, score in zip(bars, top[score_col]):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                f'{score:.1f}', va='center', fontsize=9)

    ax.set_xlabel('Livability Score', fontsize=11)
    ax.set_title(title, fontsize=13, fontweight='bold')
    ax.set_xlim(0, 100)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def plot_dimension_radar(
    row: pd.Series,
    dimensions: Optional[List[str]] = None,
    title: Optional[str] = None,
    save_path: Optional[str] = None,
):
    """Radar chart showing dimension breakdown for a single district."""
    if dimensions is None:
        dimensions = [
            'safety_score', 'education_score', 'healthcare_score',
            'transportation_score', 'green_space_score',
            'cultural_facilities_score', 'infrastructure_score',
            'air_quality_score',
        ]

    labels = [d.replace('_score', '').replace('_', ' ').title() for d in dimensions]
    values = [row[d] for d in dimensions]
    values += [values[0]]  # close the polygon

    angles = np.linspace(0, 2 * np.pi, len(dimensions), endpoint=False).tolist()
    angles += [angles[0]]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    ax.plot(angles, values, 'o-', linewidth=2, color='#2196F3')
    ax.fill(angles, values, alpha=0.25, color='#2196F3')

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylim(0, 100)
    ax.set_yticks([20, 40, 60, 80])

    district_name = title or f'{row.get("district", "")} ({row.get("city", "")})'
    ax.set_title(district_name, fontsize=13, fontweight='bold', pad=20)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def plot_city_comparison(
    df: pd.DataFrame,
    score_col: str = 'livability_score',
    save_path: Optional[str] = None,
):
    """Box plot comparing livability score distributions across cities."""
    city_order = (
        df.groupby('city')[score_col]
        .median()
        .sort_values(ascending=False)
        .index
    )

    fig, ax = plt.subplots(figsize=(14, 6))
    sns.boxplot(
        data=df, x='city', y=score_col, order=city_order,
        palette='RdYlGn', ax=ax,
    )
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
    ax.set_ylabel('Livability Score', fontsize=11)
    ax.set_xlabel('')
    ax.set_title('Livability Score Distribution by City', fontsize=13, fontweight='bold')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def plot_scatter_rent_vs_livability(
    df: pd.DataFrame,
    score_col: str = 'livability_score',
    save_path: Optional[str] = None,
):
    """Scatter plot: rent vs livability with city color coding."""
    fig, ax = plt.subplots(figsize=(12, 7))

    cities = df['city'].unique()
    colors = plt.cm.tab20(np.linspace(0, 1, len(cities)))
    city_color = dict(zip(cities, colors))

    for city in cities:
        subset = df[df['city'] == city]
        ax.scatter(
            subset['avg_rent_tl'], subset[score_col],
            c=[city_color[city]], label=city, s=60, alpha=0.7,
        )

    ax.set_xlabel('Average Monthly Rent (TL)', fontsize=11)
    ax.set_ylabel('Livability Score', fontsize=11)
    ax.set_title('Rent vs Livability Score', fontsize=13, fontweight='bold')
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def plot_safety_heatmap(
    df: pd.DataFrame,
    city: str = 'İstanbul',
    save_path: Optional[str] = None,
):
    """Heatmap of dimension scores for districts in a single city."""
    city_df = df[df['city'] == city].copy()
    if city_df.empty:
        print(f'No data for city: {city}')
        return

    dimensions = [
        'safety_score', 'education_score', 'healthcare_score',
        'transportation_score', 'green_space_score',
        'cultural_facilities_score', 'infrastructure_score',
        'air_quality_score',
    ]

    city_df = city_df.set_index('district')[dimensions]
    city_df.columns = [c.replace('_score', '').replace('_', ' ').title() for c in dimensions]

    # Sort by mean score
    city_df['mean'] = city_df.mean(axis=1)
    city_df = city_df.sort_values('mean', ascending=False).drop(columns='mean')

    fig, ax = plt.subplots(figsize=(12, max(6, len(city_df) * 0.5)))
    sns.heatmap(
        city_df, annot=True, fmt='.0f', cmap='RdYlGn',
        vmin=20, vmax=95, ax=ax, linewidths=0.5,
    )
    ax.set_title(f'{city} District Scores by Dimension', fontsize=13, fontweight='bold')
    ax.set_ylabel('')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


if __name__ == '__main__':
    from scorer import LivabilityScorer

    df = pd.read_csv('data/district_livability.csv')
    scorer = LivabilityScorer()
    ranked = scorer.rank(df)

    print('Generating plots...')
    plot_top_districts(ranked, save_path='results/top_districts.png')
    plot_city_comparison(ranked, save_path='results/city_comparison.png')
    plot_scatter_rent_vs_livability(ranked, save_path='results/rent_vs_livability.png')
    plot_safety_heatmap(ranked, city='İstanbul', save_path='results/istanbul_heatmap.png')

    # Radar for top district
    top_row = ranked.iloc[0]
    plot_dimension_radar(top_row, save_path='results/top_district_radar.png')
    print('Done.')
