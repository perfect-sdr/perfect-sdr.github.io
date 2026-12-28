title: Morse code, RTTY, PSK and APRS
about: Decoders for Morse code, more than 60 digital modes, packet radio and APRS, and sending text.
short: Morse, RTTY, PSK, APRS

![Digital: five PSK31 signals, the text of one of them, and the contact at the right](digital)

The **Digital** screen reads and answers stations that send text as tones. Choose a mode at the left, one of its usual frequencies at the top, and
click a signal in the waterfall. The click does not have to be exact: the decoder finds the middle and follows it.

| Modes | |
|---|---|
| Morse code | 6 to 50 words per minute, also all signals of a band at once |
| RTTY | 45, 50, 75 and 100 baud, with 170 Hz and wider shifts |
| PSK31, 63, 125, 250, 500 | BPSK and QPSK |
| Olivia, Contestia, RTTYM | 4 to 64 tones, for very weak signals |
| MFSK, DominoEX, THOR, Throb, MT63, FSQ | MFSK16, 32 and 64 also with pictures between the text |
| Hell | Drawn as a picture |
| Packet radio (AX.25), APRS | 1200 and 9600 baud on VHF and UHF, 300 baud on shortwave |

## Reading

- **Read the whole band** reads all signals of the mode in the 40 kHz around the receiver at the same time. The callsigns stand beside the
  signals, with what a contact would bring.
- Tabs read several modes at once, each with up to three stations.
- **Read again** goes through the last minute once more, for what you missed.
- **RSID** tells the mode of a station and offers to switch to it.
- The sound card of a transceiver can be the receiver, so an SDR is not needed.

## Making contacts

- Click a word of the text, and it goes into the contact as callsign, name, place, locator or report.
- The app says at once whether the station would be a new country, band or mode, and how far away it is.
- **Macros** are ready texts on buttons and on F1 to F12. They fill in callsigns, name, report and time, and can log the contact or call again after
  some seconds.
- **History** lists the stations heard. **Alarms** ring for words, callsigns or new countries.

Text is sent by an SDR that can transmit, or by a [transceiver](transceiver.html). You can go on typing meanwhile. Without either, it goes into a recording.

## Morse code

On the Listen screen the app writes down the Morse code it hears while the receiver is in CW. It finds the speed by itself and copes with
uneven keying by hand. The newest letters are gray while they may still change.

## APRS

**Receive APRS** tunes to the APRS frequency of your region and shows who is where, with distance and direction from
your station, speed, weather and messages. With a radio that can transmit you can send messages, a status and your position.
Step by step: [Receive APRS](../guides/aprs.html).

[FT8 and FT4](ft8.html) and [SSTV](sstv.html) have screens of their own.
