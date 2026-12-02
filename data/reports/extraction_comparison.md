# Extraction Comparison


# Fiore_DC_Electrical_Circuit_Analysis


## PDF Page 47

Similarity: 91.72%

### PyMuPDF4LLM

A table of typical amp hour ratings for common battery sizes is shown in Figure 2.14. These values are appropriate for good quality alkaline batteries. Rechargeable NiMH (nickel-metal hydride) would be around the same. Remember, these are just approximations. 

|**Battery Size**|**Capacity (mAh)**|
|---|---|
|AAA|1000|
|AA|2500|
|C|5000|
|D|10000|
|9 Volt|500|



**_Figure 2.14_** _Typical battery capacities._ 

# **2.7 Resistance and Conductance** 

We have seen that both current and voltage deal with the movement of charge. Consequently, in any electrical system, voltage and current are interrelated. Let us consider the most simple case. This would involve a single voltage source, such as a battery, driving a single, homogeneous item such as a length of wire or a block of a given material. The physical characteristics of this item will dictate how much current will flow. In general terms, 



<!-- Start of picture text -->
Cause<br>Effect  =<br>Oppostion<br><!-- End of picture text -->

In this case the _cause_ is the voltage source and the _effect_ is the resulting current. The _opposition_ is the characteristic of the item in question, in other words, its ability to restrict current flow. We call this characteristic _resistance_ . In other words, resistance is a measure of how difficult it is to establish a flow of current (i.e., “ _resistance_ to current flow”) under a given set of circumstances. It is denoted by the letter _R_ and has units of ohms, in honor of <u>Georg Ohm, a researcher from the early 1800s. The</u> unit is denoted by the capital Greek letter omega, Ω. 

Sometimes it is more convenient to use the inverse view of this phenomenon, and instead of referring to how difficult it is to establish a current, we would be interested in how easy it is to establish a current. This is called _conductance_ and it is the reciprocal of resistance. Conductance is denoted by the letter _G_ and has units of siemens, named after <u>Werner von Siemens. The unit is abbreviated as S.</u> 



<!-- Start of picture text -->
R  = 1<br>G<br>(2.10)<br>G  = 1<br>R<br><!-- End of picture text -->

47

### Marker

A table of typical amp hour ratings for common battery sizes is shown in Figure 2.14. These values are appropriate for good quality alkaline batteries. Rechargeable NiMH (nickel-metal hydride) would be around the same. Remember, these are just approximations.

| Battery Size | Capacity (mAh) |
|--------------|----------------|
| AAA          | 1000           |
| AA           | 2500           |
| C            | 5000           |
| D            | 10000          |
| 9 Volt       | 500            |

Figure 2.14

## 2.7 Resistance and Conductance

We have seen that both current and voltage deal with the movement of charge. Consequently, in any electrical system, voltage and current are interrelated. Let us consider the most simple case. This would involve a single voltage source, such as a battery, driving a single, homogeneous item such as a length of wire or a block of a given material. The physical characteristics of this item will dictate how much current will flow. In general terms,

## Effect = Oppostion Cause

In this case the cause is the voltage source and the effect is the resulting current. The opposition is the characteristic of the item in question, in other words, its ability to restrict current flow. We call this characteristic resistance. In other words, resistance is a measure of how difficult it is to establish a flow of current (i.e., “resistance to current flow”) under a given set of circumstances. It is denoted by the letter R and has units of ohms, in honor of Georg Ohm, a researcher from the early 1800s. The unit is denoted by the capital Greek letter omega, Ω.

Sometimes it is more convenient to use the inverse view of this phenomenon, and instead of referring to how difficult it is to establish a current, we would be interested in how easy it is to establish a current. This is called conductance and it is the reciprocal of resistance. Conductance is denoted by the letter G and has units of siemens, named after Werner von Siemens. The unit is abbreviated as S.

 $R = \frac { 1 } { G }$   $G = \frac { 1 } { R }$  (2.10)

---


## PDF Page 181

Similarity: 90.64%

