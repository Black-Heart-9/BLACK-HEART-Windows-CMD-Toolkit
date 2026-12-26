# Installation

## Current availability

There is currently no installable toolkit in this repository: neither the V1
nor V2 scripts, guides, or ZIP packages are present, and no GitHub releases are
published. Do not download or run packages from unofficial links.

## When a verified package is published

1. Open the repository's **Releases** page and choose the intended version.
2. Download its named ZIP asset and the matching SHA-256 checksum information.
3. Verify the checksum using a trusted local tool. On Windows PowerShell:

   ```powershell
   Get-FileHash .\BLACKHEART_Windows_CMD_Toolkit.zip -Algorithm SHA256
   ```

   Compare the displayed hash with the value published for that exact asset.
4. Extract the ZIP to a directory you control. Do not run scripts directly from
   an archive or an untrusted temporary location.
5. Read the guide included for that version before launching anything.
6. Use the documented launcher only after reviewing its contents. Do not run
   as administrator unless a verified operation requires elevation and you
   understand why.

The example archive name above is a name supplied in the project request; it
does not indicate that the archive is currently available.

## CMD and PowerShell

The actual entry point and PowerShell requirements cannot be confirmed without
the source. Do not guess a BAT or PS1 filename, change the execution policy,
or bypass an execution-policy prompt to make an unverified package run.
Version-specific instructions will be added after the scripts are available.

## Common installation problems

- **No release or ZIP is listed:** no official package has been published here
  yet.
- **Checksum does not match:** do not run the file. Re-download only from the
  official release and report the mismatch.
- **Windows blocks the file:** do not disable security protections. Verify the
  origin and inspect the source first.
- **Administrator prompt appears:** cancel unless the reviewed documentation
  explains why the specific operation needs elevation.
- **PowerShell reports a policy error:** do not weaken the machine-wide
  execution policy. The supported launch method is not yet known.
