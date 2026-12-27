# Known issues and Rev E changes

Found while bringing up Rev C in September 2026. They apply to **Rev C**, the
boards in use, and to Rev D, which changed only the outline. The files in this
repository are now the Rev E draft, which is meant to fix them;
[REV-E.md](REV-E.md) says what it actually does, and where it differs from the
suggestions below.

## Must fix

### 1. The Ethernet PHY starts in loopback

`U1` pin 48 (INTR) is unconnected. The IP101GA needs a pull-up there; without
one it can start in its receive-to-transmit loopback test mode and send every
frame back out of the port. A managed switch sees its own spanning-tree packets
return and blocks or disables the port. The link looks up, but no traffic
passes.

- **Rev E:** 5.1 kΩ from U1.48 to `+3V3_PHY`.
- **Until then:** clear `RX2TX_LPBK` (page 1, register 23, bit 13) in firmware
  straight after the Ethernet driver is installed. MMKeypad does this from the
  2026.09.03 release. A board that is stuck in its bootloader, or running older
  firmware, can still trip the port.

### 2. The USB-C connector (J3) cannot be used

J3 sits in the middle of the board. U2 is 0.84 mm from its body, and a plug's
overmold would have to pass below the board surface, so no cable seats.

- **Rev E:** move the connectors to a board edge.

### 3. RJ45 pins hit the panel's shield can

J2's through-hole pins stick out about 2.0 mm on the panel side. Only about
1.5 mm is free above the ESP32's shield can (4.45 mm standoff less 2.92 mm can).
The stack does not close, J1 makes poor contact, and some of those pins carry
PoE voltage next to a grounded can.

- **Rev E:** a surface-mount magjack. It must be rated for PoE.
- **On a Rev C board:** trim the pins and insulate them with polyimide tape.

### 4. The halo runs at full power with no panel attached

`HALO_DIN_3V3` floats when nothing drives it, and the LEDs light at random. The
design allows about 3.6 W for the halo; uncapped it can draw an estimated 7.2 W,
which overheats M1.

- **Rev E:** 10 kΩ from `HALO_DIN_3V3` to GND at U3.
- **On a Rev C board:** fit a pull-down first (4.7 kΩ across J1 pins 39 and 40
  worked) before applying PoE without a panel.

## Should fix

- **RJ45 latch.** The release tab is trapped against the board and is hard to
  reach without a tool.
- **PHY address straps.** `PHY_AD0` and `PHY_AD3` are only pulled through the
  jack's LEDs, which leaves them near 1.3 V, between logic levels. Boards have
  come up at address 1 as expected, but that is not guaranteed. Give each its
  own 10 kΩ to GND.
- **Dim jack LEDs.** Change R17 and R18 from 1 kΩ to 470 Ω.
- **No power sensing.** Firmware cannot tell PoE from USB or measure current.
  Add a divider from `+5V_POE` to a spare GPIO, and an INA219/INA226 on Qwiic.
- **PHY regulator decoupling.** Add 100 nF next to U1 pin 8; C5 is 34 mm away.
- **No pull-ups on the main I²C bus** (`SDA`/`SCL`). Qwiic has its own.

## Notes for firmware

- **GPIO39–48 need an internal regulator turned on.** On the ESP32-P4 those pins
  are powered from LDO channel 4, which sits near 1.2 V until configured. The
  halo is on GPIO48 and stays dark until firmware acquires the channel at
  3300 mV with `esp_ldo_acquire_channel()`.
- **Minimum PoE load.** The board alone draws about 6–10 mA at 48 V, around the
  802.3af minimum, so a switch may drop and re-detect it. It is stable with a
  panel attached. Low-power modes could bring the problem back.

## Notes for ordering

- J1's pins double as contacts on the panel side. Solder must stay within
  0.2 mm of the board surface; a 0.5 mm fillet made the connection intermittent.
- Have the assembled boards flying-probe tested. One Rev C board had an open
  PHY joint that this would have caught.
- Do not V-cut the panel. Parts sit about 1 mm from the north edge.
- Minimum via drill is 0.30 mm.

## Reported since

- **PHY supply decoupling** ([issue 4](https://github.com/nuvoxel/poe-backbox/issues/4)).
  U1's 3.3 V pins 14 and 36 have no capacitor nearby. This is also true of the
  Rev E draft: the nearest is C4, 21 mm from pin 14 and 14 mm from pin 36.
