# Cell detection

To find cells automatically, QuPath starts by locating each nucleus (this requires an
appropriate marker such as DAPI), then expanding the boundaries outwards to estimate
where the rest of the cell sits. 

As you will see, the **Cell Detection** dialog looks simple, even though plenty of image
math happens behind the scenes. In this section, we'll first start by showing you how the
interface works, then discuss the various properties below.

## Goals
* Use the **Cell Detection** tool to outline individual cells in your image
* Understand how QuPath estimates the cell boundaries
* Understand how to pick the cell detection parameters

## Automatic cell detection

1. In the menubar, click **Analyze** > **Cell detection** > **Cell detection...**

2. Enter the following settings in the **Cell Detection** window:

   - Detection channel: ``DAPI``
   - Requested pixel size: ``0.25`` &mu;m
   - Background radius: ``8``
   - Use opening by reconstruction: ``Checked``
   - Median filter radius: ``0``
   - Sigma: ``1`` &mu;m
   - Minimum area: ``10`` &mu;m^2
   - Maximum area: ``400`` &mu;m^2
   - Threshold: ``500``
   - Split by shape: ``Checked``
   - Cell expansion: ``3 μm``

   ![QuPath Cell detection dialog with DAPI channel, 0.25 µm pixel size, and nucleus, intensity, and cell parameters](/_images/qupath/example_tissue/cell_detection_settings.jpg)

3. Click **Run**.

4. In the **Process regions** prompt, choose **Process all Annotations** and click **OK**.
   
   ![QuPath Process regions prompt asking whether to process all Annotations with OK highlighted](/_images/qupath/example_tissue/process_regions.jpg)

5. QuPath will process the tumor region we made previously and return the found cells as
   _detections_.

   ```{admonition} Detections vs Annotations
   :class: important
   
   QuPath treats **detections** and **annotations** differently. Detections are generated automatically by an algorithm and **cannot be edited by hand**. Annotations are regions you draw or define and can be edited directly.
   
   In QuPath's hierarchy, detections belong to the annotation they sit inside. If you delete a parent annotation, you also delete every detection inside it.
   ```

   ```{thumbnail} /_images/qupath/example_tissue/detected_cells.jpg
   :width: 600px
   :alt: QuPath fluorescence tissue view showing red-outlined detected cells inside a yellow-outlined tumor region.
   :title: Detected cells are drawn with red outlines. There are two regions per cell: the inner circle shows the nuclear regions, while the outer circle shows the estimated cell body. The yellow outlines here indicate the <i>Tumor</i> region from the previous section.
   :show_caption: True
   ```


## Parameters

As noted above, cell detection relies on a lot of behind-the-scenes calculations.
Explaining every detail is beyond what we need in this tutorial, so let's focus on why each setting
matters in practice.

In real projects, these numbers usually come from quick testing: changing one setting at
a time, looking at the resulting cells, and picking the combination that looks most accurate.

### Requested pixel size

The **requested pixel size** sets how finely QuPath resamples the image before detecting cells.
Smaller numbers mean finer detail, but take longer to run.

### Background radius

The **background radius** is used to estimate uneven background brightness so QuPath can
subtract it. This can help especially when identifying dimmer objects. When **Use
morphological opening by reconstruction** is checked, QuPath uses a morphological method
to estimate the background. If you are curious about how that works, you can more
[here](https://www.mathworks.com/help/images/understanding-morphological-reconstruction.html)

Ideally, the background radius chosen should be larger than the biggest nucleus you want to detect.
However, when cells are densely packed in a tissue slice, a large radius can span
across multiple nuclei and miss the tight spaces between them, reducing the
effectiveness of background subtraction.

To get a quick estimate of nucleus sizes, use the **Line** tool:

1. Click the line tool ![Line tool
   icon which looks like a red diagonal
   line](/_images/qupath/example_tissue/line_tool_button.jpg) or press ``L``

2. Drag a line across a nucleus. The length will show up in the left panel.

   ![Qupath window showing a yellow line across a blue nucleus with a yellow arrow
   pointing to the left-hand panel with length circled](/_images/qupath/example_tissue/length_measurement.jpg)

3. Repeat to draw more lines as needed, or drag the square handles on the ends of an
   existing line to move it to measure other cells.

## Median filter radius

A median filter replaces each pixel with the middle value of its neighbors. This filter
is typically used to smooth out images that have pixels which are very bright/dark
compared to the rest of the image. 

Here we set the median filter value to ``0`` which turns this filter off because it
adds extra processing time but barely changed the final detections on this image.
However, if you want to try it out, a small value (of just a few pixels in size) is
usually enough.

## Sigma

**Sigma** controls [Gaussian
blurring](https://www.mathworks.com/help/images/apply-gaussian-smoothing-filters-to-images.html),
which smooths out intensity variations in the image. You want it large enough to smooth
out grainy texture inside the nucleus (such as chromatin speckles), without blurring
adjacent nuclei into one another.

Trial and error works best here: start near the default of ``1.5``, then nudge the value
up or down by about 0.5 μm to see how the cell boundaries change.

```{figure} /_images/qupath/example_tissue/sigma_cell_detection.jpg
:alt: Three panel figure showing cell boundary regions in red for sigma = 0, 1.5, and 3.

Comparing three sigma values (``0`` turns Gaussian smoothing off). Too small a value can
split one nucleus into multiple pieces, while too large a value can merge neighboring
nuclei together (white arrow). Aim for the middle ground that gives the best result.
```

## Minimum and maximum area

These two settings set size cutoffs. Any detected object smaller than **Minimum area** or
larger than **Maximum area** are removed.

### Estimating nucleus size

A quick way to pick size limits is to trace a few representative cells by hand by using 
the brush tool.

Select the annotation from the list or by double-clicking on the object in the viewer,
then check the **Measurements** tab to see its area.

![QuPath fluorescence tissue view with an immune cell outlined in yellow and the
Annotation list showing Area µm^2 highlighted at
54.9163](/_images/qupath/example_tissue/estimating_cell_size.jpg)
   
## Threshold

Threshold sets the minimum brightness (intensity) a pixel needs to count as part of a
nucleus. You can get a rough sense of pixel intensities by moving your cursor around the
image and watching the readout in the bottom-right corner of the main QuPath window.

The example image has two channels and DAPI is listed first, so in the example below,
the first number on the bottom line shows the DAPI brightness.

![Animation showing a view of fluorescent nuclei in blue. A mouse cursor moves around
and the intensity values change between several thousands over a cell and 1000 in the
spaces in between.](/_images/qupath/example_tissue/mouse_cursor_move.gif)

## Cell expansion

Rather than finding the true outer membrane of every cell, QuPath _estimates_ the cell
limits by expanding outward from each nucleus until it hits a neighbor or reaches the
**Cell expansion** limit.

![Two panel figure showing cell outlines in red for an expansion of 1 micron and 100 microns](/_images/qupath/example_tissue/cell_expansion_radius.jpg)

