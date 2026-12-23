# Metal Detector

## Purpose and Main Data

The Metal Detector checks every wrapped pack that leaves the wrapping machines. Packs travel on a short belt through a balanced-coil search head. A metal particle unbalances the coil field, and the controller fires a reject flap that pushes the pack into a locked reject bin. The machine stops metal from reaching cartons and pallets.

Main data:
- Aperture: 350 mm wide by 150 mm high
- Belt length: 1,600 mm, belt width 300 mm
- Belt speed: 40 m/min
- Supply: 230 V single phase, 50 Hz, 0.75 kW
- Belt drive: 0.37 kW gear motor
- Operating frequency: 300 kHz
- Ambient range: 5 °C to 40 °C

The search head has a metal-free zone. Keep all loose metal at least 1.5 times the aperture height away from both faces of the head. This includes tools, brackets and cable trays.

## Starting the Detector

Before starting, make sure the reject bin is empty, closed and locked, and that the reject flap moves freely by hand. Make sure no tools or parts lie on the belt or near the head.

Start in this order:
1. Turn the main isolator to ON.
2. Open the air supply valve to the reject flap and read the regulator gauge.
3. Wait 15 minutes for the search head to settle at its working temperature. Do not run product during this time.
4. Press the green belt start button.
5. Pass the three test wands through the centre of the aperture, one after another.
6. Confirm that each wand is rejected into the bin.

If any wand passes without rejection, do not release the line. Report the result and go to the faults section. The controller records the start time and the wand results in its event log.

## Stopping and Making Safe

For a normal stop, let the last pack clear the head and the reject flap, then press the red belt stop button. The detector keeps its settings when the belt stops.

To make the machine safe for work:
1. Press the emergency stop on the infeed side.
2. Turn the main isolator to OFF and fit a personal padlock.
3. Close the air supply valve and lock it.
4. Press the dump valve and wait until the regulator gauge reads 0 bar.
5. Move the reject flap by hand to prove that no air is left.

The search head holds no stored charge, but the controller cabinet holds a capacitor bank. Wait 5 minutes after isolation before you open the cabinet. Never weld within 2 m of the search head, even with power off. Weld current can damage the coil windings.

## Daily Checks

Do these checks at the start of each shift and record them on the shift sheet:
- Run the three test wands as described under starting.
- Check that the reject bin lock works and the bin is not more than half full.
- Check the belt for cuts, frayed edges and correct tracking. The belt edge must stay at least 10 mm from the side frame.
- Listen to the reject flap. It must strike cleanly with no hiss of leaking air.
- Check the water trap on the air filter and drain it if water shows.
- Look at the search head liner for cracks or chips.

During production, repeat the wand test every 60 minutes and after every product change. Any failed test means all packs since the last good test must be held and checked again.

## Weekly and Monthly Care

Weekly:
- Check belt tension by pressing the belt at mid-span between rollers. Deflection must be 8 mm under a 20 N load.
- Inspect the reject flap pad for wear and tears.
- Check all earth straps on the frame for tight fit and clean contact.
- Blow dust out of the cabinet cooling grille with dry air.

Monthly:
- Check the drive roller lagging for glazing or loose patches.
- Tighten the search head mounting bolts to 25 Nm. Use only the stainless bolts supplied with the head.
- Check the photo-eye lens and its bracket alignment.
- Check the flap cylinder rod seal for oil or air leaks.
- Download the event log and keep it with the shift sheets.

Every 12 months a full sensitivity verification must be made with certified test pieces. The result decides whether the head can stay in service.

## Lubrication

The detector needs little lubrication. Use only food-grade lubricants, because packs pass close to all moving parts.

- Belt drive gearbox: food-grade synthetic gear oil, ISO VG 220. Fill amount is 0.35 L. Change the oil every 10,000 running hours.
- Roller bearings: food-grade grease, NLGI grade 2. Give 2 strokes from the hand gun every 500 running hours. Wipe off any grease that comes out of the seals.
- Reject flap pivot: 1 drop of food-grade light oil every week.

Do not oil the reject cylinder. It is pre-lubricated for life and runs on dry air. Oil in the air line will swell the seals and slow the flap.

