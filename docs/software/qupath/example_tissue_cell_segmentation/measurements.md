# Measuring cell properties

In this section, we will use QuPath's measurement tools to collect information about
individual cells. ~uPath lets you measure signal and size separately for the nucleus and
the estimated surrounding cell body.

## Goals

* View and export cell measurements across all detected cells or for a single cell
* Explore measurements using QuPath's built-in plots
* Filter and label cells with bright signal spots using a measurement classifier

## Viewing measurements from all cells

To view measurements for all the detected cells:

1. Click **Measure** > **Show detection measurements** in the top menubar.
   
   ![QuPath Measure menu with a yellow arrow pointing to Show detection measurements](/_images/qupath/example_tissue/show_detection_measurements.jpg)

2. A window will open showing a table listing measurements for each cell.
   
   ![QuPath Detections table showing Cell rows under Annotation (Tumor) with centroids and red-outlined cell thumbnails](/_images/qupath/example_tissue/measurement_window.jpg)

3. Click **Save...** in the toolbar (or go to **File** > **Save** in the top menu) to
   export the table.
   
   ![QuPath Detections measurement table with Save button circled and arrowed in yellow](/_images/qupath/example_tissue/measurement_window_save_button.jpg)

4. QuPath saves data as tab-separated text (each column is separated by tab spaces). To
   read or analyze it easily, open the file or copy and paste it into Excel or Google
   Sheets.

   ![Animation of a split-screen view showing a plain-text file (test.txt) containing
   tab-delimited QuPath measurement data on the right alongside a blank Excel worksheet
   (Book2) on the left demonstrating copy and pasting](/_images/qupath/example_tissue/copy_paste_excel.gif)

## For a single cell

1. To inspect just one cell, **double-click** it in the image (QuPath does not list 
   detections like the annotations).

2. The left-hand panel will update with measurements for that cell.

   ![Qupath window showing a selected cell in yellow and the left-hand panel containing
   measurements such as Nucleus: Area, and Nucleus: Perimeter circled in yellow](/_images/qupath/example_tissue/single_cell_measurement.jpg)


## Cell measurements

In QuPath, cell measurements are split into three different regions:

1. **Nucleus**
2. **Cytoplasm** (the estimated cell body outside the nucleus)
3. **Cell** (both the nucleus and cytoplasm combined)

   ![Zoomed-in fluorescence microscopy view of a detected cell with labeled arrows pointing to the blue-shaded Nucleus and orange-shaded Cytoplasm](/_images/qupath/example_tissue/cell_regions.jpg)

The measurement name starts with the region it comes from. For example, ``Cell: Area``
is the combined area of the nucleus and cytoplasm, while ``Cytoplasm: AF555 max`` is the
brightest pixel value in the AF555 (orange) channel inside just the cytoplasm.

![QuPath measurements window showing the columns Nucleus: AF555 min, Nucleus: AF555
range, Cell: Area, Cell: Perimeter, Cell: Circularity, Cell: Max caliper circled in yellow](/_images/qupath/example_tissue/cell_region_measurements.jpg)

## Measurement units

Tables and plots in QuPath use physical units (in microns (&mu;m) for this example).

```{admonition} Image metadata 
:class: Important

QuPath automatically converts from pixels to microns by reading the _metadata_, which
contains embedded acquisition information. This metadata is stored in the ZEISS `.czi` file
used in this example. Exporting the image to another format, such as a TIFF, can strip
the metadata out, so it is usually best
practice to keep images in the original format whenever possible.
```

## Plots

In this walkthrough, we are looking for cells with labeled endoplasmic reticulum (ER),
which shows up as bright spots in the orange (`AF555`) channel.

QuPath includes basic plotting tools to help you explore the data quickly: 

1. Click **Show plots** in the toolbar of the **Measurement** window. The plot panel
   will open on the right side of the window.
   
   ![QuPath Detections window with Show plots circled in yellow and a Nucleus: Area histogram displayed on the right](/_images/qupath/example_tissue/show_plots.jpg)

2. Use the dropdown menu in the plot panel to switch which measurement you are viewing.
   
   ![QuPath histogram dropdown menu with Cell: AF555 max highlighted above a distribution plot](/_images/qupath/example_tissue/change_measurements_histogram.jpg)

You can also open the **Scatter plot** tab if you want to compare two measurements
against each other. It isn't needed for this example, but feel free to play around with
it.

## Filter data using a measurement classifier

To help identify cells that have brightly-labeled ER, we can tag cells as **Positive**
or **Negative** based on their brightest pixel in the AF555 (orange) channel:

1. Go to **Classify** > **Object classification** > **Create single
   measurement classifier...** in the top menubar.
   
   ![](/_images/qupath/example_tissue/single_measurement_classifier.jpg)

2. To identify cells with bright orange spots, we will use ``Cytoplasm: AF555 max``. Set
   the following properties in the **Single measurement classifier**
   window:
      
   - **Object filter:** ``Detections (all)``
   - **Channel filter:** ``AF555``
   - **Measurement:** ``Cytoplasm: AF555 max``
   - **Threshold:** _Skip for now_
   - **Above threshold:** ``Positive``
   - **Below threshold:** ``Negative``
   - **Live preview:** ``Checked``

3. To set the threshold, drag the slider or move the solid line on the
   histogram to test different cutoffs. With **Live preview** on, you will see cells
   change label on the fly.   

   ![QuPath Classify and Object classification menus with a yellow arrow pointing to Create single measurement classifier](/_images/qupath/example_tissue/single_measurement_classifier_threshold.gif)

4. Type ``800`` into the threshold box for this example. This
   catches cells with bright spots, while keeping false positives down.
   
   ![QuPath Single measurement classifier dialog for Cytoplasm: AF555 max with a yellow circle and arrow on Threshold 800](/_images/qupath/example_tissue/set_measurement_classifier_threshold.jpg)

5. Type a name such as ``positive_ER`` and click **Save** to save the classifier.

   ![QuPath Single measurement classifier dialog with positive_ER circled in yellow and an arrow pointing to Save](/_images/qupath/example_tissue/save_measurement_classifier.jpg)

6. Click **Apply** to label the cells.
   
   ![QuPath Single measurement classifier dialog for positive_ER with a yellow circle and arrow pointing to Apply](/_images/qupath/example_tissue/apply_measurement_classifier.jpg)

7. To show only positive cells in your table and plots, select ``Negative`` in the
   **Class list** in the main QuPath window, then click the eye icon to hide it.

   ![QuPath Class list panel with Negative selected and a yellow arrow pointing to its hidden eye icon](/_images/qupath/example_tissue/hide_negative_class.jpg)

8. Open **Measure** > **Show detection measurements** again and check that the
   classification column is filled in.

   ![QuPath Detections table with the Classification column circled in yellow, showing Negative values for detected cells](/_images/qupath/example_tissue/measurement_classification.jpg)
   
9. Click **Apply class visibility** in the **Measurement** window toolbar so hidden
   classes are left out of both the plots and any data you export.
   
   ![QuPath Detections table with Apply class visibility circled and arrowed in yellow, showing 40 Positive cell objects](/_images/qupath/example_tissue/measurement_apply_class_visibility.jpg)