### PyMuPDF4LLM

# **6.4 Thévenin's Theorem** 

Thévenin's theorem, named after <u>Léon Charles Thévenin, is a powerful analysis</u> tool. For DC, it states: 

Any single port linear network can be reduced to a simple voltage source, _Eth_ , in series with an internal resistance, _Rth_ . 

An example is shown in Figure 6.16. The phrase “single port network” means that the circuit is cut in such a way that only two connections exist to the remainder of the circuit (two connection points makes up one _port_ ). The remainder of the circuit may be a single component or a large multi-component sub-circuit. As there are many ways to cut a typical circuit, there are many possible Thévenin equivalents. The important thing is that there are only two connection points between the two portions of the circuit and **neither** point has to be ground. 

**_Figure 6.16_** _Thévenin equivalent circuit._ 



Consider the circuit shown in Figure 6.17. Suppose we cut the circuit immediately to the left of _R4_ . That is, we will find the Thévenin equivalent that drives _R4_ . The first step is to make the cut, removing the remainder of the circuit (in this case, just _R4_ ). We then determine the open circuit output voltage. This is the maximum voltage that could appear between the cut points and is called the Thévenin voltage, _Eth_ . This is shown in Figure 6.18. In a circuit such as this, basic series-parallel analysis may be used to find _Eth_ . This process turns out to be quite straightforward in this particular circuit. Due to the open, no current flows through _R3_ , thus no voltage is developed across _R3_ , and therefore _Eth_ must equal the voltage developed across _R2_ which may be obtained via a voltage divider with resistor _R1_ and source _E_ . 

### **_Figure 6.17_** _Example circuit._ 



The second part is finding the Thévenin resistance, _Rth_ . Beginning with the “cut” circuit, replace all sources with their ideal internal resistance (thus shorting voltage sources and opening current sources). From the perspective of the cut point, look back into the circuit and simplify by making appropriate series and parallel combinations to determine its equivalent resistance. This is shown in Figure 6.19. Looking in from where the cut was made (right-to-left here), we find that _R1_ and _R2_ are in parallel, and this combination is then in series with _R3_ . Thus, _Rth_ = _R3_ + ( _R1_ || _R2_ ). A common error is to determine the equivalent resistance that the source drives. Remember, everything is determined from the vantage point of the cut or port. 

**_Figure 6.18_** _Finding Eth.._ 



Thévenin equivalents are not limited to single source circuits. It is possible to find the equivalent of a network with several sources. Finding the open circuit output voltage will undoubtedly require some extra work, for example the use of superposition of source conversions. Finding the Thévenin resistance is unchanged, just remember to replace every source with its ideal internal resistance before simplifying the network. 

181

### Marker

## 6.4 Thévenin's Theorem

Thévenin's theorem, named after Léon Charles Thévenin, is a powerful analysis tool. For DC, it states:

Any single port linear network can be reduced to a simple voltage source,  $E _ { t h }$  , in series with an internal resistance,  $R _ { t h }$ .

An example is shown in Figure 6.16. The phrase “single port network” means that the circuit is cut in such a way that only two connections exist to the remainder of the circuit (two connection points makes up one port). The remainder of the circuit may be a single component or a large multi-component sub-circuit. As there are many ways to cut a typical circuit, there are many possible Thévenin equivalents. The important thing is that there are only two connection points between the two portions of the circuit and neither point has to be ground.

Consider the circuit shown in Figure 6.17. Suppose we cut the circuit immediately to the left of R4. That is, we will find the Thévenin equivalent that drives R4. The first step is to make the cut, removing the remainder of the circuit (in this case, just  $R _ { 4 }$ ). We then determine the open circuit output voltage. This is the maximum voltage that could appear between the cut points and is called the Thévenin voltage,  $E _ { i h }$ . This is shown in Figure 6.18. In a circuit such as this, basic series-parallel analysis may be used to find  $E _ { i h }$ . This process turns out to be quite straightforward in this particular circuit. Due to the open, no current flows through  $R _ { 3 }$  thus no voltage is developed across  $R _ { 3 }$  , and therefore  $E _ { t h }$  must equal the voltage developed across  $R _ { 2 }$  which may be obtained via a voltage divider with resistor  $R _ { l }$  and source  $E$ .

