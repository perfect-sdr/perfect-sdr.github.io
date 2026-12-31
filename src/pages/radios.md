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

These are [programmed over their cable](features/handhelds.html), without another program. Any other handheld can be in the list of your radios.

| Radio | Channels |
|---|---|
| Baofeng UV-5R, UV-5R Plus, UV-5RA, UV-5RE, UV-5X, UV-5RX3, 5RX, UV-5G Pro, GT-3, GT-5R, F-11, BF-F8HP, UV-6, UV-6R, UV-82, UV-82HP, UV-82X3, Baojie BJ-UV55 | 128 |
| Baofeng UV-9R, UV-9R Plus, UV-9R Pro, BF-A58, BF-A58S, UV-82III, UV-S9X3 | 128 |
| Retevis RT-5R, RT6, Radioddity UV-5G, MTC UV-5R-3, BTECH UV-5X3, GMRS-V1, MURS-V1 | up to 128 |
| BTECH GMRS-V2, MURS-V2 | 200 |
| Baofeng UV-17, UV-13 Pro, Radtel RT-620 | 999 |
| Radioddity GA-510 V2 | 128 |
| Baofeng UV-17 Pro, UV-17 Pro GPS, UV-17R, UV-17R Plus, UV-21 Pro, UV-21 Pro V2, UV-21 Pro GPS, UV-25, UV-28, UV-28 Plus, UV-32 | 1000 |
| Baofeng UV-5RM, UV-5RM Plus, UV-5RH, 5RM, K5 Plus, BF-F8HP Pro, GM-5RH, GM-21, MaxTalker MT-5RM, P15, Radioddity UV-5G Plus, GM-30 Plus, GM-30 Pro | 1000 |
| Baofeng BF-5RH Pro, UV-5RH Pro, UV-5RM Pro, UV-5RM Plus GPS | 640 |
| Baofeng UV-5R Mini, UV-5G Mini, BF-K6 | 999 |
| TIDRADIO TD-H3, TD-H8 of all generations, TD-H9, TD-UV68, Radtel RT-730 | 199 |
| Radtel RT-470, RT-470L, RT-470X, RT-495, RT-630, Hiroyasu HI-8811, Anysecu UV-A37, Abbree AR-730, Radioddity GS-10B | 256 |
| Radtel RT-490, MML JC-8629, Socotran FB-8629, Jianpai 8800 Plus, Boristone 8RS, Abbree AR-869, HamGeek HG-590 | 255 |
| Radtel RT-900, RT-910, RT-920, Bajeton BJ7800, Talkpod A36plus | 512 to 999 |
| Radioddity GA-510, GS-5B, TIDRADIO TD-H6, Retevis RA85, RA685, Abbree AR-F5, SenhaiX 8800, Cignus XTR-5, Anysecu AC-580 | 128 |
| TYT TH-UV88, TH-UV98, Retevis RT85, RA89, RA89R, P2, P62, Explorer QRZ-1 | 200 |
| Wouxun KG-UV8D, KG-UV8D Plus, KG-UV8E, KG-UV8H, KG-UV9D Plus, KG-UV9K, KG-UV9PX, KG-UV9GX, KG-UV9G Pro, KG-935G, KG-935G Plus, KG-935H, KG-WV50, for cars KG-XS20G, KG-XS20G Plus, KG-XS20H, KG-UV980P, KG-UV920P-A, KG-1000G, KG-1000G Plus | 999 |
| Wouxun KG-UV96G | 400 |
| Wouxun KG-UVD1P, KG-UV2D, KG-UV3D, KG-UV6D, KG-UV6X, KG-805G, KG-816, KG-818 | 128 to 199 |
| Yaesu FT-4XR, FT-4XE, FT-4VR, FT-65R, FT-65E, FT-25R | 200 |
| Yaesu FT-60R, FT-60E, VX-6R, VX-6E, VX-3R, VX-3E, and for cars FT-7800R, FT-7800E, FT-7900R, FT-7900E | 999 to 1000 |
| Yaesu VX-7R, VX-5R | 220 to 450 |
| For cars: Yaesu FT-8800R, FT-8800E, FT-8900R, FT-8900E | 799 to 1024 |
| For cars: Yaesu FT-8100R | 198 |
| For cars: Yaesu FT-8000R | 100 |
| For cars: Yaesu FT-7100M | 240 |
| Yaesu VX-150, VX-170, VX-177, and for cars FT-1802M | 200 |
| Yaesu VX-1R | 52 |
| Yaesu VX-2R, VX-2E | 1000 |
| Yaesu FT-50R | 100 |
| For cars: Yaesu FT-1500M | 130 |
| For cars: Yaesu FT-90R | 180 |
| For cars: Yaesu FT-2800M | 200 |
| For cars: Yaesu FT-2900R, FT-2900E, FT-1900R, FT-1900E | 200 |
| Yaesu VX-8R, VX-8E, VX-8DR, VX-8DE, VX-8GR, VX-8GE | 900 |
| Yaesu FT-70DR, FT-70DE, FT1DR, FT1DE, FT2DR, FT2DE, FT3DR, FT3DE, FT5DR, FT5DE | 900 |
| Icom IC-V80, IC-V80E, IC-V86, IC-V82, IC-U82, IC-T10, IC-T70A, IC-T70E | 200 to 300 |
| Icom IC-T7H, IC-T8A, IC-Q7A, IC-Q7E, IC-W32A, IC-W32E | 60 to 200 |
| Icom IC-2300H, IC-2200H | 200 |
| Icom IC-2100H, IC-208H, IC-E208, ID-800H | 100 to 500 |
| Icom IC-E90, IC-T90, IC-T90A, IC-P7, IC-E7 | 500 to 1000 |
| Icom IC-2730A, IC-2730E | 1000 |
| Icom IC-2720H | 200 |
| Icom IC-2820H | 500 |
| Icom ID-31A, ID-51A, ID-51E, also Plus and Plus2 | 500 |
| Icom ID-4100A, ID-4100E, ID-5100A, ID-5100E, ID-880H, ID-80H | 1000 |
| For cars: BTECH UV-2501, UV-2501+220, UV-5001, UV-25X2, UV-25X4, UV-50X2, QYT KT8900, KT8900R, KT8900D, KT7900D, KT5800, KT980 Plus, KT-UV980, KT-WP12, KT-5000, WACCOM MINI-8900, Juentai JT-6188 Mini and Plus, Sainsonic GT-890, Zastone MP-300, Luiton LT-588UV, Jetstream JT2705M, Surecom S-KT8900D, Radioddity QB25, Anysecu WP-9900, and the handheld QYT KT-8R | 200 |
| For cars: AnyTone AT-778UV, Retevis RT95, CRT Micron UV, Midland DBR2500, Yedro YC-M04VUS | 200 |
| For cars: AnyTone AT-5888UV, Intek HR-2040, Polmar DB-50M, Powerwerx DB-750X | 750 |
| For cars: TYT TH-9000D and TH-9000D Plus, Luiton LT-580, Retevis RT9000D | 200 |
| For cars: TYT TH-9800, TH-7800 | 800 |
| For cars: Retevis MA1 | 999 |
| For cars: Yaesu FTM-3200DR, FTM-3200DE, FTM-7250DR, FTM-7250DE | 199 |
| Kenwood TH-D72A, TH-D72E, and for cars: TM-D710A, TM-D710E, TM-D710GA, TM-D710GE, TM-V71A, TM-V71E | 1000 |
| Kenwood TH-D74A, TH-D74E, TH-D75A, TH-D75E | 1000 |
| Kenwood TH-F6A, TH-F7E | 400 |
| Kenwood TH-K20A, TH-K20E | 200 |
| Kenwood TH-D7A, TH-D7E, TH-G71A, TH-G71E, and for cars: TM-D700A, TM-D700E, TM-G707A, TM-G707E | 180 to 200 |
| For cars: Kenwood TM-V7A, TM-V7E | 280 |
| Kenwood TH-K2AT, TH-K2A, TH-K2E, TH-K2ET, and for cars: TM-271A, TM-271E, TM-281A, TM-281E, TM-471A, TM-471E | 50 to 100 |
| For cars: Leixen VV-898, VV-898S, VV-898E, LUITON LT-898UV, Jetstream JT270M, JT270MH | 198 to 199 |
| Retevis RB15, RB615 | 99 |
| Retevis RT1, RT26, Boblov X3Plus | 16 |
| Retevis RT23, RT87 | 128 |
| TDXone TD-Q8A, Boristone BR-3, Lanchonlh HG-UV98 | 128 |
| Radioddity R2, Retevis RT24 (also the newer one that charges over USB-C), RT24V, H777S | 6 to 16 |
| TYT TH-UVF8F, TH-UVF8D, TH-UVF1, Rugged RH5R-V2 | 128 |
| Quansheng UV-K5, UV-K5 (8), UV-K5 (99), UV-K6, UV-K1, Retevis RA79, MaxTalker TK-6 | 200 |
| Quansheng UV-K5 with the program F4HWN 4 | 200 |
| Quansheng TG-UV2+ | 200 |
| Quansheng TK11 | 999 |
| AnyTone TERMN-8R, OBLTR-8R | 200 |
| For cars, 4 m band: AnyTone AT-5189 | 250 |
| For cars: AnyTone AT-5888UVIII | 750 |
| TIDRADIO TD-M11 | 22 or 16 |
| Puxing PX-888K | 128 |
| For cars: BTECH UV-50X3 | 2 x 500 |
| For cars: Retevis RT98, AnyTone AT-779UV | 199 |
| Retevis HA1UV, HA2, Ailunce HA2 | 1024 |
| TYT UVL-15W | 1000 |
| Ruyage UV58 Plus, Radtel RT-890, Iradio UV-5118 Plus | 999 |
| Abbree AR-518, Iradio UV-5118, Hiroyasu UV-5118, Socotran UV-5118, Jianpai FT-UV78, Radtel RT-850, Ruyage UV58 | 128 |
| Quansheng UV-K1 and UV-K5 V3 with the program F4HWN 6.3 or 7.0, or Dondji | 1024 |
| Baofeng UV-B5, UV-B6 | 99 |
| Baofeng UV-3R | 99 |
| TYT TH-350, TH-UV3R, TH-UV3R-25 | 128 |
| TYT TH-UV8000D, TH-UV8000E | 128 |
| Baofeng BF-888S, BF-M4, BF-1901, BF-1904, BF-1909, BF-V8A, BF-T20, W31E, Retevis H777, H777 Plus, H777 V4 | 16 |
| Baofeng MP31 | 38 |
| Ansoko A-8S, Arcshell AR-5, AR-6, Greaval GV-8S, GV-9S, Maverick RA-100, RA-425, MaxTalker MT-8S, Radioddity GA-2S, Tenway TW-325, Zartek ZA-758 | 16 |
| Puxing PX-777, PX-328, PX-2R | 128 |
| Alinco DJ-G7T, DJ-G7E | 1000 |
| For cars: Alinco DR-735T, DR-735E | 1000 |
| For cars: BridgeCom BCM-220 | 250 |
| Kenwood TK-260G, TK-270G, TK-272G, TK-278G, TK-360G, TK-370G, TK-372G, TK-378G, TK-388G | up to 128 |
| For cars: Kenwood TK-760G, TK-762G, TK-768G, TK-860G, TK-862G, TK-868G | up to 128 |
| Kenwood TK-280, TK-380, TK-2140K, TK-3140K, TK-3140K2, TK-3140K3 and for cars TK-780, TK-880: the first group | 250 |
| Kenwood TK-270, TK-278, TK-370, TK-378 | 32 |
| Kenwood TK-272, TK-372 | 10 |
| Kenwood TK-260, TK-360 | 4 |
| For cars: Kenwood TK-760, TK-768, TK-860, TK-868 | 32 |
| For cars: Kenwood TK-762, TK-862 | 2 |
| For cars: Kenwood TK-7108, TK-8108 | 8 |
| For cars: Kenwood TK-7102, TK-8102 | 4 |
| Weierwei VEV-V8 Plus | 199 |
| Weierwei VEV-V6 | 128 |
| KSUN M6 | 80 |
| KYD NC-630A, Plant-Tours MT-700 | 16 |
| KYD IP-620 | 200 |
| Feidaxin FD-268A, FD-268B, FD-288A, FD-288B, FD-150A, FD-160A, FD-450A, FD-460A, FD-460UH | 99 |
| For cars: Zastone ZT-D9000 | 512 |
| For cars: Baojie BJ-9900 | 256 |
| For cars: Luiton LT-725UV, Baojie BJ-218 (also Zastone, Hesenate), BJ-318 | 256 |
| Alinco DJ-596, DJ-175, and for cars DR-135T, DR-235T, DR-435T, DR-03T, DR-06T, Jetstream JT220M | 100 |
| Baofeng BF-T8, BF-U9, Arcshell AR-8, Retevis RB27 | 99 |
| Baofeng BF-T1 | 20 |
| Retevis RT15, RT18, RT20, RT21, RT21H, RT22, RT29, RT86, RT86A, RT86S, RT622, RB26, RB48, RB75, RB85, RB89, RB626, RB648, Radtel T18, Abbree AR-63, LUITON LT-316, TIDRADIO TD-M8, WLN KD-C1, KD-C1T, Zastone ZT-X6 | 16 to 32 |
| For FRS, GMRS, MURS and PMR446: Baofeng BF-T20FRS, BTECH FRS-A1, FRS-B1, Retevis H777H, RB17, RB17A, RB17P, RB17V, RB18, RB19, RB19P, RB23, RB27B, RB27V, RB28, RB28B, RB29, RB87, RB617, RB618, RB619, RB627B, RB628, RB628B, RB629, RT16, RT19, RT22S, RT40B, RT47, RT47V, RT68, RT76, RT619, RT647, RT668. The law has set their frequencies, so that only tones, names and power are changed | 5 to 128 |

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
