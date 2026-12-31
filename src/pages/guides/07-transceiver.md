title: Connect a transceiver
about: Control an Icom, Kenwood, Yaesu, Elecraft or Xiegu, and use it together with an SDR.

**You need:** the USB or serial cable of the radio, or a radio with a network port. The models are in the
[list](../radios.html#transceivers).

## 1. Prepare the radio

- Plug in the USB cable. On Windows most radios need a driver of the maker first, for their USB serial port.
- Look in the menu of the radio for the speed of the port (CI-V baud rate at Icom, CAT RATE at Yaesu). Remember it.
- On Linux your user has to be in the group for serial ports: `sudo usermod -aG dialout $USER`, on Arch `uucp`. Then sign in again.

## 2. Set it up in the app

![Add a radio: which radio it is, how it reaches the computer, and where the cable is](transceiver-settings)

1. Open **Transceiver** and press **Add a radio**.
2. Type the model. If yours is not there, choose the most similar one of the same maker.
3. Choose the way: USB or serial cable, the network, Icom network, Hamlib or flrig.
   Then choose the port. Radios with two ports use the first one for control in most cases.
4. Leave the speed as it is, or set it as in the menu of the radio.
5. Press **Connect**. The frequency of the radio appears under **Operate**. Below the model stands what to set in the radio's own menu.

Connecting never changes what the radio is tuned to.

## 3. Use it

The page of the radio has everything your model can do. **Follow transceiver** ties the radio and the receiver in the app together, in
one direction or in both. The logbook then has the right frequency and mode without typing.

## 4. Send with it

1. Under **Set up**, **Sound**, choose the sound card of the radio as the one that leads to it. It is often called USB Audio
   CODEC.
2. Switch on **Allow transmitting**. It is off after every start.
3. Start with little power. Set the level so that the ALC hardly moves.

## If it does not connect

| What you see | What to do |
|---|---|
| The port is not in the list | The driver is missing, or the cable only charges |
| The port is there, but no answer | Another program has it, such as WSJT-X. Or speed or model is wrong |
| It answers and stops again | Switch off the energy saving of the USB port, or use another cable. Strong signals from your antenna can also break USB |
| Icom does not answer | Is the CI-V address in its menu a different one than usual? Enter it |

To use the radio from WSJT-X or a logger at the same time, open **Set up**, **Other programs**, and switch on **Hamlib (rigctld)**. In the other program choose the rig
Hamlib NET rigctl.
