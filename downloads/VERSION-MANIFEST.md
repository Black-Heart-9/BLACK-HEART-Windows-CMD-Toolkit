# Version and download manifest

These are the original ZIP files committed under `downloads/` and attached unchanged to their published releases. Both archives passed ZIP CRC validation. Each release asset was downloaded again from GitHub and compared byte-for-byte with the repository copy.

| Version | Original package | Size | SHA-256 | Release | Direct asset |
| --- | --- | ---: | --- | --- | --- |
| V1.0.0 | `BLACKHEART_Windows_CMD_Toolkit.zip` | 5,908 bytes | `40ec6500d38d6d5fc6c490f11706294242ea263b721865ff40636c72fa428687` | [V1 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v1.0.0) | [Download V1 ZIP](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/download/v1.0.0/BLACKHEART_Windows_CMD_Toolkit.zip) |
| V2.0.0 | `BLACKHEART_Windows_Toolkit_V2.zip` | 10,693 bytes | `c4c467d543beb0af655b3291e5784b1cde387d3389c63e7da752054dab9f11c7` | [V2 release](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/tag/v2.0.0) | [Download V2 ZIP](https://github.com/Black-Heart-9/BLACK-HEART-Windows-CMD-Toolkit/releases/download/v2.0.0/BLACKHEART_Windows_Toolkit_V2.zip) |

## Verify a downloaded file

In PowerShell, run the command for the downloaded package and compare the SHA-256 result with the exact version above:

```powershell
Get-FileHash .\BLACKHEART_Windows_CMD_Toolkit.zip -Algorithm SHA256
Get-FileHash .\BLACKHEART_Windows_Toolkit_V2.zip -Algorithm SHA256
```

Do not run an archive if its digest differs. The V2 release is the latest supplied version.
