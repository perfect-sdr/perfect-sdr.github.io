title: Use your radio from anywhere
about: Listen with the phone on the road to the radio at home, without opening a port.

**You need:** a computer that stays on beside the radio, such as a Raspberry Pi 4 or 5 with a 64-bit system, and a free account at
[Tailscale](https://tailscale.com). At home, in the same network, you do not need the account.

## The quick way: the app is already running beside the radio

1. There, choose the receiver of the radio, open Settings, Remote access and switch on **Share this radio**. The page shows a password.
2. Switch on **Tailscale** on the same page and sign in.
3. On the phone, open Settings, Remote access, choose **Tailscale** and sign in with the same account.
4. Open **Stations**, choose the station in the list and type the password once.

![This computer as a station, at the bottom of the page Remote access](remote-share)

In the app the radio then has ", remote" behind its name.

The computer must not go to sleep.

## Without Tailscale

The page **Remote access** shows the steps for each way. At home, or with one of these, type the address of the station and its password under **Stations**.

- **NetBird**: install its app on both sides and sign in with the same account. The address is the one NetBird shows for the computer beside the radio.
- **Own server**: a Headscale server that belongs to you. Type its address in the app and at the station.
- **Open port**: forward a TCP port of the router to port 7388 of the computer beside the radio.

## On a Raspberry Pi without a screen

The app guides you too: **Stations**, **Add a station** shows these steps for your computer, with the line to copy.

![Add a station: which computer, how the radio is connected, and what to do there](stations)

1. Load the file ending in `linux-aarch64.deb` from the [downloads](../#download) and install it:

        sudo apt install ./perfect-sdr-*-linux-aarch64.deb

2. Plug in the stick and set up the station. From then on it starts with the computer:

        sudo perfect-sdr-station --install --tailscale

3. Write down the password it shows. For Tailscale, open the page that stands in `journalctl -u perfect-sdr-station` and sign in.
4. Go on with step 3 above, on the phone.

If you plug a screen into the Raspberry Pi, the app opens there. How to use a transceiver is in the
[description of the remote station](https://github.com/perfect-sdr/perfect-sdr/blob/main/docs/remote-station.md).

## Let others use it

1. In **Stations**, choose your station and then **People**.
2. Type a name and press **Add**. The person gets a code and types it where the app asks for the password.
3. Choose what they may do: move the band, use the recordings, transmit.

## How much data

Under **Remote station data**, Low takes about 15 kB per second, which is 54 MB in an hour. Normal takes about 40 kB and
High up to 300 kB.

## Sending

Somebody has to allow it at the station by hand, after each start: the switch **Other devices may transmit**, or
`perfect-sdr-station --transmitting on`. Then switch on **Send on the air** in the app. The power goes off by itself when the connection
breaks. Look up what your license says about stations nobody sits at.
