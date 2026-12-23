# Compressor 1

## Purpose and Main Data

Compressor 1 supplies compressed air to the factory ring main for pneumatic cylinders, reject flaps, valves and blow-off nozzles. It is the older of the two compressors and normally runs as the lead unit on day shifts. It is a fixed-speed, oil-injected rotary screw machine driven by an electric motor through V-belts. Compressed air leaves the screw element mixed with oil, passes through the separator vessel, and is cooled in the air-cooled aftercooler before it reaches the receiver.

Main data:
- Motor rating: 55 kW
- Motor speed: 2,960 rpm
- Free air delivery: 9.2 m³/min
- Maximum working pressure: 8.0 bar
- Supply voltage: 400 V, 3 phase
- Full load current: 98 A
- Starter type: star-delta, changeover after 8 s
- Unit mass: 1,450 kg

The unit is not oil-free. Air from Compressor 1 must pass through the line filters before any point where it can touch product.

## Starting the Compressor

Before starting, confirm that the receiver drain valve is closed and that the outlet isolating valve to the ring main is open. Check the oil level in the sight glass with the unit stopped. Make sure the cabinet doors are shut. The cooling fan draws air through the side panel, and an open door upsets the air flow.

To start:
1. Switch on the main isolator and wait for the controller self-test to finish.
2. Press the green START button.
3. The motor starts in star, changes to delta, and the unit runs unloaded for 15 s.
4. The inlet valve opens and the unit begins to load.

After a start from cold, watch the oil temperature. It should reach 70 °C within 10 min. Do not exceed 6 starts per hour. When this limit is reached, the controller blocks further starts and shows code A14.

## Stopping and Making Safe

For a normal stop, press the red STOP button. The unit unloads, runs on for 30 s to cool the element, and then stops. Never use the emergency stop for a normal stop, because it leaves pressure trapped in the separator vessel for longer.

Before any work inside the cabinet:
- Stop the unit with the STOP button and wait for the motor to halt.
- Open and lock the main isolator and fit a personal padlock.
- Close the outlet isolating valve.
- Wait until the separator pressure gauge reads 0 bar. The blow-down valve normally vents the vessel in about 90 s.
- Let the oil cool below 50 °C before opening any part of the oil circuit.

The unit can restart automatically after a power failure if the auto-restart function is active. Treat the machine as live until the isolator is locked.

## Daily Checks

The day shift mechanic does these checks at the start of each shift with the unit running loaded, unless stated otherwise.

- Read the delivery pressure and oil temperature on the controller and record them in the log.
- Check the oil level in the sight glass after a stop. It must be between the two marks.
- Listen for knocking, squealing or any change in the usual sound of the element.
- Look for oil drops under the unit and around the hoses and the separator vessel.
- Check that the condensate drain on the receiver discharges. The timed drain opens for 4 s every 6 min.
- Read the separator differential pressure indicator. It must stay in the green zone.
- Note the running hours and loaded hours.

Report any oil leak at once. A small leak on a hot hose can turn into a burst hose within one shift.

## Monthly and Hourly Service

Every month:
- Remove the air filter element and tap it clean, or blow it out from the inside with air below 3 bar. Replace it if it is torn or oily.
- Check the V-belt tension and the belt surface.
- Clean the cooler intake grille.
- Test the safety valve by lifting its lever for 2 s with the unit loaded.

Every quarter:
- Check all electrical terminals in the starter for heat marks and tighten them.
- Check the anti-vibration mounts for cracks.
- Take an oil sample from the drain point for analysis.

Every 2,000 running hours, change the oil filter and the air filter element. Every 4,000 running hours, change the oil separator element and carry out the oil change described under Oil and Lubrication. Every 8,000 running hours, fit a new minimum pressure valve kit and a new inlet valve kit. If an hours interval is not reached within 12 months, do the work at 12 months.

## Oil and Lubrication

The injected oil lubricates and cools the screw element, its bearings and its seals. Use only a synthetic screw compressor oil of viscosity grade ISO VG 46. Do not mix it with mineral oil.

- Total oil capacity: 34 L
- Amount for a normal oil change: 30 L
- Oil change interval: 4,000 running hours
- Oil filter: spin-on type, part number C1-OF-210

Oil change procedure:
1. Run the unit until the oil is warm, then stop and make safe.
2. Drain the oil from the separator vessel drain valve into a clean container.
3. Remove the oil filter. Oil the seal of the new filter lightly and screw it on by hand until the seal touches, then a further 3/4 turn.
4. Refill through the filler plug until the level reaches the top mark.
5. Tighten the filler plug to 60 N·m.
6. Run the unit for 5 min, stop it, and top up.

