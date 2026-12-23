# Compressor 2

## Purpose and Main Data

Compressor 2 supplies clean, dry, oil-free compressed air to the packing hall, the Chocolate Coater blower valves and the Carton Erector vacuum generators. It is a two-stage dry screw unit. A variable-speed drive matches motor speed to air demand, and an integrated refrigerant dryer removes moisture before the air leaves the package.

Main data:
- Motor rating: 37 kW at 400 V, 3-phase, 50 Hz
- Free air delivery: 6.4 m³/min at 7 bar(g)
- Motor speed range: 1,100 to 4,200 rpm
- Maximum working pressure: 8.5 bar(g)
- Gearbox oil capacity: 9.5 L
- Dryer refrigerant: R513A, factory charge 0.85 kg
- Sound level: 69 dB(A) at 1 m
- Package weight: 1,180 kg

The compressor stands in the plant room on anti-vibration mounts and discharges into a 2,000 L receiver.

## Starting the Compressor

Before starting, confirm that the outlet isolating valve to the receiver is open and that the gearbox oil level is in the green band of the sight glass. Confirm that the cooling air inlet and outlet grilles are clear.

Start sequence:
1. Switch the main isolator to ON and wait 30 s for the drive to complete its self-test.
2. Check that the controller shows "READY" and no active alarm.
3. Press START. The dryer starts first and runs for 120 s before the compressor motor is released.
4. The motor ramps to minimum speed over 10 s, then the load valve closes and the unit builds pressure.

After a stop longer than 72 h, run the unit unloaded for 5 min before loading. Watch the gearbox oil pressure during the first minute. It must rise above 1.2 bar within 15 s of motor start, or the controller trips the unit.

## Stopping and Making Safe

For a normal stop, press STOP. The unit unloads, runs on for 30 s to cool the elements, then stops. Do not use the emergency stop for routine shutdown, because a hard stop without run-on raises element temperature after rotation ends.

To make the unit safe for work:
1. Press STOP and wait for the run-on to finish.
2. Switch the main isolator to OFF and fit a personal lock and tag.
3. Close the outlet isolating valve.
4. Open the manual blow-down valve and wait until the package gauge reads 0 bar.
5. Wait 10 min for the drive DC bus capacitors to discharge. Check with a meter that the bus voltage is below 50 V DC before touching drive terminals.

Element casings and discharge pipes stay hot for some time after stopping. Wear heat-resistant gloves when working near the second stage.

## Daily Checks

Carry out these checks at the start of each shift while the unit is running loaded.

- Read the delivery pressure on the controller and compare it with the receiver gauge. A difference above 0.3 bar points to a blocked outlet filter or a sticking check valve.
- Check the gearbox oil level in the sight glass. A falling level means a leak at a seal or drain plug.
- Read the dryer pressure dew point. It should hold at +3 °C.
- Listen for knocking, whining or rattling from the elements and gearbox.
- Press the TEST button on the electronic condensate drain and confirm a short burst of water at the outlet.
- Look for oil or water under the package.

Write the hours run, the delivery pressure and the dew point in the plant room log. Report any change from the previous day to the shift fitter.

## Weekly and Monthly Care

Weekly:
- Clean the cabinet air inlet pre-filter mats by tapping them out or blowing them through from the clean side at no more than 2 bar.
- Check the condensate drain strainer and clear any scale.
- Check the controller alarm history for warnings that cleared without a trip.

Monthly:
- Inspect the inlet air filter element. Replace it if the pressure drop indicator shows red, or every 2,000 h, whichever comes first.
- Check all electrical terminals in the drive cabinet for discolouration. Retighten main motor terminals to 12 N·m.
- Check the anti-vibration mounts for cracks or sagging.
- Blow dust out of the dryer condenser fins.
- Test the safety valve by lifting its lever with the unit loaded. It must reseat cleanly.

Record all weekly and monthly work on the machine record card in the plant room.

## Gearbox Lubrication

The compression chambers run dry. Only the gearbox, the timing gears and the element bearings are lubricated, by a pump driven from the gearbox. Oil must never reach the air path.

Use only a food-grade synthetic gear oil, ISO VG 68, registered for incidental food contact. Do not mix with mineral oil.

Oil change procedure:
1. Make the unit safe and let the oil cool to below 50 °C.
2. Remove the drain plug and drain into a clean container.
3. Replace the oil filter, part number C2-OF-0418. Lightly oil the new seal and tighten by hand plus a three-quarter turn.
4. Refit the drain plug with a new copper washer and tighten to 30 N·m.
5. Fill with fresh oil through the filler port until the level reaches the top of the green band.
6. Run for 3 min, stop, recheck and top up.