The second part is finding the Thévenin resistance,  $R _ { m }$ . Beginning with the “cut” circuit, replace all sources with their ideal internal resistance (thus shorting voltage sources and opening current sources). From the perspective of the cut point, look back into the circuit and simplify by making appropriate series and parallel combinations to determine its equivalent resistance. This is shown in Figure 6.19. Looking in from where the cut was made (right-to-left here), we find that  $R _ { l }$  and  $R _ { 2 }$  are in parallel, and this combination is then in series with  $R _ { 3 }$ . Thus,  $R _ { t h } \! = \! R _ { 3 } + ( R _ { I } \parallel R _ { 2 } ) .$  A common error is to determine the equivalent resistance that the source drives. Remember, everything is determined from the vantage point of the cut or port.

Thévenin equivalents are not limited to single source circuits. It is possible to find the equivalent of a network with several sources. Finding the open circuit output voltage will undoubtedly require some extra work, for example the use of superposition of source conversions. Finding the Thévenin resistance is unchanged, just remember to replace every source with its ideal internal resistance before simplifying the network.

Figure 6.16 Thévenin equivalent circuit. Rth

Figure 6.17

Example circuit. R1 b R3 M m

Figure 6.18

| Finding Eth.. |    |   |      |     |
|---------------|----|---|------|-----|
| a             | R1 | b | R3 M |     |
|               | R2 |   |      | Eth |

---


## PDF Page 182

Similarity: 94.31%

### PyMuPDF4LLM

As noted earlier, the original circuit could be cut in a number of different ways. We might, for example, want to determine the Thévenin equivalent that drives _R2_ in the circuit of Figure 6.17. This cut appears in Figure 6.20. Clearly, this will result in different values for both _Eth_ and _Rth_ . For example, _Rth_ is now _R1_ || ( _R3_ + _R4_ ). 



**_Figure 6.19_** _Finding Rth.._ 

## **Finding Thévenin Equivalents in Lab** 

The procedure for experimentally determining an equivalent in the laboratory mimics the analytical approach. The first step is to figuratively cut the circuit and isolate the section that is to be converted. At this point we have the open circuit version of the circuit and all we need do is connect a multimeter to the open port to determine _Eth_ . 

There are two methods for determining _Rth_ . The first method works well for simple circuits that use only resistors and current and/or voltage sources. The second method is more generally applicable and will work for circuits with active devices such as transistors. To use the first method, the sources are physically removed from the circuit and replaced with their ideal internal resistance. Thus voltage sources are replaced with a shorting wire and current sources are left as opens. Do **not** simply place shorting wires across the terminals of voltage sources as doing so will cause an overload and potentially damage the sources. Once this is completed, a multimeter is placed at the open port and set to read resistance. The indicated value is _Rth_ . 

**_Figure 6.20_** _An alternate cut or port location._ 



The second method uses a variable resistance, namely either a rheostat or a decade box, and exploits the voltage divider rule. In this version, the sources are left active (powered up) and are **not** replaced with opens or shorts. Once _Eth_ is measured, the variable resistor is placed across the port connections. This resistance is adjusted until the port voltage drops to exactly half of _Eth_ . In the equivalent circuit, there are only two resistances of concern, _Rth_ and this variable load resistance, and they are in series. Consequently, if the load voltage is now half of the open circuit voltage ( _Eth_ ), then the other half of the voltage must be dropping across the equivalent internal resistance ( _Rth_ ). For this to be true in a series circuit, the two resistances must have the same value. Thus, we simply remove the rheostat from the circuit and use a multimeter to determine its precise value. If a decade box is used instead, the value is determined directly by reading the knob settings. 

182

### Marker

