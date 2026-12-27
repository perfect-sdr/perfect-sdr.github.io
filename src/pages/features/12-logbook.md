title: Logbook
about: Log while you listen, search every ADIF field, and exchange contacts with other programs.

![The logbook with a contact, its QSL card and the map](logbook)

## Logging

- Type a callsign and press Enter. Date, time, frequency and mode come from the receiver or the transceiver.
- The line understands more, such as `Q1ABC 57 59 Maria`: callsign, reports and name in one go.
- The log is also beside the waterfall, and clicking a DX spot fills in the callsign.
- Country, zones, distance and direction appear at once. Name and place come from [HamQTH or QRZ](awards.html#callbook).
- Contacts through a satellite are kept with both frequencies.
- FT8 contacts are logged by themselves.
- Several own callsigns, each with its locator, power and antenna.

## Contacts from other programs

WSJT-X, JTDX, JTAlert, MSHV and N1MM can send their contacts straight into this logbook. They are there the moment you log
them in the other program.

## Searching and changing

The search knows every field: `band:20m,40m date>=2026-05 -mode:cw is:confirmed`. All fields of ADIF 3.1.6 can be shown
and changed, and you can add fields of your own. A field can be changed in many contacts in one step, and that can be taken back.

![Statistics by band, mode, country, year and hour](statistics)

## Files

- Import and export as ADIF, with all fields, also those the app does not show. Contacts that are there already are left out.
- Files for POTA, SOTA and WWFF, Cabrillo for [contests](contests.html), and ADIF as XML
- Backups, also by themselves every day
- Labels for QSL cards, in the order of a bureau

Every contact is on the disk before the fields are empty again. The files are open and
[described](https://github.com/perfect-sdr/perfect-sdr/blob/main/docs/storage.md).

More: [Online logs](online-logs.html), [Awards](awards.html), [QSL cards](qsl-cards.html), [Sync between devices](sync.html).
Step by step: [Import and export contacts](../guides/import-contacts.html).
