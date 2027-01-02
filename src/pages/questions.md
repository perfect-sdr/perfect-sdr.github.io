title: Questions and answers
about: Frequently asked questions about Perfect SDR: cost, radios, transmitting, logbook, phones and problems.
short: Questions

Not here? [Ask on GitHub](https://github.com/perfect-sdr/perfect-sdr/issues).

## General

### What does it cost?
Nothing. There is no paid version, no trial time, no account and no advertising. The source code is open under the MPL-2.0.

### Which systems does it run on?
Windows, macOS with an Apple chip, Linux and Android. The iPad and the iPhone get it from the [App Store](https://apps.apple.com/app/id6854371798), and the newest version through [TestFlight](./#ios-test).

### Do I need a license?
Not for the program. To receive, most countries want no license, but what you may listen to differs from country to country. To transmit
you need an amateur radio license that is valid where you are.

### Can I try it without a radio?
Yes. Choose sample signals at the first start. The app then makes up signals, also for FT8 and SSTV. You can also listen with a [public
radio](radios.html#public-radios) on the internet.

### Does it need the internet?
No. It loads orbits, spots, propagation data and callsign lookups if there is a connection. Without one, receiving, logging, FT8 and all
decoders work, and satellite passes stay right for about two weeks.

### Which languages does it speak?
English, German and Turkish. The first page of the setup asks for it, and Settings, Language changes it.

### Does it collect data about me?
No. Reports about crashes are only sent if you switch that on, and you can read each one. The [privacy policy](privacy.html) lists
everything the app loads.

## Radios

### Which SDRs work?
RTL-SDR, Airspy, HackRF, SDRplay, ADALM-Pluto, and on the network `rtl_tcp`, SpyServer, KiwiSDR, Hermes Lite 2 and TCI. See the
[whole list](radios.html).

### Which stick should I buy to begin with?
An RTL-SDR v3 from RTL-SDR Blog. It receives VHF and UHF and, with a suitable antenna, shortwave too. Do not take the V4 if you want
shortwave, because the app does not support that one there.

### Does my transceiver work?
Probably: there are more than {count} models in the [list](radios.html#transceivers), and Hamlib brings several hundred more.

### Can I use several radios at the same time?
Yes, up to four, with 8 receivers in total. Each screen can use another one.

### Why can my phone or iPad not use a stick on USB?
The app reaches radios on phones and tablets only through the network. Put the stick on a computer or a
[Raspberry Pi](guides/network-radio.html).

### Can it be used at the same time as another SDR program?
Not with the same stick: it serves one program at a time. Close the other one.

## Transmitting

### Can it transmit?
Yes, with an ADALM-Pluto, Pluto+, HackRF, or a transceiver connected to the computer: voice, Morse code, FT8, digital modes, APRS and SSTV.
An RTL-SDR, Airspy or SDRplay can only receive.

### Can it start to transmit by mistake?
Transmitting is off after every start, and only you can switch it on, in the app. No other program and no assistant can. With an SDR it
sends only within the ham bands, and the longest transmission is limited.

### What happens if I press transmit without a transmitter?
The signal goes into a recording, and you can hear how you would sound.

### Can I talk through QO-100?
Yes, with a Pluto or Pluto+ and the equipment for 2.4 GHz. See [QO-100](features/qo-100.html).

## Logbook

### Can I import contacts from another program?
Yes, with an ADIF file. All fields are kept. [How to do it](guides/import-contacts.html)

### Can I export my contacts?
Yes. Export writes everything into an ADIF file, and the files of the app itself are open text.

### Does it work with WSJT-X?
Yes. Contacts you log in WSJT-X, JTDX, JTAlert, MSHV or N1MM can appear in the logbook at once. For FT8 you do not need WSJT-X, because the app
[reads and sends it itself](features/ft8.html).

### Does it send to LoTW, QRZ and Club Log?
Yes, also to eQSL, HRDLog, HamQTH, QRZCQ, Wavelog and Cloudlog, and it fetches confirmations. See [Online logs](features/online-logs.html).

### Can I use several callsigns?
Yes. Each has its own locator, power, antenna and online logs.

### What if my computer breaks?
Switch on the automatic backup, and [sync](guides/sync.html) with a second device. Both are off at first.

### Does it count contest points?
No. It gives running numbers, warns about stations worked twice and writes the Cabrillo file. The points are worked out by the organizers.

## Problems

### Windows or macOS warns about the program. Is it safe?
The downloads are not signed yet, because that costs money each year, and the systems warn about every such program. The source code is open,
and GitHub builds the downloads from it. Get them only from [our page](./#download) or GitHub.

### The stick does not appear
On Windows it needs the WinUSB driver, which [Zadig](https://zadig.akeo.ie) installs. On Linux install the package `rtl-sdr` and plug the stick in again. On all
systems, close other programs that use it. [Step by step](guides/first-signal.html)

### I hear only noise
Look at the antenna first, then at **RF gain**. Try Auto. An RTL-SDR v3 needs a long antenna for shortwave, the small one in the box is for VHF and UHF.

### There is no sound
Look whether the receiver is muted (key M), whether **Squelch** is too high, and which speaker is chosen in Settings, Sound. Of several receivers on
one radio only the one you chose last is heard. While scanning there is no sound.

### The frequency is a little wrong
That is normal for cheap sticks. Type a frequency you know in Settings, Radios and correction and press **Calibrate**.

### FT8 shows signals but no messages
The clock of the computer is wrong. It has to be right to about a second. Switch on the automatic time of the system.

### The picture is slow
Lower **Speed** and **Resolution** of the waterfall in the Set up of Listen, and switch off the 3D view. On Linux the app needs a graphics driver with Vulkan.

### How do I get a new version?
The app says when there is one, and installs it with a click on Windows, macOS, and with the AppImage. A `.deb`, `.rpm`, `.flatpak` or `.apk` is loaded and
installed again; everything you saved stays.

### Where do I report a problem?
On [GitHub](https://github.com/perfect-sdr/perfect-sdr/issues). Settings, Error log, **Open the log** shows what went wrong. Your callsign, your place and passwords are not
in it.
