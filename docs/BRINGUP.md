# Testing a new board

Written for Rev C. On Rev E there is no TP8 or USB-C, the halo pull-down is on
the board, and it sits on 1.5 mm spacers, not directly on the standoffs.

Do these in order on each board. Read [KNOWN-ISSUES.md](KNOWN-ISSUES.md) first.

**Safety**

- PoE is up to 57 V. Measure `VIN+` (TP15) against `VIN−` on M1's input side,
  not against GND: the input is isolated from the board's ground.
- Never plug or unplug the panel (J1) with power on.
- Fit the halo pull-down (known issue 4) before powering a board without a panel.

**Test points:** TP1 +5V · TP2 +3V3_PHY · TP4, TP9, TP10 GND · TP7 +5V_POE ·
TP8 +5V_USB · TP12 MDC · TP14 PHY reset · TP15 VIN+

## 1. Unpowered

1. Check that all halo LEDs face outward and J1's solder is flat on the panel side.
2. Measure +5V (TP1) and +3V3 (TP2) to GND. Neither should be a short. About
   300 Ω on +3V3 is normal.
3. Seat the board on a bare panel. It should sit flat on the standoffs without
   rocking. Check J2's pins against the shield can (known issue 3).

## 2. PoE, no panel

| Check | Expect |
|---|---|
| TP15 to M1 VIN− | 44–57 V |
| TP7 | 5.0–5.4 V |
| TP1 | about 0.3 V below TP7 |
| TP2 | 3.30 V ± 3 % |
| D24 (blue) | On; it may flicker, as the load is near the PoE minimum |

Try both a switch that powers the data pairs (Mode A) and an injector that
powers the spare pairs (Mode B). Mode B has not been tested yet.

## 3. With the panel

1. Power off, attach the panel, then apply PoE. The panel should boot.
2. TP1 should stay at or above 4.75 V during boot with the backlight on.
3. Check that the firmware clears the PHY loopback bit (known issue 1).
4. Expect a link at 100 Mbit/s full duplex, a DHCP lease, and no lost pings.
5. Unplug and replug the cable a few times. The link should return by itself.

## 4. Halo and expansion

1. Light the LEDs one at a time: 24, in order, facing outward.
2. Run a white soak at your firmware's brightness limit and watch M1's
   temperature and TP1.
3. Scan the Qwiic bus with a known device, and toggle the J7 pins.
