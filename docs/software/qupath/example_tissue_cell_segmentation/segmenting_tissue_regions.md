# Segmenting tissue regions

When working with whole-tissue images, a good first step is to mark the areas you care
about and leave out regions you do not want in your analysis. Here, we want to find
cells inside the **tumor** region while skipping areas like fat, blood vessels, and
immune cells.

To map out these tissue regions, we will use QuPath's built-in pixel classifier. Instead
of forcing you to trace every single pixel by hand, this machine learning tool learns to
recognize and label different tissue types from just a few quick brush strokes.

The tool likely will not be perfect, but it will still a lot faster than labeling
everything by hand.

## Goals

* Use the brush tool to label examples of different tissue regions
* Use the pixel classifier to automatically map tumor regions
* Improve the classifier by adding a few more examples

## Annotating tissue regions

1. In the Class list, you should see a list of default classes, such as **Tumor** and
   **Ignore***. 

   ![QuPath Class list panel showing default classes including Tumor, Stroma, Immune cells, Necrosis, Positive, and Negative](/_images/qupath/example_tissue/default_class_list.jpg)
   
   If those labels are missing, click the small arrow/triangle button and choose **Reset
   to default classes**.
   
   ![QuPath Class list panel with the arrow icon circled and a yellow arrow pointing to Reset to default classes](/_images/qupath/example_tissue/reset_class_list.jpg)

2. Select **Tumor** in the class list, then turn on **Auto set** so new shapes
   automatically get that label.

   ![QuPath Class list panel with yellow arrows pointing to the selected Tumor class and the Auto set button at the bottom](/_images/qupath/example_tissue/select_tumor_class.jpg)

3. Select the **brush** tool by clicking on the ![QuPath brush
   icon](/_images/qupath/example_tissue/brush_icon.jpg) icon in the toolbar or by
   pressing
   ``B``.

4. Paint 2–3 examples of the tumor region, picking areas that are representative of what the
   tumor looks like across the slide (e.g., if you have regions that are brighter or
   darker, make sure to include a sample from each region). Try to stay inside the tumor
   so you do not accidentally include regions you plan to leave out later.   

   ![QuPath fluorescence tissue viewer showing red-outlined Tumor annotations and three Tumor entries in the Annotation list](/_images/qupath/example_tissue/example_tumor_annotations.jpg)

   ```{dropdown} Tip: Changing the brush size
   :color: success
   :icon: light-bulb

   Your brush stroke scales with how zoomed in you are. Zooming in closer makes the brush effectively smaller, which helps when you want finer control.
  
   ![Animation of using the brush tool to create annotations in QuPath showing that the brush stroke becomes smaller when the image is zoomed in](/_images/qupath/example_tissue/tip_brush_size.gif)
   ```

5. Select the **Ignore*** class in the Class List panel, then a few examples of regions
   you want to exclude. In this example, this would be:
   - The black background
   - 1-2 holes or tears in the tissue
   - Bright patches that are likely immune cells
   - The fat area in the upper right of the tissue

   ![QuPath fluorescence tissue viewer showing white-outlined Ignore annotations in empty space and tissue artifacts](/_images/qupath/example_tissue/example_ignored_regions.jpg)

   Here is an example of what a likely immune cell looks like up close:

   ![Zoomed-in fluorescence microscopy view of an orange-stained immune cell outlined in gray among blue nuclei](/_images/qupath/example_tissue/example_immune_cell.jpg)

## Training a pixel classifier

1. In the menubar, go to **Classify** > **Pixel Classification** > **Train pixel classifier...**.
   
   ![QuPath Classify menu with Classify and Pixel classification circled in yellow and an arrow pointing to Train pixel classifier](/_images/qupath/example_tissue/select_pixel_classifier.jpg)