As noted earlier, the original circuit could be cut in a number of different ways. We might, for example, want to determine the Thévenin equivalent that drives  $R _ { 2 }$  in the circuit of Figure 6.17. This cut appears in Figure 6.20. Clearly, this will result in different values for both  $E _ { t h }$  and  $R _ { t h }$ . For example,  $R _ { t h }$  is now  $R _ { I } \parallel ( R _ { 3 } + R _ { 4 } ) .$ 

Figure 6.19 Finding Rth..

## Finding Thévenin Equivalents in Lab

The procedure for experimentally determining an equivalent in the laboratory mimics the analytical approach. The first step is to figuratively cut the circuit and isolate the section that is to be converted. At this point we have the open circuit version of the circuit and all we need do is connect a multimeter to the open port to determine  $E _ { i h }$ .

There are two methods for determining  $R _ { t h }$ . The first method works well for simple circuits that use only resistors and current and/or voltage sources. The second method is more generally applicable and will work for circuits with active devices such as transistors. To use the first method, the sources are physically removed from the circuit and replaced with their ideal internal resistance. Thus voltage sources are replaced with a shorting wire and current sources are left as opens. Do not simply place shorting wires across the terminals of voltage sources as doing so will cause an overload and potentially damage the sources. Once this is completed, a multimeter is placed at the open port and set to read resistance. The indicated value is Rth.

The second method uses a variable resistance, namely either a rheostat or a decade box, and exploits the voltage divider rule. In this version, the sources are left active (powered up) and are  $\mathbf { n o t }$  replaced with opens or shorts. Once  $E _ { t h }$  is measured, the variable resistor is placed across the port connections. This resistance is adjusted until the port voltage drops to exactly half of Eth. In the equivalent circuit, there are only two resistances of concern,  $R _ { t h }$  and this variable load resistance, and they are in series. Consequently, if the load voltage is now half of the open circuit voltage (Eth), then the other half of the voltage must be dropping across the equivalent internal resistance (Rth). For this to be true in a series circuit, the two resistances must have the same value. Thus, we simply remove the rheostat from the circuit and use a multimeter to determine its precise value. If a decade box is used instead, the value is determined directly by reading the knob settings.

Figure 6.20

An alternate cut or port

location.

R1 n b R3 m

---


## PDF Page 185

Similarity: 79.24%

### PyMuPDF4LLM

**_Figure 6.24_** _Results of the simulation showing equivalence._ 

As a further check, the simulation is run again, but this time using an alternate load resistor value. The value chosen is the Thévenin resistance value. By matching the resistances, this should produce a 50/50 voltage divider and the load voltage should equal half of the Thévenin source voltage, or approximately 4.444 volts. That is precisely what we find, as seen in Figure 6.25. 



**_Figure 6.25_** _Results of the simulation for matched resistance._ 

As mentioned previously, Thévenin's theorem can be applied to much more complex multi-source circuits, and the item being driven need not be just a single resistor. This is illustrated in the next example. 

185

### Marker

Analysis Graphs

File Edit View Tools

= 0 8

## 이어도의 지버리의 비티리시대 보이

» DC operating point

Figure 6.24 Results of the simulation showing equivalence.

| Operating Point    |         |
|--------------------|---------|
| DC Operating Point |         |
| \$5                | 6.89656 |
| § 3                | 6.89655 |

As a further check, the simulation is run again, but this time using an alternate load resistor value. The value chosen is the Thévenin resistance value. By matching the resistances, this should produce a 50/50 voltage divider and the load voltage should equal half of the Thévenin source voltage, or approximately 4.444 volts. That is precisely what we find, as seen in Figure 6.25.

Analysis Graphs File Edit View Tools = 6 | 3

## D

Figure 6.25 Results of the simulation for matched resistance.

» DC operating point

Using 288.889 Ohm Load Operating Point DC Operating Point 4.44445 \$ 3 4.44445

As mentioned previously, Thévenin's theorem can be applied to much more complex multi-source circuits, and the item being driven need not be just a single resistor. This is illustrated in the next example.

