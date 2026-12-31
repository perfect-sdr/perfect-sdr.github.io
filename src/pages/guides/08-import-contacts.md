title: Import and export contacts
about: Bring contacts in from a file, look whether all are there, and log together with WSJT-X or N1MM.

Contacts travel between programs as ADIF files, ending in `.adi`. Nearly every logbook and every online log can write one.
The app also reads ADX files and tables as CSV.

## 1. Make the file

In the other program look for Export and ADIF. Export all contacts, with as many fields as it offers.

## 2. Import

1. Open **Logbook**, press **More**, then **Files**, and choose **Import**.
2. Choose the file. The app shows what is in it. Nothing is saved yet.
3. Choose what happens to contacts that are there already. **Fill in what is missing** keeps what you have and adds only what is empty.
4. Press the button with the number of contacts. **Undo** takes all of it back.

You can import as often as you like, no contact comes in twice unless you choose **Add them again**. All fields are kept, also those the app
does not show, and are in the file again when you export.

## 3. Look whether everything is there

- Compare the number of contacts. **Statistics** counts them by year, band and mode.
- Contacts without callsign or date are left out. The app says how many before you import.
- If you had several callsigns, add them in Settings, Callsign and place. The logbook shows the contacts of the callsign in use; switch
  to all above the list.
- QSL and LoTW confirmations come along if they are in the file.

## 4. Fill the gaps

With a callbook set up under **More**, **Callbook**, **Look up** in the logbook finds name and place where they are missing. Then set up the
[online logs](lotw.html), so that new confirmations arrive by themselves.

## Export

**Export** in the logbook writes the contacts into an ADIF file, with every field.

## Log together with WSJT-X or N1MM

In the logbook open **More**, **Statistics**, then **Logbook tools**, and choose **Other programs**. Switch on **Contacts from other programs**. In WSJT-X, open Settings,
Reporting, and set UDP Server to `127.0.0.1` and the port to `2237`. From then on each contact you log there is here too.
