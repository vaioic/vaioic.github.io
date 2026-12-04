# Installing QuPath

## Download the installer

1. Navigate to the official [QuPath releases website](https://github.com/qupath/qupath/releases).

2. Download the appropriate installer for your platform. For your convenience, the
   v0.7.0 links are provided here:

   ```{tab} macOS
   We recommend installing the Intel version of QuPath as it has better compatibility with the Zeiss CZI-files. Download the ``.pkg`` file:

   * [QuPath-v0.7.0-Mac-x64](https://github.com/qupath/qupath/releases/download/v0.7.0/QuPath-v0.7.0-Mac-x64.pkg)
   ```

   ```{tab} Windows
   Download the ``.msi`` file:

   * [QuPath-v0.7.0-Windows.msi](https://github.com/qupath/qupath/releases/download/v0.7.0/QuPath-v0.7.0-Windows.msi)

   ```

   ```{tab} Linux
   Download the linux ``.tar.gz`` file:

   * [QuPath-v0.7.0-Linux.tar.xz](https://github.com/qupath/qupath/releases/download/v0.7.0/QuPath-v0.7.0-Linux.tar.xz)
   ```

## Installation

```{tab} macOS
1. Open the downloaded installer. You will see a warning saying that the file cannot be opened (see image below). **DO NOT CLICK ON THE BLUE BUTTON**. Click on **Done**.

   ![macOS alert box warning that the file cannot be verified with the Done button circled in yellow](/_images/qupath/install/macos_install_step_1.png)

2. Open **Settings** then find **Privacy & Security** on the left panel.

3. Scroll down to the **Security** section. You should see a warning that the QuPath installer was blocked. Click on **Open Anyway**.

   ![macOS System Settings Privacy & Security window with Privacy & Security and the Open Anyway button for QuPath-v0.7.0-Mac-x64.pkg circled in yellow](/_images/qupath/install/macos_install_step_2_and_3.png)

4. A popup should appear. Click on **Open Anyway**.

   ![macOS alert box warning that the file cannot be verified with the Open Anyway button circled in yellow](/_images/qupath/install/macos_install_step_4.png)

5. The installation wizard should appear. Follow the installer prompts to finish installing QuPath.

   ![QuPath-0.7.0-x64 macOS installer Introduction screen with Continue button](/_images/qupath/install/macos_install_step_5a.png)

   ![QuPath-0.7.0-x64 macOS installer Installation Type screen showing 286.6 MB size on Macintosh HD and Install button](/_images/qupath/install/macos_install_step_5b.png)

   ![QuPath-0.7.0-x64 macOS installer Summary screen showing a green checkmark and The installation was successful message](/_images/qupath/install/macos_install_step_5c.png)

6. Launch QuPath by searching for it using Finder (Cmd + Spacebar).

   ![macOS search overlay with "qupath" typed in and QuPath-0.7.0-x64 highlighted at the top](/_images/qupath/install/macos_install_step_6.png)
```

```{tab} Windows
1. Run the downloaded `.msi` file.
  
   ![QuPath Setup Wizard welcome screen on Windows with Next button highlighted](/_images/qupath/install/windows_install_step_1.png)

2. Follow the wizard prompts. We recommend keeping the default installation directory unless restricted by system admin policies.

   ![QuPath Setup Destination Folder screen showing default AppData Local path and Next button highlighted](/_images/qupath/install/windows_install_step_2.png)

3. Finish installation.

   ![QuPath Setup Wizard showing installation screen with Finish button highlighted](/_images/qupath/install/windows_install_step_3.png)

4. Launch **QuPath** from your Start Menu.

   ![Windows search menu with qupath-0.7.0 typed in and QuPath-0.7.0 App shown as the best match](/_images/qupath/install/windows_install_step_4.png)

```

`````{tab} Linux
1. Extract the `.tar.gz` archive:
   ```bash
   tar -xzf QuPath-v0.5.x-Linux.tar.gz
   ```
2. Navigate into the directory and launch the binary executable:
   ```bash
   cd QuPath
   ./bin/QuPath
   ```
`````

## Tips and tricks

```{dropdown} Stop popups when starting QuPath

Be default, QuPath displays three popups on starting up. If you want to stop them from
appearing each time:

1. In the first popup (QuPath license notice), **check Don't show this again (always
   accept)**.
   
   ![QuPath Notice license dialog with the Don't show this again checkbox checked and circled in yellow](/_images/qupath/install/tip_popup_1.png)

2. In the second popup (Welcome to QuPath), **uncheck Show this on startup** box on the bottom that says  (bottom left).

   ![Welcome to QuPath v0.7.0 dialog with the Show this on startup checkbox unchecked and circled in yellow](/_images/qupath/install/tip_popup_2.png)

3. Finally, in the third popup (Extensions prompt) **uncheck Remind me next time**.
   
   ![QuPath Extensions prompt asking to open Extension Manager with the Remind me next time checkbox unchecked and circled in yellow](/_images/qupath/install/tip_popup_3.png)
```

```{dropdown} Configuring Memory (RAM) Allocation

For large slide analysis or heavy pixel classification tasks, you may need to increase QuPath's allocated memory:

1. In QuPath, go to **Edit** &rarr; **Preferences** in the main menu bar to open the Preferences panel.
2. Go to **General**, then adjust the **Set max memory** setting. Set this to approximately **75% of your total system RAM** (e.g., set to `12000` MB if your PC has 16 GB RAM).
   
   ![QuPath Preferences General tab with a yellow arrow pointing to Set max memory](/_images/qupath/install/tips_memory.png)
  
3. Close the panel. 
4. Restart QuPath for changes to take effect.

  
```