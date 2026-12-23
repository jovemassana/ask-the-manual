# Pallet Wrapper

## Purpose and Main Data

The Pallet Wrapper wraps finished pallets of biscuit cartons from Conveyor 4 in stretch film. A turntable rotates the pallet while a powered pre-stretch carriage travels up and down the mast and lays film in overlapping bands. A photocell on the carriage finds the top of the load.

Main data:

- Turntable diameter: 1,650 mm
- Maximum load mass: 2,000 kg
- Maximum pallet footprint: 1,200 mm x 1,000 mm
- Maximum wrapping height: 2,400 mm
- Supply: 400 V, 3 phase, 50 Hz, 16 A fuse
- Installed power: 3.2 kW
- Film: 500 mm wide, 17 µm to 23 µm thick, on a 76 mm core, roll mass up to 18 kg

With the standard program, the machine wraps one pallet in about 90 s.

## Starting the Wrapper

Before switching on, check that the turntable is clear and that nobody is inside the marked floor zone, which extends 1 m around the machine. Turn the main isolator to ON and wait for the panel to finish its self-test, which takes about 15 s. Reset the emergency stop circuit with the blue reset button.

Then:

1. Press HOME. The turntable turns to its start position and the carriage drops to the bottom limit.
2. Check that the panel shows READY and no alarm code.
3. Pull the film tail out of the carriage and tie it into the pallet slot or tuck it under the bottom carton.
4. Select the program number for the pallet type.
5. Press START.

If the turntable does not reach home within 30 s, the panel shows alarm E04. The fault section describes how to clear it.

## Stopping and Making Safe

For a normal stop, press STOP. The turntable completes its turn to home and the carriage parks. In danger, press either of the two red emergency stop buttons. The turntable brakes to a standstill within 2 s.

Before any work inside the guard zone or on the carriage:

- Stop the cycle and let the turntable come to home.
- Lower the carriage to the bottom limit, or block it on the mast with the carriage safety pin, part PW-118.
- Turn the main isolator to OFF and lock it with a personal padlock.
- Wait 5 min for the inverter capacitors to discharge before you open the electrical cabinet.
- Press START to prove that the machine is dead.

Never stand on the turntable while it is powered. Never work under a raised carriage that is held only by the motor brake.

## Daily Checks

At the start of each shift, make these checks with the machine stopped and isolated. After start, repeat the functional checks.

- Look at the turntable surface for broken pallet wood, film scraps and spilt glue from the cartons.
- Check that the film roll sits fully down on the spindle and turns freely.
- Look at the two pre-stretch rollers for cuts, film wrap-ups and glazed patches.
- Check that the lens of the carriage photocell is clean and that its bracket is tight.
- Test both emergency stop buttons and the door switch on the access gate.
- Listen to the turntable drive during one empty turn. A knock or a grinding sound means a chain or bearing fault.

Write any defect in the shift log. Do not run the machine with a failed safety device. If a pre-stretch roller shows a cut deeper than the rubber surface, stop and replace the roller set before the next pallet.

## Weekly and Monthly Care

Weekly:

- Check the slack of the turntable drive chain. Press the lower strand at mid-span. It must move 10 mm. Adjust with the tensioner and tighten its lock nut to 45 Nm.
- Check the carriage lift chain for stiff links and check that both chain ends are pinned.
- Clean the film cut-and-clamp unit and check the cutting wire for breaks.

Monthly:

- Check the torque of the turntable mounting bolts: 85 Nm.
- Check the four turntable support rollers for flats and play.
- Check the carriage guide rollers on the mast. Replace them when the rubber tread is worn to less than 3 mm.
- Check the torque of the mast-to-base bolts: 120 Nm.
- Check the cable chain of the carriage for broken links and chafed cables.
- Check the brake air gap of the lift motor: 0.4 mm.

## Lubrication

Use only the lubricants below. Wipe each grease nipple clean before greasing.

- Turntable slew bearing: lithium grease NLGI 2, 15 g through each of the 2 nipples every 250 operating hours. Turn the table by hand during greasing.
- Turntable gearbox: synthetic gear oil ISO VG 220, filling 1.2 L. Check the level monthly at the sight glass. Change the oil first after 500 hours, then every 5,000 hours.
- Lift gearbox: the same oil, filling 0.6 L, with the same change interval.
- Lift chain and turntable drive chain: chain oil ISO VG 100, brushed on weekly. Wipe off the surplus so that it does not reach the film.
- Pre-stretch roller bearings: sealed for life. Do not grease them.
- Mast guide track: keep it dry. Do not grease it.

