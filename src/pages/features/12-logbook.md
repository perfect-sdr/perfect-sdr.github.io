title: Logbook
about: A table with any field you like, everything about a station at a glance, and exchange with other programs.

![The logbook: the table, and below it what is known about the station](logbook)

The Logbook opens with your contacts. The bar at the top has **Card designs**, **Look up**, **Tools** and **More**. Under **More** are
**Statistics**, **Online logs**, **Callbook**, **Files** and **Contest**; each opens as a page with a way back.

## Logging

- Type a callsign and press Enter. Date, time, frequency and mode come from the receiver or the transceiver.
- The line understands more, such as `Q1ABC 57 59 Maria`: callsign, reports and name in one go.
- The log is also beside the waterfall, and clicking a DX spot fills in the callsign.
- Name and place come from [HamQTH or QRZ](awards.html#callbook).
- Contacts through a satellite are kept with both frequencies.
- FT8 contacts are logged by themselves.
- Several own callsigns, each with its locator, power and antenna.
- **Several logbooks**, such as one for a club or an expedition.
- Under **New contacts** you choose what every contact gets by itself: country and zones, your radio and antenna, or solar flux and
  K index of the moment.

## The table

- **Columns** puts any field into the table: all of ADIF 3.1.6, and fields of your own. A press on a head sorts by it. Arrangements can be
  kept under a name.
- **View** shows contacts that belong together, such as the last 30 days, without a card, or not at LoTW. Save your own views too.
- The right mouse button opens a menu for a contact. Shift and Ctrl choose several.

## About the station

Choose a contact, and below the table stand:

- The bands and modes you have worked or confirmed with this station, and with its country
- Earlier contacts with it
- Cards and online logs: what was sent, and what came back
- All fields, the QSL card, and the way on the map

Computers and tablets show all of this on the same screen. On a phone it is on the page of the contact.

## Searching and changing

The search knows every field: `band:20m,40m date>=2026-05 -mode:cw is:confirmed`. `OR` between two parts takes either of them.
**Change several** changes a field in many contacts in one step, fills in country, zones or distance, and marks cards as sent.
**Undo** takes it back.
The map of the contacts can be saved for Google Earth and other maps (KML, GeoJSON).

## Statistics

![Analytics: totals, the map of the contacts, and when you were on the air](statistics)

**More**, **Statistics** counts the contacts in the list, for a day, a week, a month, a year or any range.

- **Analytics**: contacts, callsigns, countries, grid squares, the longest contact, the best band and mode, and a calendar of your activity.
  Press a bar or a day to see its contacts.
- **My radio recap** makes a picture of your numbers to share, as **Aurora** or **Topographic**, upright or square. **Save PNG** writes it into your
  pictures folder, **Copy image** puts it on the clipboard. Names and callsigns of others stay out of it.
- In an empty logbook, **Sample data** shows both with made-up contacts.

![My radio recap](recap)

## Files

**More**, **Files** has three pages: **Export**, **Import** and **Backup**.

- Reads ADIF, ADX and tables (CSV). Before anything is saved, the app shows what is in the file and what is new.
- For contacts that are there already you choose: fill in what is missing, leave them out, take those of the file, or add them again.
- Writes ADIF, ADIF as XML and tables, always with all fields, files for POTA, SOTA and WWFF, and Cabrillo for [contests](contests.html)
- Backups, also by themselves every day
- Labels for QSL cards, in the order of a bureau

Every contact is on the disk before the fields are empty again. The files are open and
[described](https://github.com/perfect-sdr/perfect-sdr/blob/main/docs/storage.md).

## Together with other programs

WSJT-X, JTDX, JTAlert, MSHV and N1MM can send their contacts straight into this logbook. They are there the moment you log
them in the other program. The other way round, contacts you log here can go on to other programs, as messages like those of N1MM or as ADIF.

More: [Online logs](online-logs.html), [Awards](awards.html), [QSL cards](qsl-cards.html), [Sync between devices](sync.html).
Step by step: [Import and export contacts](../guides/import-contacts.html).