Never put grease or oil on the belt, the search head liner or the photo-eye lens. If lubricant reaches the belt, clean it at once as described under cleaning.

## Settings and Limits

The detector must reject test spheres of these sizes, passed through the centre of the aperture:
- Ferrous: 1.5 mm
- Non-ferrous: 2.0 mm
- Stainless steel: 2.5 mm

Air and flap settings:
- Regulator pressure: 5.5 bar. The pressure switch trips below 4.5 bar.
- Reject delay from photo-eye to flap: 180 ms.
- Flap dwell time: 250 ms.

Product effect from moist biscuits or foil film can cause false rejects. Run the automatic learn function with 10 good packs after each product change. Each product has its own stored setting, and the controller holds up to 50 products.

Mechanics must not change sensitivity values. Only the quality supervisor password allows changes to sensitivity. The reject delay and dwell time may be adjusted by mechanics within 20 ms of the set value.

## Wear Parts

Replace these parts when worn, or at the stated interval:
- Conveyor belt, blue polyurethane, plain finish: MD-BLT-300. Replace on cuts deeper than 1 mm.
- Drive roller with lagging: MD-RLR-D60. Replace when lagging is glazed or loose.
- Idler roller: MD-RLR-I60.
- Roller bearing, sealed: MD-BRG-6204.
- Reject flap pad, food-grade rubber: MD-PAD-120. Replace every 6 months.
- Reject cylinder, 32 mm bore: MD-CYL-32.
- Solenoid valve, 24 V DC: MD-SOL-24.
- Search head liner, plastic: MD-LNR-350.
- Photo-eye with reflector: MD-PEY-01.

When you fit a new belt, tension it to 0.5 % stretch. Mark two lines 1,000 mm apart on the slack belt, then tension until they are 1,005 mm apart. Run the belt for 10 minutes and check tracking before you start production.

## Faults and Repairs

**Alarm E12: test wand not rejected.** The cause is often a dirty or drifted setting after a product change. Run the learn function again. If the fault stays, check for new metal near the head, such as a bracket or a tool left on the frame. Remove it and test again.

**Alarm E21: low air pressure.** The cause is a closed valve, a blocked filter or a leaking hose. Check the supply valve, replace the filter element and test the hoses with soapy water. Restore the set pressure before restart.

**Alarm E34: frequent false rejects.** Loose earth straps or vibration from the wrapper frame often cause this. Tighten the earth straps, check that the head mounting rubbers are not cracked and run the learn function.

**Alarm E40: reject not confirmed.** The flap sensor did not see the flap move. Check the solenoid valve coil, the sensor gap of 2 mm and the cylinder for sticking.

## Cleaning

Clean the detector at the end of each production day, after isolation as described under stopping. The search head and cabinet are rated IP66 and can take low-pressure washing. Do not use high-pressure jets on the head seals or cable glands.

Steps:
1. Empty the reject bin and remove the packs to the hold area.
2. Brush crumbs from the belt, the liner and the frame.
3. Lift the belt off using the quick-release tension lever.
4. Wash the belt and liner with warm water at no more than 50 °C and a mild alkaline detergent.
5. Rinse with clean water and wipe dry with lint-free cloths.
6. Clean the photo-eye lens and reflector with a soft dry cloth.

Never use metal scrapers or steel wool. Metal fragments left on the liner cause false rejects. Let all parts dry fully before you fit the belt and run the wand test.

## Spare Parts and Storage

Keep these items in the stores at all times:
- 1 conveyor belt
- 2 reject flap pads
- 1 solenoid valve
- 2 roller bearings
- 1 photo-eye
- 1 set of test wands

Store belts flat or loosely rolled on a core of at least 100 mm diameter. Do not fold them. Keep belts and rubber parts away from sunlight and ozone sources such as motors.

Store all spares at 10 °C to 30 °C, in a dry place. Keep electronic parts in their antistatic bags until fitting.

Test wands must be kept in their locked case. Each wand carries its own serial number. Check the case against its list each week, because a lost wand is a metal risk in the product area.