Do not let grease or oil touch the pre-stretch rollers. Oil on the rubber makes the film slip and destroys the stretch ratio.

## Settings and Limits

Program values are set on the panel at the mechanic's password level.

- Turntable speed: 4 rpm to 12 rpm. Use 10 rpm for standard biscuit pallets.
- Soft start and soft stop ramp: 3 s.
- Pre-stretch: 150 % to 300 %. The standard setting is 250 %.
- Film force to the load: setting 1 to 10. Use 4 for carton loads to avoid crushed corners.
- Carriage lift speed: 1.5 m/min to 4 m/min.
- Bottom wraps: 3. Top wraps: 2.
- Overlap between bands: 40 %.
- Top photocell delay: 0.5 s after the load edge.
- Cut wire temperature: 180 °C.

Do not set the turntable above 8 rpm for loads over 1,500 kg or for unstable stacks. The gap between the home sensor and its target is 2 mm.

## Wear Parts

Check these parts at the intervals in this manual and replace them when worn.

- Pre-stretch roller, fast, rubber-coated: PW-301
- Pre-stretch roller, slow, rubber-coated: PW-302
- Cutting wire with terminals: PW-410
- Clamp pad, silicone: PW-412
- Carriage guide roller, set of 4: PW-215
- Turntable support roller: PW-160
- Turntable drive chain, ISO 10B-2: PW-171
- Drive pinion, 13 teeth: PW-172
- Lift chain: PW-220
- Carriage photocell: PW-505

Always replace the two pre-stretch rollers together, never one alone. The rubber diameters must match for the stretch ratio to stay correct. Expected roller life is 3,000 operating hours. Replace a drive chain when it has stretched by 2 % over a length of 20 links.

## Faults and Repairs

**E01 Film break.** The film tears during wrapping.
Cause: pre-stretch too high for the film grade, cut or glazed rollers, or a sharp carton corner.
Repair: lower the pre-stretch by 25 %, check the rollers, and check the film thickness against the main data.

**E04 Turntable not home.**
Cause: wrong home sensor gap, dirty sensor, or the chain slipping on the pinion.
Repair: clean the sensor, reset the gap, and check the chain slack and the pinion teeth.

**E07 Carriage overtravel.** The carriage has hit the top or bottom limit switch.
Cause: the photocell did not see the top of the load, or a limit switch cam is loose.
Repair: clean the photocell, check its alignment, tighten the cam screw to 6 Nm, and run the carriage down in manual mode.

**E12 Cut failure.** The film tail is not cut.
Cause: broken cutting wire or blown wire fuse.
Repair: replace the wire and the 4 A fuse F7.

## Cleaning

Clean the machine at the end of each production day with the isolator locked off. Cardboard dust and loose film build up on the turntable and in the carriage.

- Remove film scraps from the turntable edge, the pinion and the chain guard.
- Wipe the pre-stretch rollers with a cloth dampened in warm water. Do not use solvent, because it swells the rubber.
- Clean the photocell lens with a dry soft cloth.
- Vacuum the base frame and the carriage. Do not use compressed air, because it drives dust into the bearings.
- Remove melted film from the cutting wire only when the wire is cold.

Do not hose down the machine. The motors and the panel are rated only IP54. After cleaning, refit all guards before you remove your padlock.

## Spare Parts and Storage

Keep this minimum stock in the maintenance store:

- 2 pre-stretch roller sets
- 5 cutting wires
- 2 clamp pads
- 1 carriage photocell
- 1 set of carriage guide rollers
- 1 drive chain and 1 drive pinion
- 1 L of gear oil and 1 cartridge of grease

Store the rubber rollers in their bags, away from light and ozone sources, at 10 °C to 25 °C. Store them flat so that they do not take a set. Their shelf life is 2 years. Store film rolls upright on their ends in the same temperature range. Bring them into the hall 24 h before use so that they reach room temperature. Mark worn rollers "scrap" before you return them to the store.