Change the oil and oil filter every 8,000 h or every 2 years, whichever comes first.

## Settings and Limits

The controller holds these settings. Change them only with the maintenance password.

- Target delivery pressure: 7.0 bar(g)
- Unload pressure: 7.5 bar(g)
- Minimum controller pressure setting: 4.0 bar(g)
- Safety valve set pressure: 9.2 bar(g)
- First stage outlet temperature trip: 230 °C
- Second stage outlet temperature trip: 225 °C
- Gearbox oil temperature warning: 75 °C
- Gearbox oil temperature trip: 85 °C
- Minimum ambient temperature for operation: 1 °C
- Maximum ambient temperature for operation: 46 °C
- Dew point warning: 10 °C
- Maximum starts per hour: 6

If the plant room temperature rises above 40 °C, check that the extract fan in the plant room wall is running. Do not raise trip settings to keep the unit running.

## Wear Parts

These parts wear in normal service and are replaced on condition or at fixed intervals.

- Inlet air filter element, C2-AF-0731
- Oil filter, C2-OF-0418
- Cabinet pre-filter mat set, C2-PM-0205
- Load valve diaphragm kit, C2-LV-0912, replace every 16,000 h
- Check valve service kit, C2-CV-0560, replace every 16,000 h
- Condensate drain service kit, C2-CD-0337, replace every 8,000 h
- Second stage outlet pulsation damper gasket, C2-GK-0144
- Motor bearing set, C2-MB-1020, replace every 32,000 h

When the second stage pipework is removed, fit a new gasket and tighten the flange bolts in a cross pattern to 85 N·m. Element mounting bolts are tightened to 110 N·m. Motor coupling hub clamp screws are tightened to 45 N·m. The gap between coupling hubs is set to 3.5 mm.

The screw elements are not repaired on site. Send a worn element to the overhaul workshop as an exchange unit.

## Faults and Repairs

**Alarm A-214, second stage high temperature.** The usual cause is a blocked intercooler or aftercooler. Make safe, remove the cooler covers and clean the fins with compressed air blown against the normal airflow. Check that the cooling fan reaches full speed.

**Alarm A-305, low gearbox oil pressure.** Causes are a low oil level, a blocked oil filter or a worn pump. Check the level first. If the level is correct, replace the oil filter. If the alarm returns, measure pump delivery pressure with a test gauge at the gallery test point.

**Alarm D-118, high dew point.** The dryer condenser is dirty or the condensate drain has failed. Clean the condenser fins and test the drain. If the fault remains, have a qualified refrigeration technician check the refrigerant pressure.

**Alarm V-042, drive overcurrent.** The cause is often a seized element bearing or a loose motor terminal. Turn the element by hand with the coupling guard removed. It should turn freely without grinding.

## Cleaning

Clean the compressor only when it is stopped and made safe. Do not use water jets inside the cabinet, because they can reach the drive electronics and the motor windings.

- Wipe the cabinet panels with a cloth dampened in mild detergent solution.
- Vacuum dust from the floor of the cabinet and around the motor.
- Blow out the intercooler, aftercooler and dryer condenser with dry air at no more than 2 bar, holding the nozzle at least 150 mm from the fins.
- Clean the controller display with a soft dry cloth only.
- Remove any oil film from the gearbox casing with a solvent-free degreaser.

Never clean the inside of the inlet filter housing with compressed air while the element is out, because dust can be blown into the first stage. Cover the inlet with a clean plastic cap before cleaning around it.

## Spare Parts and Storage

Keep these parts on the shelf in the stores at all times:
- 2 inlet air filter elements
- 2 oil filters
- 1 set of pre-filter mats
- 1 load valve diaphragm kit
- 1 condensate drain service kit
- 20 L of the approved gearbox oil

Store filters in their sealed bags, flat, in a dry place between 5 °C and 30 °C. Store oil in its sealed container away from direct sunlight, and use it within 3 years of the fill mark on the container.

If the compressor is taken out of service for more than 3 months, drain the condensate, close the outlet valve and cover the inlet and cooling grilles. Turn the motor shaft by hand 5 full turns once a month to prevent bearing marking. Before returning the unit to service, carry out all daily checks and follow the start procedure for a long stop.