2. In the **Train pixel classifier** dialog box, set
   * **Classifier**: ``Random trees (RTrees)`` - uses a set of decisions-trees to generate
     rules to sort pixels; it is faster and easier to train than an artificial neural network.
   * **Resolution**: ``Full (0.16 &mu;m/px)`` - uses the full resolution; if this slows
     down your computer too much, using High or Very High should speed things up with
     little decrease in accuracy.
   
   ![QuPath Train pixel classifier dialog with Random trees (RTrees) and Full (0.16 µm/px) resolution circled in yellow over a fluorescence cell view](/_images/qupath/example_tissue/train_pixel_classifier_dialog.jpg)

3. Click on **Edit** next to **Features**.

   ![QuPath Train pixel classifier dialog with a yellow circle and arrow pointing to the Edit button next to Default multiscale features 2D](/_images/qupath/example_tissue/train_pixel_classifier_dialog_edit_features.jpg)

4. Open the **Features** dropdown box.
   
   ![QuPath Select features dialog with a yellow arrow pointing to dropdown box next to Features](/_images/qupath/example_tissue/select_features_dialog_box.jpg)
   
5. Check ``Gaussian``, ``Laplacian of Gaussian``, ``Weighted deviation``, and
   ``Gradient magnitude``. 

   ![QuPath Select features dialog showing 2 channels selected, 1.0 scale, and Gaussian, Laplacian of Gaussian, Weighted deviation, and Gradient magnitude checked](/_images/qupath/example_tissue/selected_features.jpg)
   
   ```{dropdown} Tip: Which features to use?
   :color: success
   :icon: light-bulb

   The features here are used to enhance different parts of the image. For this example, we chose the first four features because the regions that we are segmenting are generally loose blobs (as opposed to actin fibers or microtubules, which look like strings).

   The [official QuPath documentation](https://qupath.readthedocs.io/en/stable/docs/tutorials/pixel_classification.html) includes the following description of the features:

   | Feature | Purpose |
   | :--- | :--- |
   | Gaussian filter | General-purpose (color & intensity) |
   | Laplacian of Gaussian | Blobby things, some edges |
   | Weighted deviation | Textured vs. smooth areas |
   | Gradient magnitude | Edges |
   | Structure tensor eigenvalues | Long, stringy things |
   | Structure tensor coherence | ‘Oriented’ regions (e.g. aligned cells, fibers) |
   | Hessian determinant | Blobby things (more specific than Laplacian) |
   | Hessian eigenvalues | Long, stringy things |

   If you are unsure where to start, try these four first as we find that they generally work. Then add one extra feature at a time to see if it actually improves your results.
   ```
   
6. Click on the dropdown box again to close it, then click **OK**.

7. Back in the **Train pixel classifier** window, click **Live prediction**. 
   
   ![QuPath train pixel classifier dialog with a yellow circle around the Live prediction
   button](/_images/qupath/example_tissue/train_pixel_classifier_dialog_live_prediction.jpg)
  
8. Give QuPath a moment to run the prediction. When it finishes, you will see the
   predicted tumor regions overlaid on your image. **Leave the Train pixel classifier
   window open for now.**

   ![QuPath fluorescence tissue viewer showing initial red pixel classification overlay over tissue](/_images/qupath/example_tissue/initial_tumor_segmentation.jpg)

## Refining the classifier

Now you can add or remove annotations to see how the classifications change. With
**Live prediction** turned on, the view automatically updates as you make changes.

Additionally, turning down the overlay transparency slider located at the bottom of
the training window often makes it easier to see the tissue underneath while you
work:
   
![QuPath Train pixel classifier dialog with the classification transparency slider circled in yellow, showing semi-transparent red classification over the tissue](/_images/qupath/example_tissue/transparency_slider.jpg)
   
Here are some tips for refining the classifier:
- Add new strokes wherever you spot obvious mistakes (for instance, tumor areas that
  were missed).
- Add or delete just 1–2 examples at a time so you can see what each change does.
- If live updates feel sluggish, switch Live prediction off while drawing, then turn it
  back on to see the new predictions.
- Automatic segmentation rarely comes out spotless. At some point, call it _good enough_
  and clean up the final region by hand.

In our test image, adding the extra strokes highlighted in yellow seemed to do the trick:

![QuPath fluorescence tissue viewer showing updated Tumor and Ignore annotations overlaid on blue nuclei and red-classified regions](/_images/qupath/example_tissue/final_annotations.jpg)

