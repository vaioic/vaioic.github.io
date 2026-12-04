# Discussion

To wrap up, let's look at what this workflow gives you and where automatic cell
detection can trip up.

## Assumptions

The cell detection tool relies on a few assumptions:

1. Every nucleus has a fluorescent stain labeling it.
2. Nuclei are mostly separated rather than heavily overlapping.
3. Cell bodies fill the space around the nuclei.

That third point is especially important here because we do not have a separate stain
for cell membranes or cytoplasm. Assuming cells fill the available space is reasonable
in dense tissue, but it is still an _assumption_ - without a dedicated membrane or cell-body
stain, you cannot be certain of the exact outer edge.

## Accuracy of cell detection

When you zoom in on the detected outlines, you will almost certainly see places where a
cell boundary isn't quite right - meaning your outline would look different if you traced
it by hand.

```{thumbnail} /_images/qupath/example_tissue/detected_cells_zoom.jpg
:alt: Zoomed-in fluorescence microscopy view showing red-outlined cell and nucleus boundaries over blue nuclei
:width: 500px
:title: Results from automatic cell detection. Some of the blue nuclei are not labeled (white circles), while some of the cell bodies "spill over" to adjacent nuclei (white arrow).
:show_caption: True
```

This is a classic trade-off with automated analysis: it runs fast across large images,
but might not be accurate. Tracing every cell by hand can be more accurate, but it is
much slower.

## How to decide if the analysis is "good enough"?

A practical way to decide when automated detection is "good enough" is to spot-check a
small, random sample of cells against your own eye and estimate the error rate. 

In an image with thousands of cells—like this example—you can spot-check 20 to 50
detected cells across different areas of the tissue and count how many have clearly
wrong boundaries, missed nuclei, or false positives. If 18 out of 20 (90%) look right,
you are at roughly a 10% error rate, which is often good enough for broad trends or
screening comparisons. A 30–40% error rate usually means a parameter needs adjusting or
obvious artifacts should be filtered out first.

On the other hand, if your image only has a handful of cells and getting every single
one right matters, you can let automatic detection generate the starting outlines and
then fix them by hand.

## Getting more help

If you get stuck, want a second pair of eyes on your settings, or are scaling this
workflow up to a larger dataset, reach out to the [Optical Imaging Core](/contact-us).
We are happy to help you:

* Test and tune cell detection or pixel classifier settings on your own samples
* Troubleshoot tricky staining, background issues, or crowded tissue regions
* Plan larger batch analyses or custom measurement workflows for a project or grant

When you get in touch, sharing a sample image (or a screenshot of your current settings
and what looks off) is usually the fastest way to get started. You can also check the
[official QuPath documentation](https://qupath.readthedocs.io/en/stable/) if you want to
dig deeper into the specific tools.

