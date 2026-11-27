# Customer Segmentation with K-Means

Explore customer segments using age, income, and spending score. The baseline compares two through eight clusters on standardized features and prints readable segment profiles.

```sh
python -m pip install -r requirements.txt
python baseline.py
```

Run `python baseline.py --export segments.csv` to save the assignments. Silhouette is an internal separation measure on the sample. Cluster IDs are arbitrary labels, and the sample does not establish how the segments generalize to new customers.

The [exploratory notebook](Kmeans%20Clustering%20plus%202D%20and%203D%20visualization.ipynb) shows the elbow method and 2D/3D visualizations. The benchmark excludes customer IDs and gender from clustering.

## Example result

Six clusters had the highest silhouette score in the comparison on the bundled sample (**0.427**).
