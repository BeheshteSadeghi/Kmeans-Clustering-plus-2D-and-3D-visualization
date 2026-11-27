import argparse
from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

parser = argparse.ArgumentParser(description='Compare customer segmentation models on the sample data.')
parser.add_argument('--export', type=Path, help='Save original rows and their assigned segment as a CSV.')
args = parser.parse_args()
frame = pd.read_csv(Path(__file__).with_name('Mall_Customers.csv'))
features = ['Age', 'Annual Income (k$)', 'Spending Score (1-100)']
scaled = StandardScaler().fit_transform(frame[features])
scores = {}
models = {}
for k in range(2, 9):
    model = KMeans(n_clusters=k, n_init=20, random_state=42).fit(scaled)
    scores[k] = silhouette_score(scaled, model.labels_)
    models[k] = model
best = max(scores, key=scores.get)
print(pd.Series(scores, name='silhouette').rename_axis('clusters').round(3).to_string())
segment = frame.assign(segment=models[best].labels_)
print(f'\nSegment profiles for k={best}')
print(segment.groupby('segment')[features].agg(['mean', 'count']).round(1).to_string())
if args.export:
    segment.to_csv(args.export, index=False)
