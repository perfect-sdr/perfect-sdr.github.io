title: Transceiver control
about: Control Icom, Kenwood, Yaesu, Elecraft, Xiegu and other radios over USB, serial or the network.

![The transceiver panel with frequency, meters and controls](transceiver)

More than {count} models work with nothing but a cable; the [list of radios](../radios.html#transceivers) names them.

## What it controls

- Both frequencies, mode, split, RIT and XIT
- Meters for signal, power, SWR and ALC
- Volume, RF gain, squelch, power, microphone, filter, AGC, noise reduction, blanker, notch, preamplifier and attenuator
- Antenna tuner, VOX, compressor and the Morse keyer
- Commands from the manual of the radio, kept as macros

The app shows what your model has, and leaves out the rest.

## Together with an SDR

**Follow transceiver** keeps the radio and the receiver in the app on the same frequency. Turn the knob and the app
goes along, click in the waterfall and the radio does, or both.

**Spectrum of the transceiver** takes over the spectrum that newer Icoms and the Kenwood TS-890S draw on their own screen, and shows it as a
waterfall in the app, without an SDR.

## Ways to connect

- USB or serial cable, with no other program
- Network: radios with a network port of their own, and every serial port that is offered on the network, for example by `ser2net`
- Icom network: IC-705, IC-7610, IC-9700, IC-905 and others with network control
- Hamlib's `rigctld`, flrig, and OmniRig on Windows

Step by step: [Connect a transceiver](../guides/transceiver.html).
