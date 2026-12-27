# Pinout

Taken from the nets in `backbox-poe.kicad_pcb`.

## J1: panel header

Mates with the 40-pin header (J3) on the back of the Waveshare panel. The power
pins are **mirrored from a Raspberry Pi header**: pin 1 is 5 V, pin 2 is 3V3.

| Pin | Panel | Used for | Pin | Panel | Used for |
|--:|---|---|--:|---|---|
| 1 | 5 V | +5V to panel | 2 | 3V3 | not connected |
| 3 | 5 V | +5V to panel | 4 | GPIO7 | SDA |
| 5 | GND | GND | 6 | GPIO8 | SCL |
| 7 | GPIO37 | J7.5 | 8 | GPIO2 | J7.12 |
| 9 | GPIO38 | J7.6 | 10 | GND | GND |
| 11 | GPIO5 | J7.7 | 12 | GPIO3 | J7.8 |
| 13 | GND | GND | 14 | GPIO4 | J7.9 |
| 15 | GPIO21 | J7.10 | 16 | GPIO28 | RMII CRS_DV |
| 17 | GPIO22 | J7.11 | 18 | 3V3 | not connected |
| 19 | GND | GND | 20 | GPIO29 | RMII RXD0 |
| 21 | GPIO24 | not connected (Rev C, D: USB D−) | 22 | GPIO30 | RMII RXD1 |
| 23 | GPIO25 | not connected (Rev C, D: USB D+) | 24 | GPIO31 | RMII MDC |
| 25 | USBD_N | not connected | 26 | GND | GND |
| 27 | USBD_P | not connected | 28 | GPIO34 | RMII TXD0 |
| 29 | GND | GND | 30 | GPIO35 | RMII TXD1 |
| 31 | GPIO32 | J7.13 | 32 | GPIO49 | RMII TX_EN |
| 33 | GND | GND | 34 | GPIO50 | RMII REF_CLK, 50 MHz from the PHY |
| 35 | GPIO46 | Qwiic SDA | 36 | GPIO51 | PHY reset |
| 37 | GPIO47 | Qwiic SCL | 38 | GPIO52 | RMII MDIO |
| 39 | GPIO48 | Halo data | 40 | GND | GND |

GPIO37 and GPIO38 are the panel's console UART. The PHY address is 1.

## J7: GPIO header

| Pin | Signal | Pin | Signal |
|--:|---|--:|---|
| 1 | 3V3 | 2 | 5 V |
| 3 | GPIO7 (SDA) | 4 | GPIO8 (SCL) |
| 5 | GPIO37 | 6 | GPIO38 |
| 7 | GPIO5 | 8 | GPIO3 |
| 9 | GPIO4 | 10 | GPIO21 |
| 11 | GPIO22 | 12 | GPIO2 |
| 13 | GPIO32 | 14 | GND |

The schematic names GPIO2, GPIO22 and GPIO32 `LD2410_*`, after a radar sensor
that is no longer on the board. They are free. J7 is not keyed: check pin 1.

## J6: Qwiic

1 GND, 2 3V3, 3 SDA (GPIO46), 4 SCL (GPIO47). Pull-ups are on the board.