---


# Fiore_Semiconductor_Devices


## PDF Page 47

Similarity: 95.89%

### PyMuPDF4LLM

# **2.5 Other Types of Diodes** 

Diodes have been designed to exploit different aspects of PN junctions. Besides the basic use as a switching or rectifying device, diodes are available for voltage regulation, variable capacitance, illumination and light sensing. The schematic symbols for a number of popular diode types are shown in Figure 2.21. Note the similarities of the symbols. The “bar” portion represents the cathode for all of them. 



**_Figure 2.21_** _Diode schematic symbols: a) switching or rectifying b) Zener c) Schottky d) varactor e) LED f) photodiode_ 



<!-- Start of picture text -->
         (a)             (b)    (c)      (d)             (e)      (f)<br><!-- End of picture text -->

## **Zener Diode** 

The Zener diode behaves like an ordinary signal diode when forward-biased. Normally, though, Zeners are used in a reverse-bias condition. From our previous discussion, recall that if the reverse potential is high enough, a diode can go into breakdown, causing a rapid increase current. This was caused by either of two effects, Zener conduction or avalanche. The Zener diode takes advantage of this in order to produce a stable voltage<sup>7</sup> . Zeners are specified by their reverse potential (generically referred to as the “Zener voltage”) and are designed to handle larger currents and powers than the average signal diode. Zener voltages are standardized in much the same manner as resistors so values such as 3.9 volts, 5.1 volts and 6.8 volts are to be expected. The Zener voltage is measured at _IZT_ , the Zener test current. A lower current may not fully push the diode into conduction resulting in a lower than expected diode potential. 

**_Figure 2.22_** _Zener diode schematic symbol._ 



Instead of modeling the Zener as an open switch when reverse-biased, instead we model it as an open when its voltage is less than the rated voltage, and as a voltage source equal to the rated value if its voltage tries to exceed that value. When analyzing Zener-based circuits, the first thing to do is determine if the diode is forward-biased. If it is then treat it like an ordinary switching diode. If, on the other hand, it is reverse-biased then treat it like an open switch. If the resulting diode voltage is greater than the Zener voltage then recompute the circuit but this time mentally replace the Zener with a voltage source equal to the Zener voltage. Our next example will illustrate this method. 

> 7 Although they are called _Zener_ diodes, they rely on either the Zener or avalanche effects, depending on the magnitude of the voltage. 

47

### Marker

## 2.5 Other Types of Diodes

Diodes have been designed to exploit different aspects of PN junctions. Besides the basic use as a switching or rectifying device, diodes are available for voltage regulation, variable capacitance, illumination and light sensing. The schematic symbols for a number of popular diode types are shown in Figure 2.21. Note the similarities of the symbols. The “bar” portion represents the cathode for all of them.

Figure 2.21

Diode schematic symbols: a) switching or rectifying b) Zener c) Schottky d) varactor e) LED f) photodiode

| (a) | (b) (c) | (d) | (e) | (f) |
|-----|---------|-----|-----|-----|
|-----|---------|-----|-----|-----|

## Zener Diode

The Zener diode behaves like an ordinary signal diode when forward-biased. Normally, though, Zeners are used in a reverse-bias condition. From our previous discussion, recall that if the reverse potential is high enough, a diode can go into breakdown, causing a rapid increase current. This was caused by either of two effects, Zener conduction or avalanche. The Zener diode takes advantage of this in order to produce a stable voltage7 . Zeners are specified by their reverse potential (generically referred to as the “Zener voltage”) and are designed to handle larger currents and powers than the average signal diode. Zener voltages are standardized in much the same manner as resistors so values such as 3.9 volts, 5.1 volts and 6.8 volts are to be expected. The Zener voltage is measured at IZT, the Zener test current. A lower current may not fully push the diode into conduction resulting in a lower than expected diode potential.

Figure 2.22

Zener diode schematic symbol.

