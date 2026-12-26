# BLACK HEART Windows CMD Toolkit

**A Windows command-line toolkit project by BLACK HEART.**

The repository describes a toolkit for Windows diagnostics, troubleshooting,
maintenance, network utilities, and administration. The scripts and original
V1/V2 ZIP packages are not present in the repository at this time, so their
menus, exact behavior, requirements, and safety characteristics have not yet
been verified. This repository currently provides project documentation and
automated checks—not an installable toolkit.

> [!IMPORTANT]
> Do not run scripts obtained from an unverified source or grant administrator
> access to code you have not reviewed. No runnable toolkit package is currently
> published here.

## Project status

| Version | Status in this repository | Verified features |
| --- | --- | --- |
| V1 | Source and package not available | None; cannot inspect or verify |
| V2 | Source and package not available | None; cannot inspect or verify |

The existing repository description reports diagnostics, troubleshooting,
maintenance, network utilities, and Windows administration as project goals.
Those are not verified implementation claims until the corresponding source is
available.

## Requirements and supported Windows versions

The supported Windows versions, dependencies, required PowerShell version, and
administrator requirements cannot be confirmed without the toolkit files.
Windows CMD and PowerShell are mentioned by the project name, but their use by
any particular version has not been verified.

## Installation and quick start

There is no installer or downloadable ZIP in this repository yet. Do not follow
third-party download links claiming to be official project packages.

When verified packages are added, the intended basic process will be to
download the versioned ZIP from this repository, verify its published
SHA-256 checksum, extract it, read that version's guide, and launch only the
reviewed entry point. Until then, there is no safe, supported quick-start
command.

See [Installation](docs/INSTALLATION.md) for the current status and
[Safety](docs/SAFETY.md) before running any future system-maintenance script.

## Documentation

- [User guide](docs/USER_GUIDE.md)
- [V1 guide](docs/V1_GUIDE.md)
- [V2 guide](docs/V2_GUIDE.md)
- [Feature inventory](docs/FEATURES.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Safety guidance](docs/SAFETY.md)
- [FAQ](docs/FAQ.md)
- [Version/package manifest](downloads/VERSION-MANIFEST.md)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Security reporting](SECURITY.md)

## Safety

System repair and network configuration tools can change device state, interrupt
connectivity, or require elevated privileges. Make a backup before using such
tools, understand each operation, and do not elevate a program simply because
it requests administrator access. The behavior of the absent V1/V2 sources has
not been audited.

## Troubleshooting

The specific errors and recovery steps depend on the actual scripts and are not
known yet. General notes for common Windows utilities are in
[Troubleshooting](docs/TROUBLESHOOTING.md); they are not a substitute for
version-specific instructions.

## Contributing

Contributions are welcome; read [CONTRIBUTING.md](CONTRIBUTING.md) first.
Source packages and their documentation should be supplied for review before
version-specific behavior is described or distributed.

## Security

Please follow [SECURITY.md](SECURITY.md) to report security concerns. Do not
publish sensitive information or exploit details in a public issue.

## License

No license has been declared. Until the project owner selects and adds a
license, the repository should not be assumed to grant permission to reuse,
modify, or redistribute its contents.

## Version information

The project prompt identifies V1 and V2 package names, but neither package is
available in the checked-out repository or accessible workspace. No GitHub
releases or version tags are present. See the [version manifest](downloads/VERSION-MANIFEST.md)
for the verified distribution status.
