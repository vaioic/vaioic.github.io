# Introduction

```{note}
This walkthrough was developed using QuPath v0.7.0 on Windows.
```

This walkthrough will show you how to identify individual cells in fluorescently labeled
tissue. The dataset consists of an image with two fluorescent channels:
* **DAPI** - shown in blue, labels the nuclei.
* **AF555** - shown in orange, is the calnexin marker which labels the endoplasmic
  reticulum (ER).

The example image used in this tutorial was kindly provided by Yujin Jeong from the [Lien Lab](https://lienlab.vai.org/).

```{thumbnail} /_images/qupath/example_tissue/example_image.jpg
:width: 500px
:alt: Fluorescence microscopy tissue image showing dense blue nuclei, yellow-orange signal, and dark rounded regions
:title: Fluorescently labeled tissue. Blue: DAPI labeling nuclei. Orange: Calnexin marker labeling endoplasmic reticulum (ER).
:show_caption: True
```

## Create a QuPath project and import images

1. Click **Create project...** in the right-hand panel.
   
   ![QuPath main window with the Create project button circled in yellow under the Project tab](/_images/qupath/example_tissue/create_project_1.jpg)

2. Select **an empty directory** in the dialog box that pops up. QuPath requires that a
   new project is created in an empty directory and will throw an error otherwise.

   ![QuPath Select empty directory for project dialog with Select Folder highlighted](/_images/qupath/example_tissue/create_project_2.jpg)

3. Add the image by dragging and dropping it into the main QuPath window.

   ![QuPath Select empty directory for project dialog with Select Folder
   highlighted](/_images/qupath/example_tissue/drag_and_drop_add_images.gif)
   
4. In the **Import images** dialog box, **set image type to Fluorescence**, then click
   **Import**.
   
   ![QuPath Import images to project dialog box with Fluorescence dropdown and Import
   button circled](/_images/qupath/example_tissue/import_images.jpg)
   
5. Your image should open on its own. If it does not, double-click its name under
   **Image list** in the **Project** tab.

   ![QuPath main window showing a fluorescent tissue image](/_images/qupath/example_tissue/open_image.jpg)