# User guide

Both versions display a numbered text menu in a terminal. Read the selected option and all prompts before continuing. Use the version-specific pages for the complete option-by-option behavior: [V1](V1_GUIDE.md) and [V2](V2_GUIDE.md).

## Starting and navigating

1. Download a release ZIP, verify its hash, extract it, and read the package's `README_GUIDE.md`.
2. Run `BLACKHEART_WINDOWS_TOOLKIT.bat` from the extracted folder.
3. Enter the number shown beside the operation and press Enter.
4. If the operation asks for confirmation, answer only after reviewing the warning. V1 uses Y/N for DISM, network reset, and winget all-upgrade. V2 asks for exact `YES` for DISM repair, CHKDSK, network reset, TEMP cleanup, restore-point creation, and winget all-upgrade.
5. Let repairs/scans finish and read their output. Some Windows operations may take several minutes or request a restart.
6. Use option 0 to exit. Avoid closing the terminal while a repair or cleanup is active.

V1 requests administrator approval before showing its menu. V2 can show reports without automatic elevation; relaunch it as administrator only when a selected operation needs it.

## Understanding the results

- Console command output reports what the Windows utility printed. A launcher message saying the command “finished” is not proof that the operation succeeded; inspect its exit/output and Windows logs.
- V1 option 1 and option 5 append system/network details to its session log. SFC, DISM, CHKDSK, and DNS command output is not consistently copied into that log.
- V2's report functions generally save timestamped text files. Option 1 is a live display; option 25 writes an HTML report. Some report commands may produce partial files if Windows blocks access or a cmdlet fails.
- A battery report requires supported battery hardware. Physical-disk and security details depend on Windows edition, hardware, and drivers.
- The V2 SHA-256 option prints a hash for a chosen file; it does not upload the file or validate the result against a publisher unless you compare it to a trusted published hash.

## Report location and privacy

Both scripts use:

```text
%USERPROFILE%\Desktop\BLACKHEART_Toolkit_Reports
```

The source assumes that Desktop path is available and writable. Reports/logs may contain the Windows account name, computer name, IP/network configuration, hardware identifiers or serial numbers, installed software, and event messages. Check and redact the contents before sending them to anyone or posting them publicly.

## Safe exit

Choose **0 — Exit** in the menu. If a repair, disk scan, or cleanup is in progress, wait for the command to finish unless its own output says it is safe to stop. After a network reset, restart Windows if advised and reconnect VPN/custom network settings as needed.

For risks and operation-specific cautions, read [Safety](SAFETY.md).