Grease the motor bearings separately with a lithium-complex grease every 3,000 running hours.

## Pressure and Temperature Settings

The controller runs the unit on load and unload. When the net pressure falls to the load pressure, the inlet valve opens. When it rises to the unload pressure, the inlet valve closes and the unit runs unloaded. After 4 min of continuous unloaded running, the motor stops and waits for demand.

- Load pressure: 6.8 bar
- Unload pressure: 7.5 bar
- High pressure trip: 8.2 bar, code A03
- Safety valve set pressure: 8.6 bar
- Minimum pressure valve opening: 4.5 bar
- Normal oil outlet temperature: 75 °C to 90 °C
- High oil temperature warning: 105 °C, code A07
- High oil temperature trip: 110 °C, code A08
- Minimum room temperature for running: 2 °C
- Maximum room temperature for running: 40 °C

Never raise the unload pressure above the maximum working pressure. Settings can only be changed in the service menu, which is protected by the service code.

## Drive Belts and Wear Parts

The motor drives the screw element through a set of 4 SPB V-belts. Always change all the belts together as a matched set, never single belts.

To check belt tension, apply a force of 75 N at the centre of the span. The belt must deflect 6 mm. Check new belts again after 24 running hours. Pulley alignment must be within 0.5 mm across the faces; check it with a straight edge. After adjustment, tighten the motor base bolts to 85 N·m and the taper-lock pulley screws to 49 N·m.

Wear parts:
- V-belt set (4 belts): C1-VB-404
- Air filter element: C1-AF-330
- Oil separator element: C1-OS-512
- Separator vessel cover gasket: C1-GK-515
- Minimum pressure valve kit: C1-MP-620
- Inlet valve kit: C1-IV-640
- Condensate drain service kit: C1-CD-710

When refitting the separator vessel cover, tighten its bolts in a cross pattern to 120 N·m.

## Faults and Repairs

**High oil temperature, code A08.** Cause: blocked cooler fins, low oil level, or a stuck thermostatic valve. Repair: clean the cooler and top up the oil. If the oil stays hot with a clean cooler, replace the thermostatic valve insert.

**Oil in the compressed air.** Cause: a damaged separator element or a blocked scavenge line. Repair: replace the separator element and clean the scavenge line orifice and its strainer. After the work, check that the separator differential pressure is below 1.0 bar.

**Motor overload, code A11.** Cause: a loose terminal, a failed contactor, or pressure above the setting. Repair: measure the current on every phase, tighten the terminals, and replace the contactor if its contacts are pitted.

**Unit does not load.** Cause: a stuck inlet valve or a faulty solenoid valve. Repair: check that the solenoid coil receives 24 V, then fit the inlet valve kit.

## Cleaning the Coolers and Cabinet

Clean the combined aftercooler and oil cooler when the delivery air temperature is more than 10 °C above room temperature, and at least every 1,000 running hours.

Stop and make safe first. Remove the top panel to reach the cooler block. Blow the fins out with dry air from the fan side outward. Hold the nozzle at least 150 mm from the fins so that they do not bend. For oily deposits, spray on a water-based degreaser, leave it for 10 min, and rinse with low-pressure water. Never use a pressure washer on the cooler or the motor.

Wipe the inside of the cabinet with clean rags and remove any oil film from the canopy floor, because dust and oil together are a fire risk. Clean the controller display with a dry cloth only. While the panel is off, check the cooling fan blades for cracks. Refit all panels and seals before starting, because the cabinet guides the cooling air.

## Spare Parts and Storage

Keep at least these parts on the shelf: one air filter element, two oil filters, one separator element with its gasket, one V-belt set, and one full oil change in sealed containers. Also keep one inlet valve kit and one condensate drain kit in stock, because a failure of either stops the unit.

Store filters and elements in their original packing in a dry store between 5 °C and 30 °C. Keep oil containers sealed and use them within 24 months of filling. Store belts flat or hung on a wide peg, away from heat and sunlight, and do not stack heavy parts on them. Do not fit rubber parts that are older than 5 years.

If the compressor will be out of service for more than 2 months, run it to warm the oil, change the oil filter, close all valves, and seal the inlet with plastic. While it is out of service, turn the element by hand one full turn every 4 weeks.
