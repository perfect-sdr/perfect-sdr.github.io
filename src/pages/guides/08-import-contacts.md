title: Import and export contacts
about: Bring contacts in from an ADIF file, look whether all are there, and log together with WSJT-X or N1MM.

Contacts travel between programs as ADIF files, ending in `.adi`. Nearly every logbook and every online log can write one.

## 1. Make the file

In the other program look for Export and ADIF. Export all contacts, with as many fields as it offers.

## 2. Import

1. Open **Logbook**, then **More**, and choose **Import ADIF file**. On a phone it is **Import contacts**.
2. Choose the file. The app says how many contacts came in and how many were there already.

![The logbook](logbook)

You can import as often as you like: contacts that are there already are left out. All fields are kept, also those the app
does not show, and are in the file again when you export.

## 3. Look whether everything is there

- Compare the number of contacts. **Statistics** counts them by year, band and mode.
- Contacts without callsign or date are left out, and the app says how many.
- If you had several callsigns, add them in Settings, Callsign and place. The logbook shows the contacts of the callsign in use; switch
  to all above the list.
- QSL and LoTW confirmations come along if they are in the file.

## 4. Fill the gaps

With a callbook set up in Settings, Callbook and countries, **Complete the logbook** looks up name and place where they are missing. Then set up the
[online logs](lotw.html), so that new confirmations arrive by themselves.

## Export

**Export ADIF file**, also under **More**, writes all contacts of the list into an ADIF file, with every field.

## Log together with WSJT-X or N1MM

Open **Statistics, contests, files** in the logbook and choose **Other programs**. Switch on **Contacts from other programs**. In WSJT-X, open Settings,
Reporting, and set UDP Server to `127.0.0.1` and the port to `2237`. From then on each contact you log there is here too.