Instead of modeling the Zener as an open switch when reverse-biased, instead we model it as an open when its voltage is less than the rated voltage, and as a voltage source equal to the rated value if its voltage tries to exceed that value. When analyzing Zener-based circuits, the first thing to do is determine if the diode is forward-biased. If it is then treat it like an ordinary switching diode. If, on the other hand, it is reverse-biased then treat it like an open switch. If the resulting diode voltage is greater than the Zener voltage then recompute the circuit but this time mentally replace the Zener with a voltage source equal to the Zener voltage. Our next example will illustrate this method.

<span id="page-46-0"></span>

7 Although they are called Zener diodes, they rely on either the Zener or avalanche effects, depending on the magnitude of the voltage.

---


## PDF Page 78

Similarity: 97.97%

### PyMuPDF4LLM

**_Figure 3.21_** _Dual output full-wave bridge rectifier._ 

One way of thinking of this is that we have simply created a new reference point, splitting in half the total output potential of the circuit presented in Figure 3.14. Alternately, it can be thought of as the upper half of the secondary driving _Rload+_ while the bottom half drives _Rload-_ , as if the bridge and two-diode versions were somehow combined in a transporter accident, as in the 1958 movie <u>The Fly,</u> although it doesn't scream “Help me! Help me!” in a tiny little voice at the end. 

## **Zener Regulation** 

Adding a large capacitor to a rectifier is necessary to store and transfer energy so that a smooth, ideally non-varying voltage results. As noted previously, under heavy load the ripple would increase in amplitude and the average voltage would drop. This issue can be greatly reduced by adding a Zener diode and current limiting resistor to the output, following the capacitor. This is called a _Zener regulator_ and is shown in Figure 3.22. 

The operation of the Zener regulator is fairly straightforward. Recall that when reverse-biased with a sufficiently large potential, the normal reverse diode behavior of an open switch abruptly changes to maintain a fixed voltage; the Zener potential. The current through the diode begins to increase dramatically once this potential is reached. If we place a Zener diode across the output of our filtered rectifier, the Zener will attempt to limit the output voltage to the Zener potential. To prevent excessive and possibly destructive current draw by the Zener diode, the voltage difference between the capacitor voltage and the Zener potential is dropped across a series current limiting resistor. This limiting resistor will set the maximum amount of output current. This current is then split between the Zener diode and the load. Under light load conditions, most of this current will flow through the Zener diode. Under heavy load conditions, most of the current will be drawn by the load with little flowing through the Zener diode. If the load current demand is too heavy, no current is available for the Zener diode and it stops conducting. Regulation is lost and the limiting resistor forms a voltage divider with the load. 

**_Figure 3.22_** _Simple Zener regulator._ 



78

### Marker

GND

One way of thinking of this is that we have simply created a new reference point, splitting in half the total output potential of the circuit presented in Figure 3.14. Alternately, it can be thought of as the upper half of the secondary driving Rload+ while the bottom half drives Rload-, as if the bridge and two-diode versions were somehow combined in a transporter accident, as in the 1958 movie The Fly, although it doesn't scream “Help me! Help me!” in a tiny little voice at the end.

## Zener Regulation

Adding a large capacitor to a rectifier is necessary to store and transfer energy so that a smooth, ideally non-varying voltage results. As noted previously, under heavy load the ripple would increase in amplitude and the average voltage would drop. This issue can be greatly reduced by adding a Zener diode and current limiting resistor to the output, following the capacitor. This is called a Zener regulator and is shown in Figure 3.22.

The operation of the Zener regulator is fairly straightforward. Recall that when reverse-biased with a sufficiently large potential, the normal reverse diode behavior of an open switch abruptly changes to maintain a fixed voltage; the Zener potential. The current through the diode begins to increase dramatically once this potential is reached. If we place a Zener diode across the output of our filtered rectifier, the Zener will attempt to limit the output voltage to the Zener potential. To prevent excessive and possibly destructive current draw by the Zener diode, the voltage difference between the capacitor voltage and the Zener potential is dropped across a series current limiting resistor. This limiting resistor will set the maximum amount of output current. This current is then split between the Zener diode and the load. Under light load conditions, most of this current will flow through the Zener diode. Under heavy load conditions, most of the current will be drawn by the load with little flowing through the Zener diode. If the load current demand is too heavy, no current is available for the Zener diode and it stops conducting. Regulation is lost and the limiting resistor forms a voltage divider with the load.