## Saving the classifier

1. When you are happy with the preview, type in a name for the classifier
   (e.g., ``tumor_classifier``) and click **Save**.

   ![QuPath Train pixel classifier window with a yellow circle around the Classifier name field set to tumor_classifier and the Save button](/_images/qupath/example_tissue/save_classifier.jpg)

## Creating objects

1. Click **Create objects** to turn the pixel prediction into an actual region
   annotation you can measure and analyze later.
   
   ![QuPath Train pixel classifier window with a yellow circle and arrow pointing to the Create objects button over a red and orange tissue classification view](/_images/qupath/example_tissue/create_objects.jpg)

2. In the dialog box, choose **Full image** as the parent object so it applies across
   the whole slide, then click OK.
   
   ![QuPath Pixel classifier dialog asking to choose parent objects with Full image selected](/_images/qupath/example_tissue/pixel_classifier_parent_selection_dialog.jpg)

3. In the **Create objects** window, set:
   - **Minimum object size:** ``500``
   - **Minimum hole size:** ``50``

   Setting a minimum object size filters out tiny specks and single-pixel noise, while
   setting a minimum hole size fills in small gaps inside your region.
      
   ![QuPath Create objects dialog with New object type set to Annotation, Minimum object size 500 µm^2, Minimum hole size 50 µm^2, unchecked options, and OK and Cancel buttons](/_images/qupath/example_tissue/create_object_dialog.jpg)

4. Click **OK**. QuPath will add a new **Tumor** region to the **Annotation list**.

   ![QuPath fluorescence tissue view with a yellow arrow pointing to a selected locked Annotation (Tumor) entry and yellow-outlined classified regions](/_images/qupath/example_tissue/pixel_classification_results.jpg)

## Refining the final annotation

1. If you want to tidy up the final region by hand, unlock it first:

   - Right-click the annotation in the Annotation list.
   - Select Unlock so the padlock icon disappears.

   ![QuPath train pixel classifier dialog with a yellow circle around and an arrow pointing at the
   create objects button](/_images/qupath/example_tissue/unlock_annotation.jpg)

2. Edit the annotation as normal until you are happy with it.

3. When you are happy with the final result, clean up your training
   strokes by holding ``Ctrl`` (or ``Cmd`` on a Mac) and clicking each one, then pressing
   ``Delete``.

   ![QuPath Annotations panel showing 12 annotations with 11 items selected across Ignore* and Tumor entries](/_images/qupath/example_tissue/multi_select_objects.jpg)

4. Select **Yes** in to confirm deletion.
   
   ![QuPath Delete objects confirmation dialog asking whether to delete 11 selected objects with Yes and No buttons](/_images/qupath/example_tissue/confirm_object_delete.jpg)

5. Your screen should look similar to this once everything is cleaned up.

   ![QuPath fluorescence tissue viewer showing red-outlined Tumor annotations with Annotation (Tumor) listed in the Annotation list](/_images/qupath/example_tissue/final_screenshot_classification.jpg)

## Tips

```{dropdown} Lowering the resolution for smoother annotations
We used **Full** resolution above, which can leave region edges looking a bit blocky or jagged. Choosing a slightly coarser setting like **Very High** or **High** can give smoother borders, though you trade away a little fine detail.

In the comparison below, blue shows the boundary at **Full** resolution and yellow shows **Moderate**.

![Zoomed-in fluorescence microscopy view comparing yellow and blue pixelated region boundaries over blue-stained tissue](/_images/qupath/example_tissue/resolution_comparison.jpg)
```

```{dropdown} Deleting training annotations automatically
If you are confident your classifier is done, you can check **Delete existing objects** in the **Create objects** window to remove old annotations automatically. Just keep in mind that deleting them makes it harder to go back and retrain the classifier later.

![QuPath Create objects dialog with Minimum object size 500 µm^2, Minimum hole size 0 µm^2, and Delete existing objects checked](/_images/qupath/example_tissue/create_objects_check_delete_objects.jpg)
```


