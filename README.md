# Customer Segmentation

Finds segments from age, income, and spending score and compares cluster counts without labels.

[Run the project](#quick-start) · [Verification](#verification) · [Files](#repository-map)

| | |
| --- | --- |
| Stack | Python · K-means · scikit-learn |
| Entry point | [`baseline.py`](baseline.py) |
| Focus | clustering · kmeans · customer-segmentation · scikit-learn |

## How it works

`Standardized features → k-means search → silhouette selection → segments and export`

## Quick start

```sh
python -m pip install -r requirements.txt
python baseline.py
```

Run `python baseline.py --export segments.csv` to save the assignments. Silhouette is an internal separation measure on the sample. Cluster IDs are arbitrary labels, and the sample does not establish how the segments generalize to new customers.

The [exploratory notebook](Kmeans%20Clustering%20plus%202D%20and%203D%20visualization.ipynb) shows the elbow method and 2D/3D visualizations. The benchmark excludes customer IDs and gender from clustering.

## Verification

Six clusters produced the highest silhouette score in the explored range on the bundled sample, 0.427.

## Repository map

| Path | Purpose |
| --- | --- |
| [`baseline.py`](baseline.py) | Cluster selection and export |
| [`Kmeans Clustering plus 2D and 3D visualization.ipynb`](Kmeans%20Clustering%20plus%202D%20and%203D%20visualization.ipynb) | Notebook |
| [`Mall_Customers.csv`](Mall_Customers.csv) | Input sample |

## Scope

The internal metric measures separation in the sample. Additional data would be needed to judge stability.
