title: Remote station
about: Leave the radio at the antenna and use it from anywhere, encrypted and without opening a port.

A program without a window, `perfect-sdr-station`, runs beside the radio, for example on a Raspberry Pi. It comes with the downloads for computers. The app on a computer,
tablet or phone tunes the radio and gets sound and waterfall. If the app itself already runs beside the radio, the
switch **Share this radio** does the same.

All of it is on one page in the settings, **Remote access**: your stations, the ways from outside with their steps, and the switch that
makes this computer a station.

![The page Remote access: stations and the ways from outside](remote)

- Works with SDRs on USB, with network radios, and with a transceiver and its sound card
- Encrypted, with a password that is never sent
- 15 kB in a second are enough, so it works in a mobile network
- Voice, Morse code, FT8 and other digital modes can be sent, once somebody at the station has allowed that by hand. The power goes
  off by itself when the connection breaks

## From outside

| Way | What it needs |
|---|---|
| Tailscale, built in | A free account of your own. No other app, no open port, no change to the router |
| Headscale | A server of your own, entered in the app and at the station |
| NetBird, WireGuard, ZeroTier | Their own app on both sides |
| An open port | A change in the router |

Perfect SDR runs no server for this and sees nothing of it.

Step by step: [Use your radio from anywhere](../guides/remote-station.html).
