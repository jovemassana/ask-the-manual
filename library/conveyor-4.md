# Conveyor 4

## Purpose and Main Data

Conveyor 4 is an 18 m powered roller line that moves sealed shipping cartons from the carton erector outfeed to the palletising station. The line has 6 zones, each 3 m long. Each zone has its own servo gear motor that turns one grooved drive roller. Poly-V belts carry the drive from roller to roller inside the zone. A zone runs only when it holds a carton and the next zone is free, so cartons queue without pressing on each other.

Main data:

- Roller diameter: 50 mm
- Roller pitch: 75 mm
- Width between side frames: 650 mm
- Top of rollers above floor: 750 mm
- Servo gear motor per zone: 0.37 kW
- Supply: 400 V, 3 phase, 50 Hz
- Carton mass: 2 kg to 25 kg

A pneumatic stop gate at the end of zone 6 holds cartons until the palletiser calls for them.

## Starting the Line

Start the line from the main control panel at the infeed end. Follow these steps in order:

1. Check that all zone guards and the end guard are closed and latched.
2. Check that the 3 emergency stop buttons along the line are pulled out.
3. Turn the main isolator to ON. The panel runs a self test that takes 20 s.
4. Press Reset. The servo drives enable and the amber lamp lights.
5. Press Start. The line makes an empty run of 10 s with all zones at jog speed, 0.1 m/s.
6. Watch for the palletiser ready signal on the panel. When it shows, the line changes to automatic mode and the green lamp lights.

If the empty run stops with an alarm, do not press Start again until the cause is found. Never start the line with a person inside the palletiser cell.

## Stopping and Making Safe

For a normal stop, press Stop. Each zone carries its carton to the next sensor and then halts. All zones are still within 3 s.

The emergency stop removes power from the servo drives, but it does not isolate the 400 V supply to the panel. Before any work on the line, make it safe as follows:

1. Press Stop and wait until all rollers are still.
2. Turn the main isolator to OFF and lock it with your own padlock.
3. Wait 60 s for the drive DC bus to discharge.
4. Measure at the zone terminal block. The voltage must be below 50 V.
5. Close the air supply to the stop gate and open the manual dump valve. The gauge must read 0 bar.

The stop gate can fall when the air is released. Keep hands clear of it while the dump valve is open.

## Daily Check

Make the daily check at the start of the first shift, with the line running empty unless the step says otherwise.

- Walk the full length and listen for knocking or squealing rollers.
- Check that the green LED on each zone sensor is lit when the beam is clear.
- Check that the stop gate regulator shows 6 bar.
- Read the servo drive temperatures on the panel. Each must be below 70 °C.
- Look for cartons that rub on the side guides. The total clearance between carton and guides must be 20 mm.
- With the line stopped and made safe, turn a few rollers in each zone by hand. They must turn freely and show no flat spots.

Write every fault in the line log, with the zone number. Report any roller that does not turn before the line goes back into production.

## Monthly Care

Do this work every 4 weeks, with the line stopped and made safe.

Check the tension of the poly-V belts. Press each belt at mid-span between two rollers with a force of 20 N. The deflection must be 4 mm. A belt that deflects more has stretched and must be replaced, because these belts cannot be adjusted.

Check the roller axle nuts on both side frames. Tighten loose nuts to 25 N·m. Check the side frame joint bolts between zones and tighten them to 45 N·m.

Check the earth bond between each motor and the frame. The resistance must be below 0.1 Ω.

Check the cable ties under each zone and the sensor brackets for damage from passing cartons. Bend back any bracket that has moved, then retest the sensor.

## Lubrication

The conveyor rollers have sealed bearings that are filled for life. Do not grease or oil the rollers, because oil on the roller surface makes cartons slip.

Each servo gear motor holds 0.25 L of food-grade synthetic polyglycol gear oil, ISO VG 220. Check the oil level at the sight glass every 3 months. Change the oil every 10,000 h. Do not mix this oil with mineral gear oil, as the two are not compatible and the seals can fail.

