title: Follow a satellite with the antenna
about: Connect a rotator, tell the app its ends, and let it track a pass.
short: Track with a rotator

**You need:** a rotator with one of the controllers in the [list](../radios.html#rotators), or one that Hamlib or PstRotator knows.

## 1. Connect it

1. Open **Listen** and switch on **Antenna** in the **View** menu. Press **Map and setup** in that part, then **Set up**.
2. Choose the type and the port or address, and the speed of the port.
3. For Hamlib, start its server first with the number of your controller, for example:

        rotctld -m 405 -r /dev/ttyUSB0

## 2. Tell the app how far it turns

Enter the left and right end, the lowest and highest elevation, and where it shall be parked. A rotator with an overlap turns to 450°, for example. The app never goes
beyond these ends, and uses the overlap and elevations above 90° to avoid a full turn in the middle of a pass.

## 3. Try it by hand

Open the page **Antenna**. Turn a few degrees to each side and look at the antenna: do the direction and the
cables fit? **Stop** ends every movement.

![The page Antenna](rotator)

## 4. Follow

Open **Satellites**, choose a satellite, press **Antenna** and switch on **Follow the satellite**. The antenna goes to where it rises three minutes before and stays on it until it sets.
It is off again after the next start of the app.