Figure 3.22 Simple Zener regulator. Rlimit

---


## PDF Page 79

Similarity: 89.91%

### PyMuPDF4LLM

A complete rectifier/filter/Zener regulator circuit is show in Figure 3.22. Let's examine how _Rlimit_ interacts with the load. 



#### **_Figure 3.22_** 

_Full-wave bridge rectifier and filter with Zener regulator._ 

For proper operation, the Zener potential ( _D5_ ) is the desired DC output voltage and the peak secondary voltage is set somewhat higher. We wish to guarantee that under full load conditions the lowest capacitor voltage due to ripple is still greater than the desired DC output voltage. The difference between the capacitor voltage and the Zener potential drops across _Rlimit_ . Therefore 



<!-- Start of picture text -->
I = V cap − V Z<br>Rlimit<br><!-- End of picture text -->

Under no-load conditions all of this current flows down through the Zener diode. The maximum load current is equal to this value (at which point no current flows through the Zener diode). 

Example 3.2 

Determine the maximum load current for a DC supply such as that found in Figure 3.22. The capacitor voltage is 15 volts average with ±1 volt of ripple (i.e., 16 volts dropping to 14 volts). The Zener potential is 12 volts and _Rlimit_ is 4.7 Ω. 

The highest possible continuous load current is the current through _Rlimit_ (ignoring _<u>I</u>_ _~~<u>Z</u>~~_ _<u>T</u>_ <u>). The limiting case for continuous draw will occur when the</u> capacitor voltage is at its lowest value, or 14 volts. 



<!-- Start of picture text -->
I = V cap − V Z<br>Rlimit<br>I = 14 V −12 V<br>4.7 Ω<br>I =426mA (actually a few mA less due to  I ZT  )<br><!-- End of picture text -->

The highest peak current through the Zener diode is found at the maximum capacitor voltage and assumes no current is drawn by the load. 

79

### Marker

A complete rectifier/filter/Zener regulator circuit is show in Figure 3.22. Let's examine how  $R _ { l i m i t }$  interacts with the load.

Rlimit +V Figure 3.22 Full-wave bridge rectifier and filter with Zener regulator.

GND

For proper operation, the Zener potential (D5) is the desired DC output voltage and the peak secondary voltage is set somewhat higher. We wish to guarantee that under full load conditions the lowest capacitor voltage due to ripple is still greater than the desired DC output voltage. The difference between the capacitor voltage and the Zener potential drops across  $R _ { h m i t }$ . Therefore

I= V cap−V Z Rlimit

Under no-load conditions all of this current flows down through the Zener diode. The maximum load current is equal to this value (at which point no current flows through the Zener diode).

## Example 3.2

Determine the maximum load current for a DC supply such as that found in Figure 3.22. The capacitor voltage is 15 volts average with ±1 volt of ripple (i.e., 16 volts dropping to 14 volts). The Zener potential is 12 volts and Rlimit is 4.7 Ω.

The highest possible continuous load current is the current through  $R _ { l m i t }$  (ignoring IZT). The limiting case for continuous draw will occur when the capacitor voltage is at its lowest value, or 14 volts.

I= Vcap −V Z R I= 14 V −12 V mt 4.7Ω

 $I = 4 2 6 \, \mathrm { m A }$  (actually a few mA less due to  $I _ { Z T }$ )

The highest peak current through the Zener diode is found at the maximum capacitor voltage and assumes no current is drawn by the load.

---


## PDF Page 110

Similarity: 85.74%

### PyMuPDF4LLM