The stop gate pivot pin needs 2 g of food-grade grease, NLGI 2, every 3 months. Wipe off old grease that has come out of the pin before you add new grease.

The stop gate cylinder is greased at the factory of manufacture and runs on dry air. Do not fit an oiler in its air supply.

## Settings and Limits

Do not change these values without the approval of the maintenance supervisor:

- Normal conveying speed: 0.35 m/s
- Maximum conveying speed: 0.6 m/s
- Zone acceleration ramp: 0.5 s
- Sensor position: 250 mm before the downstream end of each zone
- Minimum gap between cartons: 300 mm
- Carton length: 300 mm to 600 mm
- Maximum load in one zone: 100 kg
- Servo current limit: 3.2 A
- Ambient temperature in operation: 5 °C to 40 °C

If you set the speed above the normal value, heavy cartons can slide into the stop gate and burst. Higher speed also shortens the life of the belts.

## Wear Parts

Inspect these parts at each monthly check and replace them as stated:

- Poly-V belt, 2 rib: part C4-WP-011. Expected life is about 8,000 h. Replace any belt that is cracked or has a frayed edge.
- Idler roller, 50 mm, complete with bearings: part C4-WP-021. Replace when it turns roughly or has a dent.
- Grooved drive roller: part C4-WP-022. Replace when the belt grooves are worn smooth.
- Sensor reflector: part C4-WP-031. Replace when it is scratched or cracked.
- Stop gate urethane pad: part C4-WP-041. A new pad is 10 mm thick. Replace it when it wears to 6 mm.
- Side guide wear strip, UHMW polyethylene: part C4-WP-051. Replace when it has worn 3 mm deep.

When you replace belts in a zone, replace all the belts in that zone at the same time, so that the rollers run at the same speed.

## Faults and Repairs

**A411 Zone jam.** A carton has stayed in front of a sensor for more than 8 s. The cause is usually a carton that has turned and stuck against a guide, or a dirty sensor lens. Remove the carton, clean the lens, and check the guide clearance.

**A422 Servo overcurrent.** The drive has reached its current limit. The cause is a seized roller or a belt that has jumped off its groove. Make the line safe, turn each roller in the zone by hand, and replace the seized roller or refit the belt.

**A433 Stop gate not raised.** The gate position sensor has not switched within 1 s of the command. Check the regulator pressure, the solenoid valve, and the urethane pad.

**A444 Drive overtemperature.** A drive has passed 85 °C and tripped. Clean the panel fan filter and check that the panel door is closed.

## Cleaning

Clean the line every week, and after any spill of product or glue. Make the line safe before you start.

Remove cardboard dust and broken carton pieces from between the rollers and under the side frames with an industrial vacuum cleaner. Do not blow the dust with compressed air, because it gets into the sensors and the drive vents.

Wipe the rollers and frames with a cloth damped in mild detergent solution at no more than 45 °C. Do not use a hose or a high-pressure jet. The gear motors and sensors are not made for direct water spray.

Clean the sensor lenses and reflectors with a dry, lint-free cloth. Do not use solvent on them.

Remove hot-melt glue from rollers with a plastic scraper only. A metal blade cuts the roller surface, and cartons then catch on it.

## Spare Parts and Storage

Keep these spares in the maintenance store for Conveyor 4:

- 10 idler rollers, C4-WP-021
- 1 drive roller, C4-WP-022
- 20 poly-V belts, C4-WP-011
- 2 zone sensors, C4-SP-103
- 1 servo drive, C4-SP-101
- 1 servo gear motor, C4-SP-102

Store the belts flat in their sealed bags, at 15 °C to 25 °C and away from sunlight. Do not hang them on hooks, as this stretches them. Use belts within 2 years of the date on the bag.

Store rollers lying flat on a shelf so that their axles do not bend. Keep the spare servo drive in its antistatic bag, at a relative humidity below 60 %. Load the zone parameters from the panel backup into a new drive before you fit it to the line.
