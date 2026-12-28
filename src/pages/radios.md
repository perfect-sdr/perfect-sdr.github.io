title: Supported radios
about: SDR receivers, transceivers, antenna rotators and programs that Perfect SDR works with.

Is yours missing, or does it behave differently than it should? [Tell us](https://github.com/perfect-sdr/perfect-sdr/issues). Most drivers follow
the manuals of the makers, so a report from an owner helps a lot.

## SDRs on USB

On Linux, Windows and macOS.

| Radio | Range | What to know |
|---|---|---|
| RTL-SDR v3 | 0.5 to 1766 MHz | Below 24 MHz with direct sampling, switched by itself |
| Other RTL-SDR and DVB-T sticks | 24 to 1766 MHz with most | Tuners R820T, R820T2, R860 and FC0012. The RTL-SDR Blog V4 is not supported on shortwave |
| Airspy R2, Airspy Mini | 24 to 1800 MHz | |
| Airspy HF+, HF+ Discovery | 9 kHz to 31 MHz, 60 to 260 MHz | |
| HackRF One | 1 to 6000 MHz | Also transmits |
| SDRplay RSP | 1 kHz to 2 GHz | Needs the API of SDRplay, version 3.08 or later. The first antenna input is used |
| ADALM-Pluto | As the radio is set up, 325 to 3800 MHz as it is sold | Also transmits. It makes a network of its own over USB |
| Others with a SoapySDR module | | Needs SoapySDR 0.8 and the module of the radio |

Up to 2.4 MHz are shown at once.

## SDRs on the network

On all systems, also Android, iPad and iPhone.

| Radio | Address in the app |
|---|---|
| Any RTL-SDR behind `rtl_tcp` | `host:1234` |
| Radios behind a SpyServer, also the public ones on the internet | `sdr://host:5555` |
| KiwiSDR | `kiwi://host:8073` |
| ADALM-Pluto, Pluto+ | `pluto://host` |
| Hermes Lite 2 and other radios with the first protocol of openHPSDR | `hl2://host`, receiving only |
| SunSDR and others behind a program with TCI, such as ExpertSDR3 | `tci://host:50001`, receiving only |
| A [remote station](features/remote.html) of Perfect SDR | `station://host:7388` |

### Public radios

**Public radios**, beside Add radio, lists the SpyServer and KiwiSDR receivers that people share, with place, antenna, range, reception and free
places. Choose what you want to hear, and the ones that suit it best come first. **Connect** opens the right screen on the right frequency.

| Tab | Where it begins |
|---|---|
| QO-100 | The dish of somebody else, on the Morse beacon of the satellite |
| DX spots | Shortwave radios to hear the stations of the spots with |
| FT8 | 14.074 MHz while it is day at the radio, 7.074 MHz at night |
| SSTV | 14.230 MHz, radios with daylight first |
| Weather | 137.9 MHz, the radio with the next good pass of a Meteor satellite first |
| Digital | RTTY of the German weather service, or Morse code where that is out of reach |

WebSDR and OpenWebRX are web pages for a browser and cannot be added.

## Transceivers

Over a USB or serial cable, without another program. This list is made from the files the app itself uses.

{transceivers}

¹ Its own spectrum can be shown in the app. ² A receiver, it cannot transmit.

- **Not in the list?** For newer Icom, Kenwood, Yaesu and Elecraft radios there is an entry for any radio of that maker. Radios that
  imitate one of the list work with that entry.
- **FlexRadio, Apache Labs, SunSDR:** their programs speak like a Kenwood TS-2000, and there is an entry for that.
- **Any other radio** can at least be keyed over the cable, with RTS or DTR.
- **Your own entry:** a radio is a [text file](https://github.com/perfect-sdr/perfect-sdr/blob/main/crates/rig/src/radios/README.md).

### Other ways to a transceiver

| Way | For |
|---|---|
| Icom network | IC-705, IC-7610, IC-9700, IC-905 and others with network control, without a cable |
| Network port of the radio | Elecraft K4, Kenwood TS-890S and others |
| Serial port on the network | Every model above, for example with `ser2net` on a Raspberry Pi. Also for phones and tablets |
| Hamlib, `rigctld` | Several hundred more models |
| flrig | What flrig supports |
| OmniRig | What OmniRig supports, on Windows |

## Handheld radios

The Baofeng UV-5R and radios of the same kind can be [programmed over their cable](features/handhelds.html).

## Rotators

| Controller | How |
|---|---|
| Yaesu GS-232A, GS-232B, and those that imitate them | Serial cable, or a serial port on the network |
| EasyComm I, II, III, which many homemade ones use | The same |
| SPID Rot1Prog, Rot2Prog, MD-01 | The same |
| Hy-Gain DCU-1, Rotor-EZ | The same |
| Green Heron RT-20, RT-21 | The same |
| M2 RC2800, Prosistel, Radant | The same |
| Rotators plugged into a Yaesu transceiver | Through the transceiver |
| A rotator at a [remote station](features/remote.html) | Through the station |
| What else Hamlib knows | `rotctld` |
| What PstRotator knows | PstRotator with its UDP control |

## Programs and services

| For | Works with |
|---|---|
| Contacts from other programs | WSJT-X, JTDX, JTAlert, MSHV, N1MM Logger+ |
| Files | ADIF, ADIF as XML, Cabrillo, POTA, SOTA, WWFF |
| Online logs | LoTW, eQSL, QRZ, Club Log, HRDLog, Wavelog, Cloudlog, HamQTH, QRZCQ |
| Callsign lookup | HamQTH, QRZ.com, QRZCQ, HamCall.net, callook.info |
| Spots | DX Spider, CC Cluster, AR-Cluster, Parks on the Air, PSK Reporter |
| Assistants | Claude and others that speak MCP |

## Computers, tablets and phones

| System | |
|---|---|
| Windows | 64-bit, x86-64 |
| macOS | 14.2 or newer, with an Apple chip |
| Linux | x86-64 and 64-bit ARM. Ubuntu 22.04, Debian 12, Raspberry Pi OS 12, a current Fedora, or newer. A graphics driver with Vulkan |
| Android | 8 or newer, 64-bit ARM |
| iPad, iPhone | iPadOS or iOS 17 or newer, at the moment only [built by yourself](https://github.com/perfect-sdr/perfect-sdr#ipad-and-iphone) with a Mac |