circuit “programs” the emitter current via the resistor and logic voltage.  Therefore it is fixed and stable. This process is sometimes referred to as _bootstrapping_ . It might be said that the emitter voltage is “bootstrapped” to within 0.7 volts of the logic input level, keeping it stable<sup>19</sup> . In any case, if β varies, this will cause an inverse change in _IB_ with no change in _IC_ . A negative logic PNP version is also possible and left as an exercise. 

### Example 4.4 

Determine the LED “on” current for the circuit of Figure 4.24. Assume the logic “on” voltage is 5 volts, _VLED_ = 1.8 volts and β = 100. 

We can find _IC_ directly because _IC_ ≈ _IE ._ This will be the LED current. 



<!-- Start of picture text -->
I C  = V logic − V BE<br>RE<br>I C  = 5V−0.7V<br>270Ω<br>I C  = 15.9 mA<br><!-- End of picture text -->

Note that β was not used. All it tells us is that _IB_ = 15.9 mA/100, or 159 μA. A higher β would simply lead to a lower base current. 

**_Figure 4.24_** _Circuit for Example 4.4._ 



For the sake of completeness, we might also note that 



<!-- Start of picture text -->
V CE  =  V CC  − V LED  − V R E<br>V CE  = 10 V−1.8V−4.3 V<br>V CE  = 3.9V<br><!-- End of picture text -->

Clearly, if _VCE_ is 3.9 volts, the transistor is not in saturation. 

## **The Zener Follower** 

In the prior chapter we examined a method of regulating the output voltage of a filtered full-wave rectifier through the use of a Zener diode. The downfall of that specific circuit is that it was not particularly efficient because it drew a fair amount of current even when the demand for load current was light. Using the concept of locking one voltage to another, as in the non-saturating switch, we can create a nice improvement, the Zener Follower. 

> 19 This is in reference to the old phrase “pulling yourself up by your bootstraps”. To be honest, that saying never made sense to this author and all that ever happened when I tried to do it was that my arms got tired. 

110

### Marker

circuit “programs” the emitter current via the resistor and logic voltage. Therefore it is fixed and stable. This process is sometimes referred to as bootstrapping. It might be said that the emitter voltage is “bootstrapped” to within 0.7 volts of the logic input level, keeping it stable19. In any case, if β varies, this will cause an inverse change in  $I _ { B }$  with no change in  $I _ { C } .$  A negative logic PNP version is also possible and left as an exercise.

## Example 4.4

Determine the LED “on” current for the circuit of Figure 4.24. Assume the logic “on” voltage is 5 volts,  $V _ { L E D } \! = \! 1 . 8$  volts and  $\beta = 1 0 0$ .

Figure 4.24 Circuit for Example 4.4.

+10 V

We can find  $I _ C$  directly because  $I _ C \approx I _ E$ . This will be the LED current.

I C = V logic−V BE R I C = 5V−0.7 270Ω V  $I _ C = 1 5 . 9 \text { m A }$  - - logic input

Note that β was not used. All it tells us is that IB = 15.9 mA/100, or 159 μA.

270

A higher β would simply lead to a lower base current.

For the sake of completeness, we might also note that

 $V _ { C E } = V _ { C C } - V _ { L E D } - V _ { R E }$  0 V CC  $V _ { C E } = 1 0 \text { V } - 1 . 8 \text { V } - 4 . 3 \text { V }$   $V _ { C _ E } = 3 . 9 \text { V }$ 

Clearly, if VCE is 3.9 volts, the transistor is not in saturation.

## The Zener Follower

<span id="page-109-0"></span>In the prior chapter we examined a method of regulating the output voltage of a filtered full-wave rectifier through the use of a Zener diode. The downfall of that specific circuit is that it was not particularly efficient because it drew a fair amount of current even when the demand for load current was light. Using the concept of locking one voltage to another, as in the non-saturating switch, we can create a nice improvement, the Zener Follower.

19 This is in reference to the old phrase “pulling yourself up by your bootstraps”. To be honest, that saying never made sense to this author and all that ever happened when I tried to do it was that my arms got tired.

---

