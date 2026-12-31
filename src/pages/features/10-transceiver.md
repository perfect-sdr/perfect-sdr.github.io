title: Transceiver control
about: Control Icom, Kenwood, Yaesu, Elecraft, Xiegu and other radios over USB, serial or the network.

![Transceiver: one card for each of your radios](transceiver-radios)

The screen begins with your radios. **Add a radio** asks three things: which radio it is, how it reaches the computer, and where the cable is.
Press a radio to open it. Its page has **Operate**, **Macros**, **Tools** and **Menu of the radio**, and **Set up** at the upper right.

More than {count} models work with nothing but a cable; the [list of radios](../radios.html#transceivers) names them. A **made-up radio** is there to
try everything without one.

## Operate

![Operate with an IC-7300: frequency, meters, tuning bars, modes and bands](transceiver)

- Every digit of the frequency turns with the mouse wheel. Two fine bars, and a bar for each band
- Meters for signal, power, SWR, ALC, compression, voltage and current, with their peak
- A button, list or slider for everything your model can do: split, RIT and XIT, filter, AGC, noise reduction, notch, preamplifier, antenna tuner, VOX,
  Morse keyer and more
- **Change this page** arranges them and makes buttons of your own, for each model separately
- **Menu of the radio** changes the settings in the radio's own menu, by name for the IC-7300, FT-991A, FTDX10 and TS-590SG, by number for many others

## Macros

![Macros, and the command tester](transceiver-macros)

A macro does several things with one press, one step in each line: a mode, a frequency, any control, a command from the manual, a pause or
Morse code. A snapshot keeps how the whole radio is set. The command tester shows every byte that goes to the radio and comes back.

## Tools

![Tools: tuning, voice messages, a sweep of the 20 m band and the search](transceiver-tools)

Everything that transmits needs **Allow transmitting**.

- **Tune**: a weak carrier for an amplifier or an antenna tuner, with power and SWR beside it. It ends by itself
- **Sweep and search**: the radio steps through a band and draws a picture of it with its S meter, or stops where it hears a signal. This works
  without an SDR
- **Voice messages**: 12 of them, from the microphone or a WAV file, repeated until somebody answers
- **D-STAR**: callsigns, repeaters, the message, and who was heard, for the Icoms that have it
- Antenna tuners of Elecraft and LDG, amplifiers of Elecraft and SPE, and the Antenna Genius follow the band of the radio
- An SDR at the IF output shows the band around the radio, and tuning one tunes the other
- **Radio files**: write a file for a radio that is missing, and try each line with the radio

## Own keys and tuning knobs

![Settings, Keyboard: every key can be changed](keyboard)

- Settings, **Keyboard** lists every key. Any function, a macro, a digit of the frequency or push to talk can have a key of its own. The list
  can be saved as a file and brought to another computer
- The mouse wheel tunes by a step for each kind of mode: with Shift twice as far, with Ctrl five times
- Settings, **Knobs and pads** uses a Griffin PowerMate, Contour ShuttleXpress or ShuttlePro, FlexControl, or any MIDI controller. Press
  **Learn**, turn or press something on it, and choose what it does. On Linux a wheel on USB needs a rule first, see the
  [README](https://github.com/perfect-sdr/perfect-sdr#own-keys-mouse-wheel-and-tuning-knobs)

## Several radios

The first page keeps as many radios as you like, and several can be connected at the same time. One can lead and the others follow, with a
distance between them for a transverter.

## Other programs

Under **Set up**, **Other programs**, WSJT-X, a logger and others use the radio through the app, several at the same time, so nobody fights over the port. The app
speaks as Hamlib's `rigctld`, as Ham Radio Deluxe or as a Kenwood, and in lines of JSON for scripts. All of it is off at first.

## Together with an SDR

**Follow transceiver** keeps the radio and the receiver in the app on the same frequency. Turn the knob and the app
goes along, click in the waterfall and the radio does, or both.

**Spectrum of the transceiver** takes over the spectrum that newer Icoms and Kenwoods draw on their own screen, and shows it as a
waterfall in the app, without an SDR.

## Ways to connect

- USB or serial cable, with no other program
- Network: radios with a network port of their own, and every serial port that is offered on the network, for example by `ser2net`
- Icom network: IC-705, IC-7610, IC-9700, IC-905 and others with network control
- Hamlib's `rigctld`, flrig, and OmniRig on Windows
- A [remote station](remote.html) that has the radio
- (tr)uSDX with firmware 2.00u or newer: commands and sound over its one USB cable, without a sound card

Step by step: [Connect a transceiver](../guides/transceiver.html). See also [Bands and memories](bands.html).
