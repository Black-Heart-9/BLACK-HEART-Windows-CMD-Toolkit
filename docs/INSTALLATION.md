# Installation

The official installers are the original ZIP packages attached to the published GitHub Releases. V2 is the latest supplied package.

## Download and extract (V1 or V2)

1. Open the repository's [GitHub Releases page](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases).
2. Select the release you want:
   - [V1.0.0 — BLACK HEART Windows CMD Toolkit V1](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0)
   - [V2.0.0 — BLACK HEART Windows CMD Toolkit V2 (latest)](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0)
3. Scroll to the release's **Assets** section.
4. Choose the matching ZIP:
   - V1: [`BLACKHEART_Windows_CMD_Toolkit.zip`](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/download/v1.0.0/BLACKHEART_Windows_CMD_Toolkit.zip)
   - V2: [`BLACKHEART_Windows_Toolkit_V2.zip`](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/download/v2.0.0/BLACKHEART_Windows_Toolkit_V2.zip)
5. On a phone/tablet, tap the ZIP asset name. On desktop, click it and choose **Save** if prompted. Wait for the download to finish.
6. Optionally verify the downloaded file's checksum before extracting:

   ```powershell
   Get-FileHash .\BLACKHEART_Windows_CMD_Toolkit.zip -Algorithm SHA256
   Get-FileHash .\BLACKHEART_Windows_Toolkit_V2.zip -Algorithm SHA256
   ```

   Compare the result only with the hash for the same version in the [version manifest](../downloads/VERSION-MANIFEST.md) or that version's release notes.
7. In File Explorer, right-click the ZIP and choose **Extract All...**. Choose a folder you control and extract it. Do not run a BAT or PS1 file from the ZIP preview.
8. Open the extracted folder and read its `README_GUIDE.md`.
9. Run `BLACKHEART_WINDOWS_TOOLKIT.bat` from the extracted folder.
10. Read the menu and prompts; select only operations whose effects you understand. Use the menu's exit option when finished.

## V1: batch toolkit

V1 contains `BLACKHEART_WINDOWS_TOOLKIT.bat` and `README_GUIDE.md`. Double-click the BAT launcher after extraction. It checks for administrator rights and requests UAC elevation before showing the menu; declining the prompt exits the script. V1 therefore runs the whole menu elevated, including report-only choices.

V1's report folder is `%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports`. The launcher creates a timestamped session log and options may create additional reports. Review those files before sharing because they can include system, account, hardware, and network information.

## V2: batch launcher and PowerShell engine

V2 contains `BLACKHEART_WINDOWS_TOOLKIT.bat`, `BLACKHEART_TOOLKIT_V2.ps1`, and `README_GUIDE.md`. Start the BAT launcher; it locates Windows PowerShell 5.1 and runs the adjacent PS1 engine. Do not separate the two scripts or rename them.

The launcher does not elevate itself. Read-only reports can run as a standard user, though some information may be unavailable. Run the BAT as administrator when you choose SFC/DISM repair, network reset, or restore-point operations that need elevation. The launcher passes `-ExecutionPolicy Bypass` to that PowerShell process; this is not a permanent machine-wide execution-policy change. Do not weaken the system execution policy manually.

V2 uses the same reports folder as V1. Menu option 19 can recursively remove eligible items in the user and Windows TEMP folders after you type `YES`; read [Safety](SAFETY.md) before approving it.

## Requirements and permissions

Both included guides specify Windows 10 and Windows 11. V1 uses CMD, Windows PowerShell for several reports, and built-in Windows utilities. V2 uses CMD, Windows PowerShell 5.1, and built-in Windows cmdlets/utilities. No third-party dependency is declared. `winget` is optional and is needed only for its application-update menu.

V1 asks for administrator permission at startup. V2 requests it only when the user chooses to relaunch the launcher elevated; some operations fail without the required rights. Do not approve UAC merely to satisfy a prompt if you do not intend to run the toolkit.

## Common installation problems

- **ZIP does not match the published checksum:** do not run it. Download the same version again from the official release.
- **BAT launcher cannot find PowerShell (V2):** verify you extracted all V2 files together and are running the included BAT on a supported Windows installation.
- **UAC prompt is declined (V1):** V1 exits; run it again and approve only if you intend to use it.
- **Access denied (V2 repair/reset/restore point):** close the toolkit and launch its BAT with **Run as administrator** for that operation.
- **Execution-policy message:** run the included BAT rather than launching the PS1 manually or changing the machine-wide policy.
- **`winget` is unavailable:** skip that option or update App Installer from Microsoft Store; other menu options do not require winget.
- **Report folder cannot be created:** both scripts assume a Desktop folder under `%USERPROFILE%`. Confirm that path is available and writable.
- **Battery report is unavailable:** battery reporting requires a device and Windows battery interface that support `powercfg /batteryreport`.
