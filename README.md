# The Topology of Ethiopian Jazz

This project explores the structure of Ethiopian Jazz using Topological Data Analysis (TDA). By representing songs as points in a high-dimensional feature space, I analyze both the geometric and topological organization of the genre.

Rather than focusing only on clustering, this project asks:

**What is the shape of Ethiopian Jazz in feature space, and how can that structure be interpreted through individual tracks?**

---

## Objectives

- Represent songs as points in a high-dimensional feature space  
- Apply persistent homology to detect topological structure  
- Identify clusters, continuity, or cycles in the data  
- Map topological features back to specific tracks  
- Interpret results in a musical and cultural context  

---

## Dataset

- Ethiopian Jazz tracks  
- Audio features include:
  - danceability  
  - energy  
  - acousticness  
  - instrumentalness  
  - valence  
  - tempo  
  - loudness  
  - liveness  
  - speechiness  

Each track is represented as a point in $\mathbb{R}^9$.

---

## Methodology

### Feature Space Representation

All features were standardized using z-score normalization. Each song becomes a point in high-dimensional space where distances reflect similarity in sonic characteristics.

### Dimensionality Reduction

Principal Component Analysis (PCA) was used to project the data into two dimensions for visualization. While PCA preserves variance, it does not preserve topology and is used only for geometric intuition.

---

## Results

### Geometry (PCA)

![PCA Cycle Plot](images/pca_cycle.png)

*PCA projection of Ethiopian Jazz tracks. Highlighted points represent tracks participating in a representative topological cycle.*

The PCA projection shows a continuous distribution of points, with no sharply separated regions. This suggests gradual variation rather than discrete categories.

---

### Clustering

![Cluster Plot](images/clusters.png)

*K-means clustering of tracks. Overlapping clusters indicate soft boundaries between sonic styles.*

K-means identifies groupings, but clusters overlap significantly, indicating that the genre does not separate cleanly into distinct categories.

---

## Topological Data Analysis

Persistent homology was computed using the Vietoris–Rips complex.

Conceptually:
- neighborhoods grow around each point  
- connections form as distance thresholds increase  
- topological features appear and disappear across scales  

---

### Persistence Diagram

![Persistence Diagram](images/persistence_diagram.png)

*Persistence diagram showing topological features across scales. H1 features (loops) are short-lived, indicating weak cyclic structure.*

- H0 features indicate connectivity  
- H1 features represent loops  

The diagram shows limited persistence of H1 features, suggesting weak or unstable cyclic structure.

---

### Vietoris–Rips Complex

![Vietoris Rips](images/vietoris_rips.png)

*Vietoris–Rips complex approximation in PCA space. Edges form between nearby points as distance thresholds increase.*

This visualization provides geometric intuition for how topological structure emerges as scale increases.

---

## Mapping Topology to Tracks

To connect abstract topology back to music, I extracted a representative cocycle corresponding to the most persistent H1 feature.

This allowed identification of specific tracks participating in a loop-like structure.

### Observations

- Tracks near the center represent the **core sound** of Ethiopian Jazz  
- Boundary tracks define **extreme sonic variations**  
- Cycle tracks trace a **pathway through feature space**, rather than forming a tightly closed loop  

Because persistent homology does not produce a unique cycle, these tracks represent one meaningful realization of the topological feature rather than a single exact loop.

---

## Key Findings

- The dataset exhibits weak H1 topology, indicating limited cyclic structure  
- Musical characteristics vary smoothly rather than forming discrete clusters  
- The genre occupies a connected region of feature space  
- Topological features highlight transitions between sonic extremes rather than strict categories  

---

## Interpretation

Ethiopian Jazz is best understood as a **continuous musical landscape** rather than a collection of rigid subgenres.

The structure reflects:
- gradual transitions in energy and texture  
- blending of acoustic and instrumental elements  
- fluid movement across sonic characteristics  

---

## Ethio-Jazz: Historical Context

Ethiopian Jazz emerged in the 1960s through the work of Mulatu Astatke, widely regarded as the founder of the genre.

It combines:
- traditional Ethiopian modal systems (qenet)  
- jazz harmony and improvisation  
- Latin and funk influences  

Recordings from this era, later compiled in the Éthiopiques series, helped define the sound.

Unlike many Western genres, Ethiopian Jazz resists rigid classification. This fluidity is reflected in the continuous structure observed in this analysis.

---

## Tools Used

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Ripser  
- Persim  
- Matplotlib  

---

## Summary

This project demonstrates how topological methods can be applied to music data to uncover structure beyond clustering.

The results suggest that Ethiopian Jazz is not organized into discrete modes or strong cycles, but instead forms a continuous space of sonic variation shaped by cultural fusion and improvisation.
