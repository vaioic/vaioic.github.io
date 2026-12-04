# Example: Whole-Slide Cell Detection

This walkthrough follows a QuPath workflow on a fluorescently labeled tissue slide,
starting with project setup, isolating tumor regions from background, and then detecting
individual cells from their nuclei. From there, you will measure signal across cell
compartments, filter for cells with bright spots, and export your results for further
analysis.

It is designed for biologists who want a practical starting point without getting bogged
down in image-processing theory, along with a realistic look at where automated
detection works well and where manual checks still matter.

## Sections

```{toctree}
:maxdepth: 1

introduction
segmenting_tissue_regions
cell_detection
measurements
discussion
```