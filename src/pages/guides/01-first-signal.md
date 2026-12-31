title: Your first signal
about: Install the app, plug in an RTL-SDR stick and hear a station. About 15 minutes.

**You need:** a computer with Windows, macOS or Linux, an RTL-SDR stick, and any antenna.

## 1. Prepare the stick

**Windows.** The stick needs the WinUSB driver.

1. Plug in the stick. If Windows installs a TV driver, let it finish.
2. Load [Zadig](https://zadig.akeo.ie) and start it.
3. Choose Options, List All Devices.
4. Choose `Bulk-In, Interface (Interface 0)` in the list. Some sticks are called `RTL2838UHIDIR`. Be careful to choose the stick and not
   your keyboard or mouse.
5. Choose WinUSB at the right of the arrow and press Replace Driver or Install Driver.

**Linux.** Install the package `rtl-sdr`, which gives your user access to the stick. The `.deb` and `.rpm` of Perfect SDR
usually bring it along. Unplug the stick once and plug it in again.

**macOS.** Nothing to do.

## 2. Install the app

[Download](../#download) the file for your system.

- **Windows:** unpack the zip and start `perfect-sdr.exe`. Windows warns because the program is not signed: choose More info, Run
  anyway.
- **macOS:** unpack it, move it into Applications and open it. macOS blocks it the first time. Click Done, open System Settings,
  Privacy & Security, and click Open Anyway.
- **Debian, Ubuntu, Raspberry Pi OS:** `sudo apt install ./perfect-sdr-*.deb`
- **Fedora:** `sudo dnf install ./perfect-sdr-*.rpm`

## 3. Go through the setup

![The first page of the setup](welcome)

1. **Your station:** callsign, name and grid locator. Leave the callsign empty if you have none.
2. **Modules:** what you want in the menu. Everything can be changed later.
3. **Radio:** the stick appears by itself. Choose it.

## 4. Listen

1. Click the button **FM** under Services, or type `100` and press Enter.
2. A broadcast station is a wide, bright stripe. Click its middle.
3. No sound? Turn up the volume under the frequency, and look whether the loudspeaker beside it is crossed out.

Then try something narrower: **2 m** or **70 cm** for the ham bands. Speech on a repeater is in NFM. The mode is set by
the button and can be changed under **Mode**.

## If it does not work

| What you see | What to do |
|---|---|
| The stick does not appear | Another program has it. Close SDR#, SDR++ or `rtl_tcp`. On Windows, do step 1 again, also after using another USB socket |
| Only noise, no stations | Is the antenna plugged in? Set **RF gain** higher, or to Auto |
| Stripes everywhere that move together | Too much gain. Set **RF gain** lower |
| Every station is a little beside its frequency | Cheap sticks are. Type a frequency you know in Settings, Radios and correction, and press **Calibrate** |

Next: [Hear the ISS](iss.html), or [read FT8](ft8.html).
