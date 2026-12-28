title: Transmitting
about: Voice, Morse code, FT8, digital modes, APRS and SSTV with an ADALM-Pluto, a HackRF or a transceiver.

The transmitter is beside the waterfall on the Listen screen. It sends voice and Morse code. FT8, digital modes, APRS and SSTV
are sent from their own places in the app.

| | Receives while it sends | |
|---|---|---|
| ADALM-Pluto, Pluto+ | Yes | On USB or in the network |
| HackRF One | No | A second radio can receive meanwhile |
| [Transceiver](transceiver.html) | Depends on the radio | Through its sound card and its control cable |
| [Remote station](remote.html) | Depends on the radio | After somebody at the station has allowed it |

## Safety

- **Send on the air** is off after every start. Until you switch it on, everything goes into a recording, so you can hear how you
  sound first.
- With an SDR the app sends only within the ham bands, and ends when you tune out of them.
- Escape or **Stop** ends it at once.
- Other programs and assistants cannot switch it on.
- **Longest transmission** ends one that was forgotten.

## Frequencies

**Send on** chooses the shift of a repeater or another frequency. Through a satellite the app adds the Doppler shift and the other
sideband.

## Morse keys

A WinKeyer on a serial port or in the network sends Morse code, with speed, paddle and sidetone set in the app. Or a serial line keys the
transmitter, for Morse code and for RTTY.

## Before you start

You need an amateur radio license that is valid where you are. Pluto and HackRF are weak transmitters without filters: use a
filter for the band, also in front of an amplifier.
