title: Remote station
about: Leave the radio at the antenna and use it from anywhere, encrypted and without opening a port.

A program without a window, `perfect-sdr-station`, runs beside the radio, for example on a Raspberry Pi. It comes with the downloads for computers. The app on a computer,
tablet or phone tunes the radio and gets sound and waterfall. If the app itself already runs beside the radio, the
switch **Share this radio** does the same.

## My stations

![A station: its state, its receiver, and the public page](stations)

**My stations** shows each station as a card. Stations in your network, and in your Tailscale or NetBird, appear by themselves. For a new one, press **Add a station** and say which computer is
beside the radio and how the radio is connected. The app shows the steps, with the line to copy.

Press a station to open it. Of your own station you see:

- **Overview**: how well the line carries, updates and starting it again
- **Receivers**: everything plugged in there. Switch on what the station uses, and leave out what another program needs
- **People**: who may use it, each with a code of their own, and what they may do
- **[Public page](public-page.html)**: whether it is on and who listens
- **Journal**: what the station has written down
- **Recordings**: what it records by itself

The switch that makes this computer a station is in Settings, **Remote access**. That page also has the ways from outside with their steps.

## What it can do

- Works with SDRs on USB, with network radios, and with a transceiver and its sound card
- Encrypted, with a password that is never sent
- 15 kB in a second are enough, so it works in a mobile network
- Voice, Morse code, FT8 and other digital modes can be sent, once somebody at the station has allowed that by hand. The power goes
  off by itself when the connection breaks

## A transceiver at the station

The [Transceiver screen](transceiver.html) shows it like one beside the computer: buttons, sliders, meters, the second frequency, split, commands and
macros. Whoever moves the band of the radio also uses its controls, and the others see them.

Below the name of a station stands how long the way there and back takes, and how much goes through it in a second. The copy button beside a
station gives its address and password for another device of yours.

## Several people and radios

- Up to 16 devices use a radio at the same time, each with its own frequency and mode inside the band the radio receives. One of them moves the
  band, and another one can take that over.
- A station serves all its radios at once, also those plugged in later.
- Under **People**, the owner lets others in, and chooses who may move the band, use the recordings and transmit.

## Recording at the station

Under **Recordings** choose the station instead of this device. It then records by itself, also while no app is connected:

- **Record what I hear** goes on until you stop it, also after you close the app.
- **Plan a recording** repeats it daily or weekly, with several frequencies at once.
- **Satellites** records each pass of the ones you choose and follows their Doppler shift.
- **Only when somebody talks** leaves out silence.

Going back in time, scanning and measuring work at the station too.

Play the files from the app or download them. You choose the disk and how much space they may take.

## For everybody

A station can also have a [page for everybody](public-page.html), where people listen in the browser.

## Looking after it

`perfect-sdr-station --install` lets it start with the computer, on Linux, macOS and Windows. The owner updates it and starts it again from the app.
Plug a screen into the computer, and the app opens there by itself.

## From outside

| Way | What it needs |
|---|---|
| Tailscale, built in | A free account of your own. No other app, no open port, no change to the router |
| Headscale | A server of your own, entered in the app and at the station |
| NetBird, WireGuard, ZeroTier | Their own app on both sides |
| An open port | A change in the router |

Perfect SDR runs no server for this and sees nothing of it.

Step by step: [Use your radio from anywhere](../guides/remote-station.html).
