# Safety and security

## Electrical safety problems

If you find a fault in this design that could hurt someone or start a fire — a
clearance problem on the PoE side, a part run past its rating, an isolation
barrier that is not one — tell us before posting it publicly, so that people
with boards can be warned along with the fix.

Report it privately through GitHub: **Security → Report a vulnerability**
(<https://github.com/nuvoxel/poe-backbox/security/advisories/new>). If you
cannot use that, use the contact form at <https://nuvoxel.com/contact> and say
it is a safety report. Include the board revision, what you found, and how you
found it.

Faults that are already listed in [docs/KNOWN-ISSUES.md](docs/KNOWN-ISSUES.md)
do not need a private report.

## What this board is

The PoE side carries up to 57 V, and the 5 V output is isolated from it by the
PoE module. The board has not been through safety or EMC certification. Treat
it as a development board: bring a new one up by following
[docs/BRINGUP.md](docs/BRINGUP.md), and do not leave an untested board powered
and unattended.

## Software

There is no firmware in this repository. Report firmware problems to the
project that ships it, such as
[MMKeypad](https://github.com/nuvoxel/MMKeypad/security).
