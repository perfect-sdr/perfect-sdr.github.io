title: Morse code, RTTY, PSK and APRS
about: Decoders for Morse code, more than 60 digital modes, packet radio and APRS, and sending text.
short: Morse, RTTY, PSK, APRS

![Morse code in the waterfall and its text below](digital)

## Digital modes

| Mode | |
|---|---|
| RTTY | 45, 50, 75 and 100 baud, with 170 Hz and wider shifts |
| PSK31, 63, 125, 250, 500 | BPSK and QPSK |
| Olivia, Contestia | 4 to 64 tones, for very weak signals |
| MFSK, DominoEX, THOR, MT63 | |
| Hell | Drawn as a picture |
| Packet radio (AX.25), APRS | 1200 and 9600 baud on VHF and UHF, 300 baud on shortwave |

Click a signal in the waterfall and the text appears below it. The click does not have to be exact: the decoder finds
the middle and follows it. **Whole band** reads all signals of the mode in the 40 kHz around the receiver at the same time.

## Morse code

In CW the app writes down what it hears, from 6 to 50 words per minute. It finds the speed by itself and copes with
uneven keying by hand. The newest letters are gray while they may still change.

## APRS

**Receive APRS** tunes to the APRS frequency of your region and shows who is where, with distance and direction from
your station, speed, weather and messages. With a radio that can transmit you can send messages, a status and your position.

## Sending text

**Write** opens a line below the text. Enter sends it in the chosen mode, or as Morse code while the receiver is in CW, and
you can go on typing meanwhile. Eight ready texts are on F1 to F8. They fill in your callsign, name, locator, the other station and the report. It is
sent by an SDR that can transmit, or by a transceiver. Without either, it goes into a recording.

[FT8 and FT4](ft8.html) and [SSTV](sstv.html) have screens of their own.
