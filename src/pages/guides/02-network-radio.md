title: Put the stick beside the antenna
about: Run an RTL-SDR on a Raspberry Pi and listen on the computer, the tablet or the phone.

**You need:** a Raspberry Pi or another small computer with Linux, an RTL-SDR stick, and a network. Android, iPad and iPhone
always need a radio on the network.

There are two ways. `rtl_tcp` sends the whole signal, so you have everything the app can do, but it needs a fast network
at home. The [remote station](remote-station.html) needs little data and works from outside. This guide is about `rtl_tcp`.

## 1. On the Raspberry Pi

```bash
sudo apt install rtl-sdr
rtl_tcp -a 0.0.0.0
```

It says `listening...` and waits. `rtl_tcp` has no password, so use it only in your own network.

## 2. In the app

1. Click the receiver at the top of the Listen screen and choose **Add radio**.
2. Type the name or address of the Raspberry Pi with the port, such as `raspberrypi.local:1234` or `192.168.1.20:1234`.
3. Press **Connect**.

The app receives 2.4 MHz at once if the network carries it, about 5 MB per second, and less by itself if not. A cable is better
than Wi-Fi.

## 3. Start it with the Raspberry Pi

Write this into `/etc/systemd/system/rtl_tcp.service`:

```ini
[Unit]
Description=RTL-SDR on the network
After=network-online.target

[Service]
ExecStart=/usr/bin/rtl_tcp -a 0.0.0.0
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable --now rtl_tcp
```

## If it does not work

- `rtl_tcp` serves one program at a time. Close the others.
- `usb_claim_interface error` means that something else on the Raspberry Pi uses the stick.
- On a Mac, iPhone or iPad, allow the app to find devices in the local network when it asks.

No stick at all? **Public radios**, beside **Add radio**, lists radios that people share on the internet, also by [what you want to hear](../radios.html#public-radios).
