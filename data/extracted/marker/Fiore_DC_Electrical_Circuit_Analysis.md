

# PDF Page 1

DC Electrical Circuit Analysis A Practical Approach

|     |      | III     |
|-----|------|---------|
| I   | I CO |         |
| i i |      | - 7 I I |

| I | I | I | I I I I |
|---|---|---|---------|
|---|---|---|---------|

---


# PDF Page 2

2

---


# PDF Page 3

## DC Electrical Circuit Analysis

A Practical Approach

by

James M. Fiore

Version 1.0.14, 11 December 2025

---


# PDF Page 4

This DC Electrical Circuit Analysis, by James M. Fiore is copyright James M. Fiore, and released under the terms of a Creative Commons license:

This work is freely redistributable for non-commercial use, share-alike with attribution Device data sheets and other product information are copyright by their respective owners and have been obtained through publicly accessible manufacturer's web sites.

Published by James M. Fiore via dissidents

ISBN13: 978-1654515478

For more information or feedback, contact:

James Fiore, Professor Emeritus oer@jimfiore.org jfiore@mvcc.edu

For the latest revisions, related titles, and links to low cost print versions, go to:

www.mvcc.edu/jfiore or my mirror sites www.dissidents.com and www.jimfiore.org

YouTube Channel: Electronics with Professor Fiore

Cover art, Chapman's Contribution, by the author

---


# PDF Page 5

## Preface

Welcome to DC Electrical Circuit Analysis, an open educational resource (OER). The goal of this text is to introduce the theory and practical application of analysis of DC electrical circuits. It is offered free of charge under a Creative Commons non-commercial, share-alike with attribution license. For your convenience, along with the free pdf and odt files, print copies are available at a very modest charge. Check my web sites for links.

This text is based on the earlier Workbook for DC Electrical Circuits, which it replaces. The original expository text has been greatly expanded and includes many examples along with computer simulations. For the convenience of those who used the Workbook, many of the problem sets are the same, with some re-ordering depending on the chapter.

The text begins with coverage of scientific and engineering notation along with the metric system. Also included is a discussion of the scientific method, the underpinning of our entire system of investigation and technology. From there, basic concepts and quantities are introduced such as charge, current, energy, power and voltage. Subsequent chapters introduce resistance, series circuits, parallel circuits and series-parallel circuits. The text continues with chapters covering network theorems, more advanced techniques such as nodal and mesh analysis, and finally finishes with introductions to capacitors, inductors and magnetic circuits. The companion AC Electrical Circuit Analysis text picks up after this point. Each chapter begins with a set of learning objectives and concludes with practice exercises that are generally divided into four major types: analysis, design, challenge and simulation. Many SPICE-based circuit simulators are available, both free and commercial, that can be used with this text. The answers to most odd-numbered exercises can be found in the Appendix. A table of standard resistor sizes is also in the Appendix, which is useful for real-world design problems. Finally, the Appendix includes a section reviewing simultaneous equation solutions. If you have any questions regarding this text, or are interested in contributing to the project, do not hesitate to contact me.

This text is part of a series of OER titles in the areas of electricity, electronics, audio and computer programming. It includes three other textbooks covering semiconductor devices, operational amplifiers, and embedded programming using the C language with the Arduino platform. There is a text covering AC electrical circuits similar to this one, and also seven laboratory manuals; one for each of the five texts plus individual titles covering computer programming using the Python language, and the science of sound. The most recent versions of all of my OER texts and manuals may be found at my MVCC web site as well as my mirror site:

www.dissidents.com

This text was created using several free and open software applications including Open Office, Dia, SciDAVis, and XnView.

Special thanks to the following individuals for their efforts in reviewing and proofreading the DC and AC Electrical Circuit Analysis texts: Glenn Ballard, John Markham, João Nuno Carvalho, Mark Steffka and Jim Noon.

---


# PDF Page 6

For Those Without and Those Within

6

“All we can do...is to run over several instances, and examine carefully the principle, which binds the different thoughts to each other, never stopping till we render the principle as general as possible.” — David Hume, An Enquiry Concerning Human Understanding (1748)

---


# PDF Page 7

## Table of Contents

| Chapter 1: Fundamentals                         | 10 |
|-------------------------------------------------|----|
| 1.0 Chapter Objectives                          | 10 |
| 1.1 Introduction                                | 10 |
| 1.2 Significant Digits and Resolution           | 11 |
| 1.3 Scientific and Engineering Notation         | 14 |
| 1.4 The Metric System                           | 16 |
| 1.5 The Scientific Method.                      | 18 |
| 1.6 Critical Thinking                           | 21 |
| 1.7 RoHS                                        | 24 |
| Summary                                         | 25 |
| Exercises                                       | 26 |
| Chapter 2: Basic Quantities                     | 30 |
| 2.0 Chapter Objectives                          | 30 |
| 2.1 Introduction                                | 30 |
| 2.2 An Atomic Model                             | 30 |
| 2.3 Charge and Current                          | 34 |
| 2.4 Energy and Voltage                          | 36 |
| 2.5 Power and Efficiency                        | 39 |
| 2.6 Energy Cost and Battery Life                | 42 |
| 2.7 Resistance and Conductance                  | 47 |
| 2.8 Instrumentation and Laboratory              | 63 |
| Summary                                         | 67 |
| Exercises                                       | 68 |
| Chapter 3: Series Resistive Circuits            | 74 |
| 3.0 Chapter Objectives                          | 74 |
| 3.1 Introduction                                | 74 |
| 3.2 Conventional Current Flow and Electron Flow | 74 |
| 3.3 The Series Connection                       | 75 |
| 3.4 Combining Series Components                 | 77 |
| 3.5 Ohm's Law                                   | 78 |
| 3.6 Kirchhoff's Voltage Law                     | 82 |
| 3.7 Series Analysis                             | 83 |
| 3.8 Potentiometers and Rheostats                | 92 |
| Summary                                         | 96 |
| Exercises                                       | 97 |

---


# PDF Page 8

| Chapter 4: Parallel Resistive Circuits           | 110 |
|--------------------------------------------------|-----|
| 4.0 Chapter Objectives                           | 110 |
| 4.1 Introduction                                 | 110 |
| 4.2 The Parallel Connection                      | 111 |
| 4.3 Combining Parallel Components                | 111 |
| 4.4 Kirchhoff's Current Law                      | 115 |
| 4.5 Parallel Analysis                            | 117 |
| 4.6 Current Limiting: Fuses and Circuit Breakers | 125 |
| Summary                                          | 127 |
| Exercises                                        | 128 |
| Chapter 5: Series-Parallel Resistive Circuits    | 138 |
| 5.0 Chapter Objectives                           | 138 |
| 5.1 Introduction                                 | 138 |
| 5.2 Series-Parallel Connections                  | 139 |
| 5.3 Simplifying Series-Parallel Components       | 139 |
| 5.4 Series-Parallel Analysis                     | 143 |
| Summary                                          | 155 |
| Exercises                                        | 157 |

| Chapter 6: Analysis Theorems and Techniques         | 170 |
|-----------------------------------------------------|-----|
| 6.0 Chapter Objectives                              | 170 |
| 6.1 Introduction                                    | 170 |
| 6.2 Source Conversions                              | 171 |
| 6.3 Superposition Theorem                           | 177 |
| 6.4 Thévenin's Theorem                              | 181 |
| 6.5 Norton's Theorem                                | 187 |
| 6.6 Maximum Power Transfer Theorem                  | 188 |
| 6.7 Delta-Y Conversions                             | 191 |
| Summary                                             | 197 |
| Exercises                                           | 199 |
| Chapter 7: Nodal & Mesh Analysis, Dependent Sources | 214 |
| 7.0 Chapter Objectives                              | 214 |
| 7.1 Introduction                                    | 214 |
| 7.2 Nodal Analysis                                  | 215 |
| 7.3 Mesh Analysis                                   | 229 |
| 7.4 Dependent Sources                               | 238 |
| Summary                                             | 243 |
| Exercises                                           | 244 |

---


# PDF Page 9

| Chapter 8: Capacitors                                 | 260 |
|-------------------------------------------------------|-----|
| 8.0 Chapter Objectives                                | 260 |
| 8.1 Introduction                                      | 260 |
| 8.2 Capacitance and Capacitors                        | 261 |
| 8.3 Initial and Steady-State Analysis of RC Circuits  | 272 |
| 8.4 Transient Response of RC Circuits                 | 274 |
| Summary                                               | 285 |
| Exercises                                             | 287 |
| Chapter 9: Inductors                                  | 294 |
| 9.0 Chapter Objectives                                | 294 |
| 9.1 Introduction                                      | 294 |
| 9.2 Inductance and Inductors                          | 295 |
| 9.3 Initial and Steady-State Analysis of RL Circuits  | 303 |
| 9.4 Initial and Steady-State Analysis of RLC Circuits | 306 |
| 9.5 Transient Response of RL Circuits                 | 307 |
| Summary                                               | 317 |
| Exercises                                             | 318 |
| Chapter 10: Magnetic Circuits and Transformers        | 324 |
| 10.0 Chapter Objectives                               | 324 |
| 10.1 Introduction                                     | 324 |
| 10.2 Electromagnetic Induction.                       | 325 |
| 10.3 Magnetic Circuits                                | 329 |
| 10.4 Transformers                                     | 342 |
| Summary                                               | 348 |
| Exercises                                             | 350 |

## Appendices

| A: Standard Component Sizes                             | 355 |
|---------------------------------------------------------|-----|
| B: Methods of Solution of Linear Simultaneous Equations | 356 |
| C: Equation Proofs                                      | 361 |
| D: Answers to Selected Odd-Numbered Problems            | 363 |
| E: Base Units                                           | 373 |
| F: Appropriate Commentary                               | 374 |

---


# PDF Page 10

## 1 Fundamentals

## 1.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Describe significant digits and resolution.  
• Express and compute numeric values using scientific and engineering notation.  
• Describe the metric system and detail its advantages.  
• Define the scientific method.  
• Give examples of cognitive biases and logical fallacies that affect critical thinking.  
• Describe the RoHS directive.

## 1.1 Introduction

## A Little Background and Perspective

This text focuses on the analysis of DC (direct current) electrical circuits. It assumes no prior knowledge of electrical quantities, systems or circuit theory. As with any new endeavor, it is important to define the terminology and tools to be used at the outset. We shall be examining the basic electrical quantities, their relationships, proper terminology, and a variety of analysis techniques and theorems that have broad application in the field. In this regard, our analytical “tools” are the appropriate mathematics and standards, and the scientific method, which are detailed in this chapter. The definition of specific electrical quantities and their relationships begins in Chapter Two. Various analysis techniques and theorems are detailed in subsequent chapters.

The initial research into electricity occurred in the late eighteenth and early nineteenth centuries by individuals such as Alessandro Volta, André-Marie Ampère, Michael Faraday and Georg Ohm. This work was expanded later in the nineteenth century by Gustav Kirchhoff, James Clerk Maxwell, Léon Charles Thévenin and others. The late 1800s and early 1900s saw the practical application of electrical theory to solve practical problems (i.e., the field of electrical engineering). Perhaps the two names most associated with this period are Thomas Edison and Nikola Tesla. Numerous other individuals made contributions as well, eventually leading to the age of electronics, fully coming into its own by the mid-twentieth century with the introduction of solid state devices such as the bipolar junction transistor. The pace of these developments has been quite rapid. For example, a little over a century ago the average person did not have ready access to something as simple as a modern flashlight. To put this into perspective, if we were to scale all of human history from the emergence of modern homo sapiens to today into a single year; radio, television, digital computers and all the rest would show up only within the last couple of hours before midnight on the last day of the year.

---


# PDF Page 11

At this point we need to distinguish between electricity and electronics. The term electricity tends to refer to the general relationships between electrical quantities such as voltage and current. In practical use, an electrical system tends to refer to a system where electrical energy is used directly to perform some manner of physical work. Examples include commercial and residential wiring systems for lighting, heating and the like. Electrical power generation and transmission would normally fall into this category, such as the high voltage transmission line seen in Figure 1.1.

In contrast, electronic systems, or simply electronics, tends to refer to systems where electrical signals are used to represent, store and/or manipulate some kind of information. This runs the gamut from radio and television to computing devices, cell phones, non-acoustic musical instruments, etc. Some of these applications may be obvious, where the individual interacts directly with the device such as a cell phone or tablet. On the other hand, the human interaction may be minimal such as with the engine management system of a modern car. A good example of a modern device packed with electronics is the DSLR, or Digital Single Lens Reflex camera. These devices include numerous electronic sensors and actuators to adjust to ambient light, for automatic focus, and the like. An example is shown in Figure 1.2. The usage and scale of power transmission lines versus digital cameras may seem to be wildly separated but, ultimately, they are both made possible by the application of the basic laws of electrical circuit theory.

Another good example of the shear scale of difference is to look at a single electrical device such as a DC motor. Figure 1.3 shows a simple DC hobby motor, the kind of device that might be used for a motorized toy. This device runs on 12 volts, as available from a battery, and draws only a few hundredths of an amp of current (to put this in perspective, the typical old-fashioned incandescent light bulb draws between one half and one amp of current from a 120 volt socket).

Compare this to the industrial DC motor seen in Figure 1.4. This is a 4000 horsepower motor used to reduce eight inch thick copper slabs down to ½ inch thickness. It draws 4680 amps maximum at 700 volts. It clearly dwarfs the technician standing nearby.

Now that we have a little background and perspective, it's time to look at mathematics, specifically, how we represent and manipulate values that may be very, very large or very, very small, all while keeping appropriate accuracy.

## 1.2 Significant Digits and Resolution

A key element of any measurement or derived value is the resulting resolution. Resolution refers to the finest change or variation that can be discerned by a measurement system. For digital measurement systems, this is typically the last or

Figure 1.1 345,000 volt transmission lines.

Figure 1.2

A digital SLR camera.

Figure 1.3

A DC hobby motor.

---


# PDF Page 12

lowest level digit displayed. For example, a bathroom scale may show weights in whole pounds. Thus, one pound would be the resolution of the measurement. Even if the scale was otherwise perfectly accurate, we could not be assured of a person's weight to within better than one pound using this scale as there is no way of indicating fractions of a pound.

Related to resolution is a value's number of significant digits. Significant digits can be thought of as representing potential percentage accuracy in measurement or computation. Continuing with the bathroom scale example, consider what happens when weighing a 156 pound adult versus a small child of 23 pounds. As the scale only resolves to one pound, that presents us with an uncertainty of one pound out of 156 for the adult, but a much larger uncertainty of one pound out of 23 for the child. The 156 pound measurement has three significant digits (i.e., units, tens and hundreds) while the 23 pound measurement has but two significant digits (units and tens).

In general, leading and trailing zeroes are not considered significant. For example, the value 173.58 has five significant digits while the value 0.00143 has only three significant digits (the “143” portion) as does 0.000000143. Similarly, if we compute the value 63/3.0, we arrive at 21, with two significant digits. If your calculator shows 21.0 or 21.00, those extra trailing zeroes do not increase accuracy and are not considered significant. An exception to this rule is when measuring values in the laboratory. If a high resolution voltmeter indicates a value of, say, 120.0 volts, those last two zeroes are considered significant in that they reflect the resolution of the measurement (i.e, the meter is capable of reading down to tenths of volts).

When performing calculations, the results will generally be no more accurate than the accuracy of the initial measurements. Consequently, it is senseless to divide two measured values obtained with three significant digits and report the result with ten significant digits, even if that's what shows up on the calculator. The same would be true for multiplication. For these sorts of calculations, we can't expect the result to be any better than the “weakest link” in terms of resolution and resulting significant digits. For example, consider the value 3.5 divided by 2.3. Both of these values have two significant digits. Using a standard calculator, we find an answer of 1.52173913. The result has nine significant digits implying much greater accuracy and resolution than we started with, and thus is misleading. To two significant digits, the answer would be rounded to 1.5. On a long chain of calculations it may be advisable to round the intermediate results to a further digit and then round the final answer as indicated previously. This will help to mitigate accumulated errors.

When it comes to addition and subtraction, the larger value will tend to indicate the number of significant digits available, particularly in the laboratory. This is due to the resolution of the measurement (that is, its finest digit). For example, suppose we have to add two distances. We drive a car from a parking lot to its exit, a distance we record with a tape measure as being 51.17 feet. We then drive from the exit to the next city, which the car's odometer records as being 60.0 miles. Is it fair to say the

Figure 1.4

An industrial DC motor.

---


# PDF Page 13

total distance is 60 miles plus 51.17 feet? No, it is not. Why? Because we cannot expect the car's odometer to be accurate to within 0.01 feet, like the tape measure. In fact, the odometer is reading out a value with one-tenth mile resolution. One-tenth of a mile is 528 feet, or more than ten times the entire measurement given by the tape. We would simply ignore the tape measurement because it is smaller than the resolution of the odometer. The proper result is 60.0 miles. Now in contrast, if the tape measure had indicated 552.7 feet, or slightly more than 0.1 miles, we could safely say the total distance was 60.1 miles, rounding the result to finest resolution digit of the more coarsely measured value. Of course, this example is a bit contrived but it is designed to show the limitations of measurement devices. It is also complicated by the fact that we are using using USA customary unit (miles, feet), complete with their odd conversion factors. Fortunately, virtually all current work in science and technology uses the much simpler metric system, which we will be examining shortly.

## In summary,

• When multiplying and dividing, the value with the least number of significant digits indicates the number of significant digits in the result.  
• When adding and subtracting, the value with the least resolution (i.e., the most coarse) will set the limit of resolution in the result.

## Example 1.1

Determine the number of significant digits in the following values.

A. 12.6 B. 0.0034 C. 43.001 D. 5400

## Answers:

A. All three digits are significant.

B. Two. Only the 3 and 4 count because leading zeroes are not significant.

C. Five. Embedded zeroes are significant.

D. Two. Trailing zeroes are not generally considered significant.

---


# PDF Page 14

Perform the following computations, leaving the answer with the appropriate number of significant digits.

A. 55 ∙ 10.1 B. 2312.5 / 16.2 C. 1756.2 + 345.1 D. 750.2 − 0.004

Answers:

A. 555.5 which rounds to 560 (55 has only two significant digits). B. 142.7469136... which rounds to 143 (16.2 has three significant digits). C. 2101.3 (both values have resolution to tenths place). D. 750.2 (do not extend the answer beyond the more coarse resolution of tenths place).

## 1.3 Scientific and Engineering Notation

Scientific and engineering notations are ways to express numbers without a lot of trailing or leading zeroes. They also simplify calculations. Before going any further, it would be a good idea to obtain a proper scientific calculator, such as the ones shown in Figure 1.5. The simplest can be had for \$10 to \$20, while more powerful graphing types will run ten times as much (although good buys can often be found on the used market). Some of the brands to consider are Casio, Sharp and Texas Instruments. If you plan to continue study into AC electrical circuits, it would be wise to make sure the calculator can solve simultaneous equations with complex coefficients.

Figure 1.5

Scientific calculators.

The idea behind scientific notation is to represent the value in two parts: a precision portion, or mantissa; and the magnitude, a power of ten called the exponent. Thus, 360 can be written as 3.6 times 100, or 3.6 ∙ 102 , where 3.6 is the mantissa and 2 is the exponent. Similarly, 0.00275 can be written as the value 2.75 times 0.001, or 2.75 ∙ 10−3 . As the base of the exponent is always 10, a more compact form replaces “∙ 10” with “E”. Thus, these two values can be written as 3.6E2 and 2.75E−3. When adding or subtracting values in this form, the first step is to make sure that all of the values have the same exponent. Then, the precision portions are simply added together. Thus, 3.6E2  $+ \, 1 . 1 \mathrm { E 2 }$  is equal to 4.7E2. Similarly,  $3 . 6 \mathrm { E 2 } + 5 \mathrm { E 1 }$  is converted as 3.6E2 + 0.5E2 yielding 4.1E2. Alternately, it can be converted as 36E1 + 5E1 yielding 41E1 (the same answer, or 410 in ordinary form). Where this notation is

---


# PDF Page 15

particularly useful is when multiplying or dividing. For multiplying, multiply the mantissas and add the exponents. For dividing, divide the mantissas and subtract the exponents. For example, multiply 20000 by 360000. This is equivalent to 2E4 times 3.6E5. The result is 7.2E9 (i.e., 7200000000). Similarly, dividing the value 0.006 by 50000 yields 6E−3 divided by 5E4, or 1.2E−7 (or in ordinary form 0.00000012). Notice the cumbersome and error-prone quantities of trailing and leading zeroes in these examples when using ordinary form. With scientific notation, we no longer have to deal with them.

Engineering notation is the same as scientific notation with the caveat that the exponent must by a multiple of 3. Thus, 390000 would be written as either 390E3 or possibly as 0.39E6. Each multiple of 3 has a name and abbreviating letter to make the written representation even more compact. You are probably already familiar with many of them. For example, 103 or 1000, is kilo which is abbreviated as k. Also, 106 , or one million, is Mega, and abbreviated M (note capital letter).

| Exponent | Name  | Abbreviation        |
|----------|-------|---------------------|
| 12       | Tera  | T                   |
| 9        | Giga  | G                   |
| 6        | Mega  | M                   |
| 3        | kilo  | k                   |
| −3       | milli | m (note lower case) |
| −6       | micro | μ (Greek letter mu) |
| −9       | nano  | n                   |
| −12      | pico  | p                   |

Figure 1.6

Common engineering notation prefixes and abbreviations.

A partial list of exponents, their names, and abbreviations is shown in Figure 1.6. There are standards for both larger and smaller exponents, but this table is something that should be committed to memory as they are in wide use.

## Example 1.3

Convert the following into engineering notation using appropriate prefixes.

A. 2100 grams  
B. 0.005 meters  
C. 32,000,000 bits per second (bps)  
D. 0.0000741 seconds

---


# PDF Page 16

Answers:

A. 2.1 kilograms (2.1 kg) B. 5 millimeters (5 mm) C. 32 Megabits per second (32 Mbps) D. 74.1 microseconds (74.1 μs)

Notice that the final answers are much more compact and less error prone.

After some initial effort, certain common shortcuts will become second nature. For example (and keeping it generic), micro times kilo will yield milli (i.e., millionths times thousands yields thousandths). Similarly, the reciprocal of kilo is milli and the reciprocal of micro is Mega. Further, milli divided by kilo yields micro, Mega divided by kilo yields kilo, and so on. Gaining facility with these kinds of shortcuts will allow you to make estimates in your head very quickly, a much desired skill.

## 1.4 The Metric System

In order to make consistent measurements of physical phenomena, some system of measurement needs to be standardized. While almost any scheme can be made to work, some systems are more logical and easier to deal with than others. The current standard in the world of science and technology is the metric system, or more properly, the International System of Units (abbreviated SI, from the French Système International). This standard has found wide adoption across the globe and is the system used by roughly 95% of the human population. This is in contrast to the system of USA customary units which is based on a prior system of units originating in England. It should be noted that the USA, comprising some 5% of the global population, is the only country of reasonable economic power left that has not adopted the metric system for general use. This is only true in the consumer realm though as virtually all scientists, engineers and technicians in the USA routinely use the metric system1 . Even many products built and sold in the USA use metric components internally; it's just not noticed by the consumer.

<span id="page-15-0"></span>Why has the metric system seen such wide adoption compared to USA customary units? The simple answer is because it is an easier system to learn and manipulate. First, a main strength of the metric system is that everything is based on powers of ten. Second, customary units often consist of many different variations on a single parameter while the metric system uses just a single parameter. For example, consider the measurement of length. For human-size lengths we might measure something in inches or feet. If it's a bit larger we might use yards. If it's even farther, we would use miles. In the metric system there is just one unit for length and that's 1 It is also true of consumers who buy soda and similar beverages that are routinely sold in metric two or three liter bottles. Go figure.

---


# PDF Page 17

the meter (roughly 39.37 inches). If we want to talk about particularly small or large values we would simply add our engineering notation prefixes to come up with millimeters or kilometers for everyday conversion (although if a value happened to be particularly large or small we would say something like 2.3E9 meters).

But customary units complicate the system even more because the various versions of a parameter are usually not based on a power of ten. For example, there are 12 inches in a foot and 5280 feet in a mile. This is further complicated by the fact that there is more than one kind of mile (the common statute mile is 5280 feet but the nautical mile is roughly 6076 feet). Similarly, if we measure the weight of something we could use ounces, pounds and tons (more than one kind), and again, the conversion factors are not convenient (16 ounces to the pound, 2000 pounds to the common ton).

These odd conversion factors unnecessarily complicate matters. For example, suppose we have a length measurement of 2 feet, 8 ½ inches and we need to multiply this by a factor of 3. Multiplying each part by three yields 6 feet, 25 ½ inches, but that needs to be simplified to 8 feet, 1 ½ inches. This extra step can be avoided if we base everything on powers of ten.

For individuals only familiar with USA customary units, the ease of the metric system can be illustrated with currency. USA currency is, in effect, metric: 100 cents make up one dollar. Simply imagine how difficult it would be if, instead of cents, a dollar consisted of 13 flarkneks and 85 dollars made up a skroon. Further, imagine you decide to buy a new computer that costs 21 skroon, 10 dollars and 12 flarkneks. Now compute the total with a 6.5% local tax rate. Will 22 skroon be enough? What's the change? Ouch! It's not impossible but it's extra error prone work. That's precisely the issue with feet, miles, ounces, pounds, pints, gallons and so on.

In the metric system typically we use the MKS variation: meters for length or distance, kilograms for mass and seconds for time. Further, we typically use liters for volume (liquid measure) and Celsius (AKA Centigrade) for temperature, although it is sometimes more convenient to use the absolute temperature scale of kelvin. Fortunately, the thermal energy indicated by a one degree Celsius change is identical to that for kelvin. The two schemes only differ in their zero reference point (absolute zero for kelvin and the point at which water freezes for Celsius).

As virtually all of the calculations presented in this text are metric, there is little need to concern ourselves with conversions back and forth between the two systems. Indeed, if the USA were to finally make the switch to metric, no one would ever need to concern themselves with conversions, with the possible exception of historians, and perhaps people trying to recreate old family recipes and the like.

Sometimes, careless people tend to think of units of measure as an afterthought. Don't get caught in this trap. Failure to pay attention to proper units can have catastrophic results. One example is the Mars Climate Orbiter. In 1999 this mission

---


# PDF Page 18

to study the planet Mars suffered a spectacular failure. A subcontractor had used USA customary units for its software which then fed values to other systems that were expecting metric/SI units (as specified in the system contract). The result was the destruction of the orbiter as it attempted orbital insertion. The cost of the mission was nearly \$330 million, completely wasted.

A table of commonly used quantities, their SI units and typical equivalents is shown in Figure 1.7. Further details on units can be found in Appendix E.

| Quantity (abbreviation) | Unit (abbreviation)        | Approximate Equivalent                          | Figure 1.7 Common quantities, SI units                                                    |
|-------------------------|----------------------------|-------------------------------------------------|-------------------------------------------------------------------------------------------|
| Length (l)              | meter (m)                  | 1 m ≈ 39.37 inches                              | and equivalents.                                                                          |
| Mass (m)                | kilogram (kg)              | 1 kg ≈ 2.2 pounds (on Earth)                    | Note: As a general rule, when                                                             |
| Time (t)                | second (s)                 | NA                                              | units are abbreviated they are capitalized. When they are spelled out they are treated as |
| Force (F)               | newton (N)                 | 1 N ≈ 0.225 pound-force                         |                                                                                           |
| Energy (w)              | joule (J)                  | 3.6E6 J ≈ 1 kWh                                 | common nouns and therefore not capitalized, even when named in honor of someone (an       |
| Power (P)               | watt (W)                   | 746 W ≈ 1 horsepower                            |                                                                                           |
| Temperature (T)         | kelvin (K) or Celsius (°C) | Fahrenheit = 32 + 9/5 ∙ °C kelvin = °C + 273.15 | exception being some temperature scales).                                                 |

| Electric Charge (Q) | coulomb (C) | NA |
|---------------------|-------------|----|
| Current (I)         | amp (A)     | NA |
| Voltage (V or E)    | volt (V)    | NA |

## 1.5 The Scientific Method

The scientific method is a means of uncovering and explaining physical phenomena. It relies on observation and logical reasoning to achieve insight into the actions and relations of the phenomena, and a means of relating it to similar items. The method starts with observations and measurements. Based on these and background knowledge such as mathematics, physics, the behavior of similar phenomena, and so on, a tentative explanation, or hypothesis, is derived. The hypothesis is then tested using experimental or field data. The precise nature of the tests depend on the area of study, but the idea will always be the same: namely to see if the predictions of the hypothesis are borne out under alternate applicable conditions or data sets. A proper hypothesis must be testable and falsifiable. That is, the hypothesis must be able to be proven wrong by subsequent observation. If it is not, then the hypothesis is better classified as philosophy. For example, Newtonian gravitation could be proven false by letting go of a suspended hammer and watching it remain motionless or fall upwards, rather than fall down toward the Earth. Similarly, Evolution could be proven false by the discovery of “fossil rabbits in the Precambrian”, to quote famous

---


# PDF Page 19

biologist J. B. S. Haldane (Haldane was being somewhat snippy, but in general, he meant anything that would be clearly out of the expected time-line, in this case a small mammal predating even the most simple creatures with backbones).

A hypothesis is tested by repeated cycles of prediction, observation and measurement, and also subject to peer review, that is, the critique of others in the field of study who may point out inconsistencies in the explanations or logic, errors in experimental design, and so on. This cycle continues until the weight of data and scientific opinion elevates the hypothesis to a theory. One might say that a theory is a hypothesis that has withstood the rigors of the scientific method. This cycle was well expressed by the Marquise du Châtelet2 . She explained hypotheses as “probable propositions”. While it would only take one observation to falsify a hypothesis, several would be required to vindicate it: “each non-contradictory result would add to the probability of the hypothesis and ultimately…we would arrive at a point where its ‘certitude’ and even its ‘truth’, was so probable that we could not refuse our assent”.

It is important to note that the scientific usage of the word theory is entirely different from its popular usage, which is perhaps closer to “hunch” or “seat-of-the-pants guess”. Also, a scientific theory is not true in the same sense as a fact. Facts come in three main varieties: direct observations, indirect observations and those that may be logically deduced. A direct observation is something that you have measured yourself, such as noting the time it takes for a ball to reach the ground when released from a given height. An indirect observation is something that may be inferred from other known quantities or proper historical data, such as “George Washington was the first president of the United States of America”. An example of the third variety would be “If x is an even integer larger than four and smaller than eight, then x must be six”. At first glance, it may seem that facts are highest on the pecking order, but scientific theories are much more useful than facts because isolated facts have very little predictive capacity. It is the predictive and explanatory ability of theories that make them so powerful.

Consider the following. Suppose you hold out a stone at arm’s length and let go. It drops to the ground. That’s a fact. You saw it happen. Unfortunately, by itself, it doesn’t tell you very much. Suppose you repeat this several times and each time the stone drops in precisely the same way as it did initially. This is beginning to get useful because you’re noticing a pattern, and patterns can be predictive. Now, suppose you pick up stones of differing sizes, say 100 grams, 200 grams, half a kilogram and a kilogram, and drop each of them in turn. You observe that they each hit the ground in the same amount of time. Further, you drop them from different heights and you notice that the higher up they are, the longer it takes for them to hit the ground, but they all take the same amount of time to reach the ground.

2

<span id="page-18-0"></span>

Du Châtelet was that most rare of 18th century women: a mathematician and physicist. She translated Newton’s Principia Mathematica into French and was a companion of Voltaire. Unfortunately, after an affair with the poet Jean François de Saint-Lambert in her early 40’s, she became pregnant and died six days after giving birth.

---


# PDF Page 20

You might now formulate a hypothesis: namely that the mass of a stone doesn’t have an effect on how fast it falls from a given height and that height and fall time are directly related. Your hypothesis is predictive. Although you used only four sizes of stones and a few heights, your broadened hypothesis should apply to any stone dropped from any height. So now you (and a bunch friends) starting picking up random pairs of stones and drop them from random heights, and sure enough, you see the same effect again and again. If you do this enough and it is continually verified without exception, you might even make a “law of falling stones”, particularly if you were able to quantify the times and heights through careful measurement and reduce the relation to a nice formula. It is useful because you can now predict what will happen with any stone dropped from any height. But this law is rather limited. It only applies to stones because you may have noticed that stones drop much faster than pieces of cork. While you might then proceed to make a “law of falling cork”, that would unnecessarily complicate things. Instead, you could take a step back and try to figure out why stones and cork both fall, but not at the same rate. Eventually, you might discover that the difference has to do with air friction and you can now create a law governing falling bodies in a frictionless environment. That’s even more useful than the original “law of falling stones”.

But even this new and improved “law of falling bodies” doesn’t offer a lot of insight into what is really going on in the larger scheme of things. Through repeated observations and experiments this could be extended to cover not just falling bodies on the Earth, but the interactions between any bodies, including falling stones and cork on the moon, or the interaction between the Earth and the Sun, the Sun and the other planets, the Sun and other stars, and so on. What you’ll have arrived at is a full-blown theory of gravitation (Newtonian gravitation). Now that is an extremely useful tool. It helps us design airplanes, get satellites into orbit, even get people to the moon and back safely.

Thus a theory is a “best estimate so far”, a model to explain some observable aspect of the universe. It is understood that as our view of what is observable widens and our knowledge extends, so too a given theory may be refined. The Newtonian gravitation model was sufficient to describe the movements of the planets around the sun and is still used to plan the flight of spacecraft. In the early 1900’s, however, Einstein’s Theory of Relativity refined Newtonian Gravitation to include more extreme (relativistic) effects. It is important to note that we did not “throw out” Newton’s equations; rather, we now have a better understanding of the set of conditions under which they apply. While this trek towards more and more refinement is not truth in and of itself, to paraphrase the late Harvard paleontologist, Stephen Jay Gould, to ignore the weight of scientific data behind an established theory would be perverse.

---


# PDF Page 21

## 1.6 Critical Thinking: Avoiding Being Fooled

As humans, we need to recognize that we are fallible. No matter how good our intentions, we make mistakes and can be fooled. The first step toward reducing and ultimately eliminating these sources of error is to understand them. We will lump these into two broad categories: cognitive bias and logical fallacies. Understanding these will enhance our ability to think critically and avoid being fooled (or fooling ourselves).

## Cognitive Bias

A cognitive bias is an inclination toward looking at a situation in an unbalanced or unfair manner. Generally, people are not aware of these biases. One example is confirmation bias (AKA, confirmation of expected outcomes). That is, we expect (or hope) to see a certain result and thus we tend to overvalue evidence that confirms it while discounting evidence that contradicts it. One way to avoid this is through the use of a double-blind test. Suppose we wish to test a new drug to see if it is effective and safe. As we may have invested a lot of time and money developing the drug, it is only natural that we want it to work, and this may skew our analysis (unintentionally, of course). What we do is have a third party create two sets of pills; one is the drug under test and the other is a placebo (it looks like the other pill but does nothing). These sets are identified using codes known only to the third party. The sets are then given to the researchers who, in turn, give them to the patients. The important thing is that neither the patients nor the researchers know which pills are which. When the trial has run its course, the researchers (us) analyze the data to determine if any set of pills was successful. Only after the analysis is completed does the third party tell the researchers which set was real and which set was the placebo.

Another cognitive bias is the Dunning-Kruger effect, named after the two social psychologists who studied it. This states that the knowledge needed to determine if someone is competent in a certain field is competence in that same field. Thus, individuals who have low competence are not in a position to accurately evaluate their own level of competence. Consequently, these individuals often over estimate their competence. This is known as illusory superiority. To put it crudely, these individuals are too ignorant of the subject to understand just how ignorant they are. Among the highly competent, two other effects may be seen. First, the advanced individual may be keenly aware of any shortcomings or gaps in their competence and may undervalue their level as a result. Second, they may assume that their level of competence is typical, and that most people are therefore “at their level”.

It is useful to remember that in our complex and interdependent society, no one can be an expert at everything, or even at most things. Instead, it is likely that we are all largely ignorant of a majority of subjects and/or incompetent at a variety of skills.

---


# PDF Page 22

## Logical Fallacies

Logical fallacies represent faulty reasoning. They are “thinking traps” that people sometimes fall into. Familiarity with them will help reduce their occurrence. There are dozens of logical fallacies but we shall only investigate a representative few.

To help explain the process, we'll begin with a syllogism. This is, in essence, a simple argument. It starts with a major premise (a generalization) which is followed by a minor premise (a more specific statement). From these, we derive a conclusion. For example:

| All humans breathe air.        | (major premise) |
|--------------------------------|-----------------|
| Alice is a human.              | (minor premise) |
| Therefore, Alice breathes air. | (conclusion)    |

Errors can occur when either premise is false or when the conclusion does not follow (the latter being referred to as a non-sequitur). For example:

All fish live in water. Lobsters live in water. Therefore, lobsters are fish.

The problem with this is the linkage between the major and minor premises. Saying “all fish live in water” does not preclude something else (like a lobster or a sea snake or kelp) from living in water. Compare the prior example to this version:

All fish live in water.

Trout are fish.

Therefore, trout live in water.

While these examples may seem obvious, there are trickier versions. For example:

I am made of nothing but atoms.

Atoms are not alive.

Therefore, I am not alive.

Nope. Doesn't work. This error is called the fallacy of composition. Basically, it says that what is true of the parts must be true of the whole, and vice versa. It ignores the concept of emergent properties (consider the behavior of a single bird to a flock, or a single fish to a school).

The fallacy of composition can be illustrated without using a syllogism. Suppose you are in a crowded movie theater. If you stand up, you will have a better view of the screen. In contrast, it is not true that if everyone stands up, everyone will have a better view. In fact, everyone will most likely have a worse view. If one person

---


# PDF Page 23

stands, they are unique. That unique character is lost when everyone stands.

Turning to a different fallacy, the Latin phrase post hoc ergo propter hoc can be translated as “Before this, therefore because of this”. This fallacy is sometimes referred to as the post hoc fallacy or the causation fallacy. It is an error regarding causality; the assumption being that because event A occurred before event B, then event A must have caused event B. On the surface, it seems logical enough. For example, you might see a lightning strike and then hear a clap of thunder. It seems reasonable to assume that the lightning caused the thunder (generally speaking, that is the case). On the other hand, you might wake up some morning when it's dark outside. Shortly thereafter, the sun rises. Obviously, your waking did not cause the sun to rise.

Another error involves proportional contribution to an outcome. Relative size is mistakenly seen as a determiner. That is, the error assumes that only large contributors have any sway in the outcome. Basically, this fallacy proposes that if something makes up only a small percentage of the total, then its effect must be minimal. This is easily proven wrong. As an example, the atmosphere of the Earth is comprised largely of nitrogen (78%) and oxygen (21%) along with a number of trace gases such as argon, carbon dioxide and so forth. If the atmosphere was suddenly altered so that it included just 0.1% hydrogen sulfide, every human likely would be dead after their first breath of this new combination.

Along with size, there is a similar issue regarding linearity of effect. A linear function is one that can be plotted as a straight line. More to the point, if we have a linear system, then doubling an input to that system doubles its effect. To wit, if you order two pieces of pie for dessert, it will cost twice as much as one piece. The reality is that many systems do not behave in a linear fashion. Systems or relationships can be logarithmic, square law, cubic, or follow some other characteristic. For instance, the braking distance of a car does not vary linearly with its speed, it varies in accordance with the square of its speed. Therefore, if you're traveling twice as fast, it doesn't take twice as far to come to a stop, it takes four (two squared) times farther to stop. Remember this the next time you're speeding down a highway.

The next two items sometimes appear in arguments for or against a proposition. They are the excluded middle and the ad hominem. The excluded middle presents a false set of choices. Essentially, it falsely reduces the set of possible outcomes and then proceeds to disprove all but one of them. By process of elimination, the remaining outcome should be true. For example, someone might complain that a particular politician would only support a particular bill if said politician was either stupid or a communist (or a fascist, take your pick). They then show that the politician is not stupid, so by their logic the politician must be a communist. Of course, there are any number of other possible scenarios that have been excluded; for instance, the politician might have taken a hefty bribe to vote for the bill or the analysis of the bill by the complainer might be faulty.

---


# PDF Page 24

Finally, ad hominem is a Latin term meaning “to the person”. The ad hominem attempts to disprove a point by arguing against the person making a claim, not the claim itself. For example, suppose Doug makes a claim in favor of a new theory of gravity. Fran's counterargument is that Doug is an evil person because he likes to spray paint foul words on other people's pet cats, and therefore he can't be trusted. The reality is that, in spite of his proclivity for penning feline profanity, Doug's ideas regarding gravity might be spot on. Those ideas need to be addressed directly.

## 1.7 RoHS

Electrical components are not without a downside. Some devices potentially may contain hazardous substances such as toxic metals. Even if the devices are constructed and used with care, these substances can still create life cycle issues; that is, when their useful life is over, simply “throwing them away” can create environmental contamination.

In the early 2000s the European Union ratified the RoHS Directive. This stands for the Restriction of Hazardous Substances, and controls the use of several materials used in the construction of electrical and electronic systems. These materials include lead, mercury, cadmium, hexavalent chromium (used in chrome plating), and other specific chemicals such as certain flame retardants and plasticizers. The RoHS Directive specifies the amount of these materials allowed in any homogeneous material that makes up the device or product. Homogeneous materials, are, in essence, the smallest parts that could be separated mechanically. Examples would be items such as a machine screw, the toggle lever of a switch, or the magnet of a loudspeaker. Each of these items must individually meet the limits set by the directive. Most of these substances have limits of 1000 ppm (parts per million) although cadmium (used in rechargeable Ni-Cd batteries and certain light detectors) has a limit of 100 ppm.

The RoHS Directive has been updated periodically. The third variation (RoHS 3) became effective in the summer of 2019. Related to RoHS is WEEE, which stands for Waste from Electrical and Electronic Equipment. This controls the recovery and recycling of these devices. Generally, products sold in the EU market must meet the WEEE requirements. Several countries outside of the EU have adopted similar requirements including Japan, China, South Korea and Turkey. The USA has not adopted RoHS per se, however, several US states have adopted “RoHS-like” requirements, including California, Colorado and New York. With increasing environmental consciousness, it is likely that more countries will adopt similar measures.

To help electronic and electrical system designers make their products meet the RoHS requirements, electrical component manufacturers often use some manner of “RoHS compliant” logo or statement on their data sheets. There is no standard for

Figure 1.8

RoHS compliance label.

2002/95/EC

IT

---


# PDF Page 25

these logos, however, a finished product will bear the standard RoHS compliance label, as shown in Figure 1.8.

## 1.8 Summary

An electrical system is one that refers to the direct use of electrical energy in terms of power generation, transmission or application. In contrast, an electronic system is one that tends to use electrical signals as a means to represent, store and manipulate information.

When measuring physical quantities and in computations, care must be taken to maintain accuracy. Of particular importance are the concepts of resolution and significant digits. Resolution refers to the finest digit place that may be discerned (e.g., tenths or hundredths place). Generally, accuracy increases with the number of significant digits used to represent a value. Leading and trailing zeroes are not considered significant, the exception being trailing zeroes as reported by a measurement device such as a digital multimeter. In computations, results can be no more accurate or have greater resolution than the original values being manipulated. Thus, if the division of two values, each with three significant digits, yields a calculated result with much more than three significant digits, those extra digits only lead to a false sense of accuracy and resolution. As a general rule, the results of multiplication and division will have as many usable significant digits as the least precise of the original values. For addition and subtraction, the resolution of the result can be no greater than that of the original value with the least resolution.

Scientific and engineering notations are ways of representing values in a compact and less error prone form. They consist of two parts: a mantissa consisting of the significant digits and an exponent, or power of ten, for scaling. Engineering notation further stipulates that the exponent must be a multiple of three, and these multiples use prefix names such as kilo and milli for further simplification. When multiplying or dividing values, the mantissas are multiplied (or divided) while the exponents are added (or subtracted). For addition and subtraction the values are adjusted so that they have the same exponent and the mantissas are then added or subtracted as needed.

The metric system (or SI) is a measurement system based on powers of ten. Conversions between units of the same type are no longer necessary which simplifies computations. It is a global standard that is ubiquitous in the field of science, engineering and technology.

The scientific method is a technique used to uncover the reality behind the physical world. It begins with observations of phenomena which then lead to a tentative hypothesis. The hypothesis is tested experimentally with the results either confirming or denying the hypothesis. The process is repeated creating a feedback

---


# PDF Page 26

loop. If the hypothesis is repeatedly verified and not rejected, it may be elevated to a scientific theory. It is important during this process to be aware of logical fallacies and cognitive biases that can lead to false interpretations of the experimental results.

Finally, RoHS, or the Restriction of Hazardous Substances, is a European Union directive aimed at reducing environmental contamination by restricting the use of certain substances such as lead and mercury. RoHS has a direct impact on the construction and disposal of electrical and electronic products. Other countries and states have similar directives and restrictions in place to help protect the environment.

## Review Questions

1. Describe the differences between scientific notation and engineering notation.  
2. List the terms and abbreviations (i.e, words and symbols) for engineering notation from 10−12 through 1012 .  
3. Give at least one advantage of the metric system over the customary/Imperial system of measurement.  
4. Outline the process of the scientific method.  
5. Explain the differences between a scientific theory, a hypothesis and a fact.  
6. Describe at least three examples of cognitive biases and logical fallacies.  
7. What is RoHS?

## 1.9 Exercises

## Analysis

1. Round the following to four significant digits: a) 14.5423 b) 30056  
c) 76.90032 d) 0.00084754  
2. Round the following to three significant digits: a) 354.005 b) 9100.46  
c) 1.0054 d) 0.000052753  
3. Round the following to five significant digits: a) 5.100237 b) 1020.765  
c) 1.00540 d) 0.00004578053  
4. Round the following to four significant digits: a) 5.100237 b) 1020.765  
c) 1.00540 d) 0.00004578053  
5. Convert the following to scientific notation: a) 23.61 b) 12000 c) 7632  
d) 0.00509  
6. Convert the following to scientific notation: a) 4253 b) 640000000 c) 2.03  
d) 0.00000658

---


# PDF Page 27

7. Convert the following to scientific notation: a) 41.56 b) 954000 c) 84.035  
d) 0.0001632  
8. Convert the following to scientific notation: a) 11200 b) 30000000 c) 325.2  
d) 0.00002504  
9. Convert the following to engineering notation: a) 12000 b) 470 c) 6.5  
d) 0.00198  
10. Convert the following to engineering notation: a) 3500 b) 17.9 c) 5601000  
d) 0.0000355  
11. Convert the following to engineering notation: a) 33.2 b) 313.6 c) 43000  
d) 0.000076  
12. Convert the following to engineering notation: a) 0.23 b) 76.95 c) 45500  
d) 0.00890

For problems 13 through 18 express the results using engineering notation without rounding or truncating.

13. Compute the following: a) 1.2E2 times 3.0E4 b) 5.4 times 3.1E3  
c) 6.01E3 times 2.0E−1 d) 5.3E9 times 4.1E−5  
14. Compute the following: a) 7.1E1 times 4.0E2 b) 2.32 times 5.6E3  
c) 6.01E3 times 3.0E−2 d) 5.2E5 times 8.2E−7  
15. Compute the following: a) 8.2E1 / 4E2 b) 2.42 / 2.0E3 c) 6.09E3 / 3.0E−2  
d) 9.6E5 / 3.1E−7  
16. Compute the following: a) 4.6E2 / 2.0E2 b) 2.35 / 4.0E6  
c) 5.15E4 / 3.0E−3 d) 6.8E−2 / 5.0E−4  
17. Compute the following: a) 8.2E1  $+$  4E2  $\mathrm { \ b ) } \, 2 . 4 2 + 2 . 0 E 1$   
c)  $6 . 0 9 \text { E 3 } - 3 . 0 \text { E } - 2$  d)  $9 . 6 \text { E 5 } - 5 . 1 \text { E 6 }$   
18. Compute the following: a) 4.2E3 + 9E2 b) 3.53 + 4.2E−1  
c) 1.05E−2 − 5.0E−2 d) 9.4E5 − 3.2E4

For problems 18 through 22 express the results using engineering notation with proper rounding to reflect the resulting resolution.

19. Compute the following: a)  $1 6 . 2 - 0 . 4 \, \mathrm { \ b }$   $4 3 5 6 + 3 7 8 \, \mathrm { ~ c ) } \, 0 . 0 1 2 - 0 . 0 0 5$   
20. Compute the following: a) 4.5 ∙ 43.1 b) 1201 / 23.6 c) 890.1 ∙ 0.172  
21. Compute the following: a) 51E3 ∙ 62.7E2 b) 6.733E2 / 1.01E−3  
c) 20.12E6 / 65.6E9  
22. Compute the following: a) 17.9E3 − 10.4E6 b) 81E3 + 12E3  
c)  $7 6 . 0 \text { E 3 } + 1 4 6 5$

---


# PDF Page 28

For problems 23 through 26 determine the result of the computation in SI base units (meters, kilograms, seconds) with appropriate engineering notation units (kilo, milli, etc.).

23. Determine the result of 20 meters times 0.10 kilograms in kg·m.  
24. Determine the result of 34 kilometers divided by 10 millimeters.  
25. Determine the resulting velocity in m/s if a distance of 3.6 meters is covered in the space of 1.2 milliseconds.  
26. Determine the result of 24 μs divided by 3.0 km.

---


# PDF Page 29

## Notes

♫♫

---


# PDF Page 30

## 2 Basic Quantities

## 2.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Describe a basic, functional atomic model.  
• Describe fundamental quantities and relations including charge, current, energy, voltage, power, resistance and conductance; and perform basic computations using them.  
• Compute efficiency, energy cost, battery life and DMM accuracy.  
• Utilize the resistor color code.

## 2.1 Introduction

In this chapter we shall examine the major quantities of interest in electrical systems and describe their relationships. These include voltage, current, power, energy and resistance. We begin with basic definitions and proceed to example computations. We shall go beyond the theoretical and investigate practical aspects as found in electrical laboratories. This includes measurement devices and power sources, as well as various resistive devices. We shall examine batteries from a functional perspective, and perform computations regarding efficiency and cost of energy. We will also introduce some of the device symbols used to create electrical circuit schematics. This material presents the foundation upon which we will build circuit analysis techniques in subsequent chapters. Treat it accordingly.

## 2.2 An Atomic Model

In order to understand electrical circuit behavior we must first define what it is that we are chasing. Ultimately, electrical circuits are all about the movement of electric charge. What do we mean by charge? To answer that question, we need to come up with a usable model of an atom, in other words, a functional description of its internal structure. To be sure, atoms are far smaller than most people imagine. There are far more atoms in a gallon of water than there are gallons of water in all of the oceans, lakes and rivers of planet Earth combined. It would be pointless to ask what an atom might “look like” because its components are all smaller than the shortest wavelengths of light that humans can see. That would be a little like asking a human what a dog whistle sounds like, when in fact it's at a pitch that's higher than humans can hear. Ultimately though, all we really need is a model to explain its observed behavior.

Perhaps the most prolific model in the popular imagination is the planetary model shown in Figure 2.1, so named because it is reminiscent of simple models of our solar system. In this model, the core, or nucleus, is drawn at the center and contains positively charged protons and non-charged neutrons. Revolving around this

---


# PDF Page 31

core are negatively charged electrons, each following a nice, regular, planar path much like a planet around the sun. Unfortunately, this model is not accurate to say the least, although its popularity can sometimes lead to wildly erroneous and darkly humorous conclusions. In spite of its inaccuracy, the components (nucleus, protons, neutrons and electrons) are perfectly valid. Before we come up with a more accurate and useful model, let's take a closer look at these items.

Unlike people, all particles of a type are indistinguishable: every proton is identical to every other proton and every electron is identical to every other electron. The number of protons determine what the element is. The simplest element, hydrogen, has a single proton in its nucleus. In contrast, helium has two protons in its nucleus and copper has 29. The nucleus may also contain a number of neutrons as well (not necessarily equal to the number of protons). In any stable atom, the number of electrons will equal the number of protons. If they aren't the same, the atom is called an ion (technically, a cation has fewer electrons than protons and an anion is its opposite). With an external energy source, it is possible to separate an electron from an atom. This leaves us with an electron and an atom that now has a net positive charge. It is this ability to separate these particles, and thus separating charge, that gives rise to our concept of electricity including such items as current and voltage, as we shall see.

Most of the mass of any given atom is from the protons and neutrons. Protons and neutrons have similar masses, about 1.67E−24 grams each. The mass of an electron is roughly 2000 times smaller. The radius of a proton is approximately 0.87E−15 meters and the mean distance to the nearest electron is about 5.3E−11 meters. Therefore an electron is about 60,000 times farther away from the proton than the size of said proton. To put this into perspective, that's roughly the same as the ratio between a golf ball and a sphere with a radius of 3/4ths of a mile or 1200 meters. This would be the case for a hydrogen atom as it consists of a single proton and electron. The magnitude of this ratio is not much different for other substances, including things like diamond and quartz that are very hard and solid. If you think about that for a moment, you realize that the idea of “solidity” is in some ways an illusion because the vast majority of what we call “something” is really just empty space (like a golf ball rattling around inside a sphere that's a mile and a half wide). In reality, the feeling of solidity when you grab something with your hand is just the result of the interaction of atomic forces between your hand and the object. Indeed, if we could somehow get rid of that “empty space”, we could fit a mountain inside of a car (although it would probably require a severely upgraded suspension).

For our immediate work, perhaps the most important issue is that of charge, an essential part of the theory of electromagnetism. It was mentioned that protons are positively charged and electrons are negatively charged. What then is charge? Charge is not an obvious physical attribute like someone's height or eye color. It's closer to a behavioral characteristic. Saying a particle is charged is like saying someone has an attractive personality. The magnitude of the charge on an electron is the same as the magnitude of the charge on a proton. The only difference is the

Figure 2.1

Planetary atomic model:

Popular but sadly incorrect.

Image source (modified)

Nucl

---


# PDF Page 32

polarity: protons are positively charged while electrons are negatively charged. An important thing to remember is that particles with the same polarity repel each other while opposites attract3 .

Charge is measured in coulombs, named after Charles-Augustin de Coulomb a French physicist of the eighteenth century. The charge on a single electron is tiny, a mere 1.602E−19 coulombs. Alternately, it takes 6.242E18 electrons to create a charge of one coulomb. More on this in a moment.

One of the major issues with the planetary model is the idea that electrons whirl around the nucleus in stable, planet-like orbits. That's simply not true. First, the electron inhabits a region of 3D space and does not simply move through a plane. Second, due to the Heisenberg Uncertainty Principle, we can't precisely plot the position and trajectory of a given electron. The best we can do is make a plot of where the electron is likely to be. This is called a probability contour. To understand this concept, imagine that you could record the position of a specific electron relative to the nucleus at a specific time. A moment later you record its new position, a moment after that you record the next position, and so on for thousands of measurements. If you attempted to plot them all, you would wind up with a cloud of dots around the nucleus. This cloud is referred to as an orbital. You wouldn't know how the electron got from one position to the next but you would get a general idea of where it was likely to be. Ultimately, an orbital looks nothing like a planetary orbit.

A good analogy to an electron probability contour is the mapping of the flight of migratory birds. For example, a certain group of Canada geese might migrate from their summer range in the far north of Canada to their summer abode in the southern USA via s section of the Atlantic Flyway, perhaps through central New York State, as shown in purple, in Figure 2.2. The flyway tells you where these birds are likely to be found while migrating. If they are taking the route through central New York, at some point it is likely that any particular goose in that flock will be found near the cities of Utica, Syracuse and so forth. It is much less likely that any particular goose from that flock will be found in Ohio or New Hampshire. Texas, of course, is right out. The flyway gives a good bit of data regarding where these birds are likely to be but in no way can it predict with any accuracy precisely where any individual bird will be on a specific date, nor precisely where it will end its migration.

<span id="page-31-0"></span>Returning from our avian diversion, we note that there are several potential orbitals. Due to quantum physics, only certain orbitals are allowed. The permissible electron energy levels are first grouped into shells, then subshells and finally orbitals. It is important to remember that orbitals indicate the electron energy level. That is, a higher orbital implies a higher energy level. Further, orbitals fill in first from lowest energy level to highest energy level.

3 The obvious question might be “Why doesn't the nucleus break apart?” The answer is that the sub-atomic strong nuclear force has a greater effect at atomic distances than electromagnetism, and thus binds the protons and neutrons together in the nucleus.

Figure 2.2

Electron behavior versus

migratory birds.

Waterfowl Flyways

Figure 2.3

Electron probability contour for innermost orbital, 1s.

Image source

---


# PDF Page 33

Shells are denoted by their principal quantum number, n; 1, 2, 3, etc. The higher the number, the more subshells it can contain. Subshells are designated by letters, the first four being s, p, d, and f. Shell 1 contains only subshell s while shell 2 contains subshell types s and p. Shell 3 contains subshell types s, p and d, and so on. These subshells may also have variations within them. There is one variation on s, three variations on p, five variations on d, etc. These variations are the orbitals and each orbital can hold a maximum of two electrons.

Putting this all together, we find that the first shell can contain a maximum of two electrons: two in the single s subshell orbital (1s). The second shell can contain a maximum of eight electrons: two in the s subshell (2s) plus two in each of the three p subshell orbitals (2p). In like manner the third shell can contain a maximum of 18 electrons: two in 3s, six in 3p and two in each of the the five d subshell orbitals (3d). You can condense this into a simple formula:

Number of electrons per shell  $= 2 n ^ 2 ,$  where  $n$  is the shell number

Figure 2.3 shows the electron probability contour of the innermost orbital, namely 1s (i.e., principle quantum number 1, subshell s). As you can see, it is spherical in shape. The nucleus is located at the center, obscured here. All s orbitals are similarly spherically shaped although the internals change. 1s is the lowest energy orbital.

Orbitals are not limited to simple spherical shapes. Higher order orbitals can take on a variety of forms. Figure 2.4 shows a much more complex electron probability contour. The nucleus is situated in the center of the concentric rings. Obviously, this is nothing like the well-behaved elliptical orbits of planets around the sun (nor the paths of migratory birds, unless they are very confused).

As visually interesting as these graphics are, they are cumbersome to work with. Consequently, a more functional graphic is called for. Such a device is the Bohr model, named after Danish physicist Niels Bohr. An example is shown in Figure 2.5. It is important to understand that the Bohr model is an energy description of the atom, not an attempt to mimic its physical appearance or structure. The nucleus is placed at the center. It is surrounded by concentric rings that represent the electron shells. The higher the number, the larger the ring and the greater the energy level. If an electron were to move from a higher level to a lower level, the energy difference is radiated out. This could be in the form of heat or light. This is a point worth remembering. For example, this transition is what makes light emitting diodes (LEDs) function. The inverse is also possible, namely that by absorbing energy, an electron can move into a higher orbital. This is an equally powerful concept.

Using the Bohr model we can create diagrams to represent individual elements. For example, copper has an atomic number of 29 meaning that it has 29 protons and 29 electrons. The electron shell configuration is 2-8-18-1. That is, the first three shells are completely filled and there is a single electron in the fourth shell. The Bohr

Figure 2.4

A higher order electron probability contour.

Image source

Figure 2.5

Generic Bohr model. Image source n = 3 n = 2 n = 1 ΔE = hf Ze

---


# PDF Page 34

model for copper would simply show four rings, the first three being filled and with a single electron in the fourth ring. This is shown in Figure 2.6. In this version, the individual electrons are drawn in each shell and the atomic number is indicated at the nucleus. Again, please do not imagine this representing individual electrons orbiting the nucleus in lanes. This is an energy level depiction.

Figure 2.6 Bohr model of copper.

It is worth noting that a lone outer electron is only loosely bound to the nucleus thus making the movement of charge through said material relatively easy, given the application of some external energy source. Consequently, copper is a very good conductor. This is a characteristic shared by common metals: they are good conductors because they only have one or two loosely held electrons in their outer shell. Examples include silver, gold and aluminum (one outer electron for each, all of them being very good conductors); and iron, tin and nickel (two outer electrons for each, and this group being not quite as conductive as those in the first group).

## 2.3 Charge and Current

As already noted, charge is an attractive force. It is denoted by the letter Q and has units of coulombs. Electrons are negatively charged and protons are positively charged. All electrons and protons exhibit the same magnitude of charge, roughly 1.602E−19 coulombs. Thus, one coulomb is equivalent to the charge exhibited by approximately 1/1.602E−19, or 6.242E18 electrons. Further, opposite charges attract while like charges repel, similar to the poles of a magnet.

It is possible to move charge from one point to another. The rate of charge movement over time is called current. It is denoted by the letter I and has units of amps (or amperes)4 . One amp of current is defined as one coulomb per second.

1 amp ≡ 1 coulomb / 1 second -

<span id="page-33-0"></span>That is, one amp can be visualized as approximately 6.242E18 electrons passing 4 I stands for Intensity (of current), and was so named by André-Marie Ampère.

(2.1)

Figure 2.7

Defining current as charge flow through a wire.

---


# PDF Page 35

through a wire in a period of one second. Consider Figure 2.7. Here we have a wire with electrons flowing through it in the direction of the arrow. We cut this wire with an imaginary plane, leaving us with the highlighted disk. Now imagine that we could count the number of electrons passing through this disk over the course of one second. Because we know the charge possessed by one electron, we simply multiply the number of electrons by the charge for each to yield the total charge, and thus we arrive at the current. As a formula:

I = Q / t Where

(2.2)

I is the current in amps, Q is the the charge in coulombs, t is the time in seconds.

A common analogy for electric current is the flow of water through a pipe or river. Just as we can imagine water flow as “gallons or liters per minute”, we imagine electric current as “coulombs per second”.

## Example 2.1

In the course of one-half second, a certain battery delivers a charge of three coulombs. Determine the resulting current.

I= Q I= 3C 0.5s I= 6 A

## Example 2.2

A device delivers a current of 25 mA. Determine the charge transferred in two seconds along with the equivalent total number of electrons.

I = Q Q = I×t  $Q = 2 5 \, \mathrm { m A } \times 2 \, \mathrm { s } \quad \mathrm { f r o m }$  Definition 2.1, amp-seconds is coulombs Q = 50 mC

As one coulomb is equivalent to 6.242E18 electrons, just multiply to find the total number of electrons transferred.

---


# PDF Page 36

In sum, the larger the charge transferred within a given time period, the greater the current. Modern electrical and electronic systems might deal with currents of under a picoamp or, at the other extreme, thousands of amps. That is an astonishing range. It is roughly equivalent to a single drop of water dripping from a leaky faucet each second compared to 1000 times the flow of water over Niagara Falls.

## 2.4 Energy and Voltage

Energy is defined as the ability to do work. It is denoted by the letter W. The basic unit is the joule although other units are sometimes used (for example, the calorie or the kilowatt-hour, kWh).

If we were to move a charge from one point to another (for example, separating an electron from an atom), we would have to expend energy to do so. This is illustrated in Figure 2.8. In this Figure, we would say that B has a higher electric potential than  $A .$  In other words, there is a  $p o t e n t i a l ~ d i f f e r e n c e$  between  $B$  and 4. We refer to this change as  $v o l t a g e .$  It is denoted by the letter  $V ( \mathrm { o r }$  sometimes  $E ^ { 5 } )$  and has units of volts, in honor of Alessandro Volta. One volt is defined as one joule per coulomb.

$$1 \text { v o l t } \equiv 1 \text { j o u l e } / 1 \text { c o u l o m b } \quad ( 2 . 3 )$$

As you might guess, the bigger the charge to be moved, the greater the energy required. Expressed as a formula,

V = W / Q (2.4)

Where V is the voltage in volts, W is the energy in joules,

Figure 2.8

Defining voltage as work to move charge.

Q is the charge in coulombs.

<span id="page-35-0"></span>Unlike current, voltage always implies two points for measurement because it involves a difference. Often, one of the points is a common reference, such as earth ground or a circuit ground (i.e., chassis ground). Sometimes people will refer to a point in a circuit as having a certain voltage, as in “point X is 12 volts”. Although common in use, this is somewhat sloppy and not strictly correct. It is important to always remember that this value is relative to some reference point. As a general rule, a voltage will be denoted using the two points as subscripts, for example, VAB, that is, the voltage at point A relative to point B. If only a single subscript is used, as 5 E is used for voltage sources such as batteries. It is short for EMF, or electromotive force.

Energy

---


# PDF Page 37

in VA, then the second, or reference, point is assumed to be the system common or ground. In this case, we're referring to the voltage at point A relative to the system common point. Finally, by definition,  $V _ { A B } = V _ 4 - V _ B$  , as they have the same reference.

## Example 2.3

100 joules are expended to move a 20 coulomb charge from point A to point B. Determine the resulting voltage.

$$V _ { B A } = \frac { W } { Q }$$

$$V _ { B A } = \frac { 1 0 0 J } { 2 0 \text { C } }$$

$$V _ { B A } = 5 \mathrm { ~ V ~ }$$

Note that it is possible for a voltage to be negative. This simply means that the potential at the point of interest is less than that of the reference point. In Example 2.3 we discovered that point B is five volts above point A. We could just as easily say that point  $A$  is five volts below point  $B ,$  or  $V _ { A B } = - 5$  V. Further, we can state the difference in terms of the individual ground-referenced voltages, or  $V _ { B A } = V _ { B } - V _ { 4 }$ .

## Static Electricity and ESD

While it is obviously true that higher voltages imply higher associated energies (charge being held constant), it is not true that a particularly high voltage is necessarily lethal. This is because a very high voltage can be achieved by moving a small charge with only modest energy input. A good example of this is static electricity, so called because it is not associated with a moving current.

Static electricity is commonly generated through the triboelectric effect which involves the transfer of electrons from one material to another via physical contact such as rubbing or scraping. If said materials are good electrical insulators, charges will remain on the materials and can build to very high levels, creating a large voltage. Many plastics, such as polystyrene and polyester, are good candidates. The effect can be noticed with certain fabrics, especially under low humidity. For example, removing a polyester fleece pullover or jacket can elicit a certain crackling sound. The sliding of the fleece builds up the charge and eventually the voltage will be become so large that it will arc through the air to surrounding objects which have a lower voltage. This happens quickly over many parts of the garment, each crackle being an individual arc. In fact, if tried in darkness, it is possible to see a cascade of small sparks. This is the same phenomenon that causes a spark when you touch a car after sliding off the seat on a cold and dry winter's day, or a small shock when you touch an object (or another person) after walking across a carpet in a dry library.

---


# PDF Page 38

Anyone who has opened a box filled with polystyrene packing peanuts can attest to the troublesome nature of the triboelectric effect, as the very light peanuts can easily adhere to other objects due to the electric charge generated through their displacement. No amount of manic brushing or throwing of the pieces will reduce the effect and may, in fact, make it worse. A simple solution in some instances is to spray a fine mist of water on the packing peanuts as the water will provide a conduction path, draining off the charges. Of course, this will not be appropriate in all situations, particularly in the one shown in Figure 2.9. In the prior examples, the static voltage may be on the order of a few thousand volts but the associated energy may be just a few microjoules. In spite of the high voltage, this is not enough to kill someone. On the other hand, the same voltage achieved with a much higher charge and energy could be lethal.

Beyond its simple inconvenience and inadvertent feline entertainment capabilities, high static potential can damage sensitive electronic devices. Care must be taken to prevent the accidental buildup of damaging charges. In the electronics industry this is commonly referred to as ESD, or electrostatic discharge. Steps to reduce ESD include humidity control and the use of conductive devices such as resistive wrist straps for technicians to continually bleed off the charges, thus preventing the creation of a high static potential.

## The Height Analogy

Just as the flow of water can be seen as an analogy for electrical current, a serviceable analogy for voltage involves pressure or height. Indeed, sometimes voltage is referred to as “electrical pressure”. The height analogy ties together the concepts of voltage and energy. In this analogy, height corresponds to voltage and mass corresponds to charge.

To begin, we note that there are two kinds of energy: kinetic energy, or energy of motion; and potential energy, or energy by virtue of position. Potential energy is the product of mass, gravity and height, or w = mgh. Keeping gravity equal, we see that the more mass something has or the higher up it is, the greater its potential energy. We might think of potential energy as the object's potential to inflict damage when released.

<span id="page-37-0"></span>To illustrate, we shall call upon 18th century Scottish philosopher and noted soccer fan6 , David Hume. If a soccer ball is held stationary over Mr. Hume's head, as shown in Figure 2.10, the ball has energy by virtue of its position. Releasing the ball from the position shown will scarcely bother Mr. Hume as there is little energy associated with this position relative to the top of his noggin. In fact, he would be hard pressed to head the ball to another player. If, on the other hand, the ball were held 6 Hume, author of An Enquiry Concerning Human Understanding, died in 1776. The modern game of soccer was established in 1863. Let's not let that deter our own inquiry.

Figure 2.9

Triboelectric effect and static electricity: Cat fur meets polystyrene. Image source.

Figure 2.10

Understanding voltage:

David Hume does a header.

---


# PDF Page 39

considerably higher, its potential energy would be much greater. Therefore, the impact on Mr. Hume's head would be increased dramatically and he would have little difficulty heading the ball down field (i.e., the transformation of potential energy into kinetic energy), although the chances of him gaining a concussion are greatly increased.

Thus, we note that the height of the ball gives us some insight into its potential energy, although these terms are not synonymous. That is to say, if, instead of a soccer ball, we had used a ping-pong ball, even when dropped from an extreme height, the chances of a concussion are non-existent7 . On the other hand, if the ball had been replaced with one made of solid iron, a drop from even a modest height could render our most excellent philosopher seriously dead. So it is with voltage. If the charge associated with the voltage is small, even a relatively high voltage will not be lethal (as in the case of simple static electricity on clothing), however, if associated with a sufficiently large charge, a much lower voltage can be deadly.

## 2.5 Power and Efficiency

The terms power and energy are often used incorrectly as synonyms. Although related, they are not the same thing. As already mentioned, energy is the ability to do work. In contrast, power is the rate of energy usage. Power is denoted by the letter P and has units of watts, although other units are sometimes used such as the horsepower (1 horsepower ≈ 746 watts). One watt is defined as one joule of energy consumed per second.

1 watt ≡ 1 joule / 1 second (2.5)

As a formula,

P = W / t Where P is the power in watts, W is the energy in joules, t is the time in seconds.

(2.6)

To better understand the concept, consider for a moment a delicious peanut butter and banana sandwich. This sandwich contains a certain number of food calories, let's say 300 in total. A food calorie refers to a certain amount of energy that humans can extract from an item of food. That energy enables us to do some manner of work such as walking, swimming or just breathing. The sandwich can be seen as an energy storage medium, a battery for biological units called humans. The question

<span id="page-38-0"></span>7 The construction of the referred sentence owes a certain debt to the writing style of Mr. Hume.

---


# PDF Page 40

is, what do we do with the energy, and more to the point, how fast do we use it? For example, that sandwich might be sufficient to allow someone to run a 5k (3.1 mile) road race in 17 minutes. In contrast, it also might be sufficient to allow that same person to watch television for three hours. It's the same amount of energy being used, it's just being used at a much faster rate in the former case. That rate is power. The 5k runner has a much higher power output than the TV watcher.

Example 2.4

100 joules are consumed by a device in 0.1 seconds. Determine the power in watts and in horsepower.

P = W P = 100 J 0.1s  $P = 1 0 0 0 \, \mathrm { W }$ 

As one horsepower is approximately 746 watts, this is equivalent to

Php = 746W/hp W Php = 746W/hp 1000W  $P _ { h p } = 1 . 3 4 \text { h p }$ 

Power can also be found by multiplying a current by the associated voltage. To begin, we note the definitions of current and voltage, Equations 2.2 and 2.4 respectively, and then combine them.

$$I = \frac { Q } { \epsilon }$$

V = W Q I×V = t Q × Q W = t W

From equation 2.6, we know that P = W/t, thus P = IV. This is known as power law.

| P = I×V                    | - | - | (2.7) |
|----------------------------|---|---|-------|
| Where                      |   |   |       |
| P is the power in watts,   |   |   |       |
| I is the current in amps,  |   |   |       |
| V is the voltage in volts. |   |   |       |

---


# PDF Page 41

If a 9 volt battery delivers a current of 0.1 amps, determine the power delivered in watts.

P = I×V  $P = 0 . 1 \, \mathrm { a m p s } \times 9 \, \mathrm { v o l t s }$   $P = 0 . 9 \, \mathrm { W }$ 

## Efficiency

Efficiency is the ratio of useful output power to applied power expressed as a percentage. It is denoted by the Greek letter  $\eta$  (eta) and is always less than 100%. Expressed as a formula,

$$\eta = \frac { P _ { \max } } { P _ { \text { i n } } } \times 1 0 0 \% \quad ( 2 . 8 )$$

Where  $\eta$  is the efficiency in percent,  $P _ { o u t }$  is the output power,  $P _ { i n }$  is the input power.

Generally speaking, the higher the efficiency, the better. This implies less waste. In other words, if a system is 30% efficient, then 70% of the input power is wasted, whereas if a system is 99% efficient, then only 1% of the input power is wasted. The concept is illustrated graphically in Figure 2.11. In most systems, waste power turns into heat which is not a desired commodity, and in fact often reduces the lifespan of electrical components.

Figure 2.11

Basic concept of efficiency.

## Example 2.6

If a device draws 200 watts of power and has a useful output of 120 watts, determine the efficiency.

η = Pout Pin × 100 %

$$\eta _ 1 = \frac { 1 2 0 \text { W } } { 2 0 0 \text { W } } \times 1 0 0 \%$$

η = 60%

Input Useful Output Waste

In this case, the device is wasting 40% of the input power, or 80 watts.

---


# PDF Page 42

An audio amplifier has a maximum rated output of 100 watts to a loudspeaker. If it exhibits an efficiency of 70%, determine the input power required and the amount of power wasted.

$$\eta _ 1 = \frac { P _ { \max } } { P _ { \max } } \times 1 0 0 \%$$

Pin = Pout × 100%

$$P _ { i n } = \frac { 1 0 0 \text { W } } { 7 0 \% } \times 1 0 0 \%$$

 $P _ { \text { i n } } = 1 4 2 . 9$  watts

As 142.9 watts are drawn by the amplifier and only 100 watts are delivered to the loudspeaker, then the difference, or 42.9 watts, is wasted power (most likely just making the amplifier hot).

## 2.6 Energy Cost and Battery Life

As we have seen, knowing the voltage and current demands of a given device allows us to determine its power rating and energy consumption. The next steps are to determine the cost of operating a device and, if it's battery powered, how long the device will last before needing new batteries.

## Computing Energy Cost

Once we know the power drawn by the device and for how long it will be used, the cost to operate a device can be determined given the per unit cost of energy. In spite of the fact that many people refer to their local electricity supplier as “the power company”, we do not buy “power”, per se. Rather, we are billed for energy. Although it would be possible to determine the cost per joule (or more practically, per megajoule), suppliers normally bill based on kilowatt-hours, or kWh, the product of the power and time8 . This unit is used because most residential and commercial devices and appliances are rated in terms of power consumption in watts. Multiplying the power consumption in watts by the length of time the device is used in hours yields a watt-hour value. This is then scaled by a factor of one thousand to arrive at kWh. For example, a 1500 watt toaster oven used for 30 minutes (i.e., 0.5 hours) yields 750 watt-hours, or 0.75 kWh. Finally, knowing the per kWh cost, a simple multiplication yields the cost of electricity. Thus, if the utility charges 10

<span id="page-41-0"></span>

8 Remember, power is the rate of energy usage per unit time, and thus multiplying power by time yields energy. One kWh is approximately equal to 3.6 megajoules.

---


# PDF Page 43

cents per kWh, then the cost to run that toaster oven is 7.5 cents. If it is used for a full hour then it costs 15 cents, and so on.

To put usage in perspective, a typical home in the USA or Canada uses about 900 kWh per month while households in many countries in Europe might use one half to one quarter of that amount. Global electricity generation is around 25 million gigawatt hours per year. Typical electricity rates in the USA are between ten and twenty cents per kWh, depending on geographic region and sector (e.g., residential or commercial).

## Example 2.8

A 100 watt incandescent light bulb is left on for 24 hours. If the cost of electricity is 15 cents per kWh, determine the cost to run the light.

$$C o s t = P \times t \times r a t e$$

$$C o s t = 1 0 0 \mathrm { ~ W ~ } \times 2 4 \, \mathrm { h o u r s } \times 0 . 1 5 \, \mathrm { ~ S / k W h }$$

Cost = \$0.36

At this point, it should be obvious that the more efficient a device is, the less expensive it will be to run. In fact, it is quite possible that in the long run, a device that is more expensive than a similar, though less efficient, device may be considerably less expensive to use over the course of its lifespan. A good example is a comparison between an ordinary incandescent light bub and an LED light. LED lighting can be an order of magnitude more efficient than incandescent lighting. Indeed, incandescent bulbs may convert less than five percent of their input into usable light output, the remaining 95 percent just turning into heat. While they are less expensive to purchase initially, their operating cost is much higher. A proper way to compare lights is to examine their light output in lumens, not their power consumption. For example, a 60 watt incandescent light produces about 800 lumens of illumination. That same level of illumination can be obtained with an LED drawing just 9 watts. Further, typically LED lights last ten to twenty times longer than incandescent bulbs.

This will be illustrated in the next example.

## Example 2.9

A certain 14 watt LED light produces the same illumination as a 75 watt incandescent light bulb. Assume the LED costs \$11 and has an expected life of 15,000 hours. The incandescent costs 50 cents each and has an expected life of 1000 hours. If the cost of electricity is 12 cents per kWh, determine the cost to run each version for 15,000 hours.

---


# PDF Page 44

First, it should be noted that 15 incandescent bulbs will be needed. At 50 cents each, that's \$7.50 for the bulbs. The cost to run them is,

 $C o s t = P \times t \times r a t e$   $C o s t = 7 5 \, \mathrm { W } \times 1 5 0 0 0 \, \mathrm { h o u r s } \times 0 . 1 2 \, \, \, \, \mathrm { S / k W h }$  Cost = \$135.00

The total is \$ 142.50. Now for the single LED required:

Cost = P× t × rate

$$C o s t = 1 4 \, \mathrm { W } \times 1 5 0 0 0 \, \mathrm { h o u r s } \times 0 . 1 2 \, \mathrm { \ S / k W h }$$

$$C o s t = \S 2 5 . 2 0$$

The total is \$36.20, a considerable savings, not to mention other positive factors including only having to change the light once instead of fifteen times; a considerable reduction in wasted energy, thus lowering demand and environmental impact; and finally, a reduction in burned out light bulbs for a further lowering of environmental impact (waste stream reduction).

## Batteries

A battery is a device used to store electrical energy, generally in the form of a chemical cell. Ideally, it presents a constant voltage, its current varying according to what it drives. In reality, as the battery is used, its voltage will begin to decrease. Eventually, the energy stored in the battery will be exhausted and its voltage will drop to zero. The storage capacity of a battery is measured in amp-hours, Ah (or milliamp-hours, mAh, for smaller batteries). All other factors being equal, the battery with the higher amp-hour rating will last longer before being depleted. This is true for the same size of battery using different compositions (e.g., zinc-carbon versus alkaline), as well as batteries of different physical sizes but having the same voltage. For example, all AAA, AA, C and D cell batteries have a nominal voltage of 1.5 volts. If they are all of the same type, such as alkaline, then the immediate practical difference is that the larger the physical size, the greater its energy storage, and thus the longer it will last.

Over a modest range of currents, the expected lifespan of a battery can be computed based on its amp-hour rating and the current drawn from it.

| Battery life ≈ amp-hour rating / current draw | - | (2.9) |
|-----------------------------------------------|---|-------|
|-----------------------------------------------|---|-------|

This equation is best used as a rough guide. If the current draw is considerably higher than the current at which the battery was tested, the predicted lifespan will be overly optimistic. On the other hand, if the current draw is considerably lower, it is likely that the battery will last longer than predicted.

---


# PDF Page 45

The maximum current output of a battery is likewise limited. If such were not the case, we might expect even very small batteries to produce phenomenally large currents for very shorts periods of time. This is not the case.

A graph of discharge curves at various load currents is shown in Figure 2.12. Notice how the battery voltage begins at the rated 1.5 volts and then begins to fall. After a certain point, the rate of decrease accelerates and “drops off of a cliff”. The actual service life will also be application dependent in that some devices can tolerate a lower voltage than others. For example, an old-fashioned flashlight will still work with largely depleted batteries, it simply won't be that bright. If we were to consider 75% of rated voltage as the useful lower limit (a little over 1.1 volts), we see that at a 50 mA draw, the battery will last around 18 hours, achieving about 900 mAh. At 100 mA, it will last around 7 hours, yielding 700 mAh. If we used 1.0 volts as our lower usable limit, we would arrive at 1.05 Ah and 910 mAh, respectively.

## Procell AAA Constant Current

Figure 2.12

| Service Hours |             | 50 mA 100 mA | Battery discharge curves for various load currents at room temperature. Courtesy of Duracell |
|---------------|-------------|--------------|----------------------------------------------------------------------------------------------|
| 250 mA        |             |              |                                                                                              |
| 500 mA        |             |              |                                                                                              |
| - 1000 mA     |             |              |                                                                                              |
|               | 12 15 18 21 |              |                                                                                              |

## Example 2.10

A certain battery is rated at 10 Ah. Approximately how long will it last with a 0.5 amp draw?

Lifespan ≈ Ah I Lifespan ≈ 500A 10 Ah  $L i f e s p a n \approx 2 0$  hours

---


# PDF Page 46

Remember, 20 hours is only an approximation. For a more accurate rendering, consider the following example.

## Example 2.11

Using the graph of Figure 2.12, determine the expected lifespan with a 100 milliamp draw for a lower voltage limit of 1.2 volts. Also determine the effective amp-hour rating at this point.

The 50 mA curve (purple) passes through 1.2 volts at approximately 5 hours. This is the expected lifespan. The corresponding amp-hour rating is

Ah ≈I×t

$$A h \approx 5 0 \, \mathrm { m A } \times 5 \, \mathrm { h o u r s }
A h \approx 2 5 0 \, \mathrm { m A h }$$

Batteries also tend to show decreased performance with reductions in temperature. This is shown in Figure 2.13. For this particular battery, the capacity at freezing (0°C) is roughly half of what it is at room temperature (21°C). Peak current capacity may also be reduced with temperature. This is true of many kinds of batteries, including large 12 volt automotive batteries. This is a major reason why cars are often much more difficult to start on very cold days; their current capacity is reduced, thereby reducing the output of the starter motor.

## Procell AAA Constant Temperature at 100 mA

Figure 2.13

| - oc        | Battery discharge curves for different temperatures. Courtesy of Duracell |
|-------------|---------------------------------------------------------------------------|
| - 21°C/70°F |                                                                           |

0.8 0 2 4 6 8 10 Service Hours

---


# PDF Page 47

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


# PDF Page 48

In this simple scenario, resistance is a function of the material the current is passing through along with its shape. This is illustrated in Figure 2.15 where the arrow shows the direction of current flow. An obvious question is “What is this block made of?” It should come as no surprise that the material chosen has a great impact on the current. We have already seen that metals such as copper are good conductors of electricity. Other materials, such as certain plastics and ceramics, are not. These materials are referred to as insulators.

Figure 2.15 Defining resistance.

The measure of a material's inherent and general ability to restrict current flow is called resistivity. Resistivity is denoted by the Greek letter  $\rho$  (rho). All other factors being equal, the higher the resistivity, the greater will be the resistance. Further, the greater the length of the material that the current must pass through, the greater the resistance. Finally, as the surface area of the cross section (i.e, the face) grows, the resistance decreases. Expressed as a formula

R = ρl A (2.11)

Where R is the resistance in ohms,  $\rho$  is the resistivity, l is the length of the material, A is area of the face (h times w).

Resistivity is often specified in ohm-centimeters with the length and area similarly specified in centimeters and square centimeters, respectively. A table of resistivity values for a variety of materials is shown in Figure 2.16. Note that resistivity is not necessarily constant across temperature. Indeed, this change can be exploited as a means of measuring temperature. In other applications, we might need it to be as stable as possible across temperature. This need led to the creation of the alloys Constantan and Manganin in the late 1800s which exhibit very high stability across temperature.

From this table we can see that silver has lower resistivity than copper which in turn is lower than gold. This means that if we made identically sized wires of these three materials, the silver version would have the least resistance and gold the highest. Why then, do audio and video cables often feature gold plating? Certainly, it isn't due to lower resistivity and enhanced conductivity. The reason is that gold is a noble metal, meaning that it does not tarnish. In contrast, the surface of both silver and copper will oxidize, creating a patina (the dark “stain” noticeable on old silver and copper implements). The oxide will create a high resistance layer and reduce the integrity of the connection.

It is important to note that Formula 2.11 does not include a term for the mass of the material. It is only concerned with the shape of the item. This is an important distinction. If we were to alter the mass but keep the ratio of the length versus the

---


# PDF Page 49

area the same, the resulting resistance would be unchanged. In general, the increase in mass by itself does not necessarily alter the resistance but it may have an impact on the power handling capability of the device.

| Material           | Resistivity ρ (Ω·cm) at 20 °C | Temperature coefficient (K−1) | Figure 2.16 Resistivity values for various materials.                                      |
|--------------------|-------------------------------|-------------------------------|--------------------------------------------------------------------------------------------|
| Silver             | 1.59×10−6                     | 0.0038                        |                                                                                            |
| Copper             | 1.68×10−6                     | 0.00404                       |                                                                                            |
| Gold               | 2.44×10−6                     | 0.0034                        |                                                                                            |
| Aluminium          | 2.65×10−6                     | 0.0039                        |                                                                                            |
| Zinc               | 5.90×10−6                     | 0.0037                        |                                                                                            |
| Nickel             | 6.99×10−6                     | 0.006                         |                                                                                            |
| Iron               | 9.7×10−6                      | 0.005                         |                                                                                            |
| Platinum           | 1.06×10−5                     | 0.00392                       |                                                                                            |
| Tin                | 1.09×10−5                     | 0.0045                        |                                                                                            |
| Titanium           | 4.20×10−5                     | 0.0038                        |                                                                                            |
| Manganin           | 4.82×10−5                     | 0.000002                      |                                                                                            |
| Constantan         | 4.90×10−5                     | 0.000008                      |                                                                                            |
| Stainless steel    | 6.90×10−5                     | 0.00094                       |                                                                                            |
| Nichrome           | 1.10×10−4                     | 0.0004                        |                                                                                            |
| Carbon (amorphous) | 5×10−4 to 8×10−3              | −0.0005                       |                                                                                            |
| Silicon            | 6.4×104                       | −0.075                        |                                                                                            |
| Glass              | 1×1013 to 1×1017              |                               |                                                                                            |
| Carbon (diamond)   | 1×1014                        |                               | Figure 2.17 Resistance will change due to to altering area and length with mass unchanged. |
| Hard rubber        | 1×1015                        |                               |                                                                                            |
| Air                | 1011 to 1017                  |                               |                                                                                            |
| PET                | 1×1023                        |                               |                                                                                            |
| Teflon             | 1×1025 to 1×1027              |                               |                                                                                            |

In contrast, if we take that that original mass and reshape it, or just apply the current to a difference face, such that the effective surface area and length change, then the resulting resistance will also change. This is illustrated in Figure 2.17. Here we have taken the item shown in Figure 2.15 and directed the current flow from top to bottom rather than through the side. In this orientation, the surface area is much increased and the length through which the current must travel is greatly reduced.

---


# PDF Page 50

Consequently, the effective resistance in this orientation will be considerably less than that seen in the original.

## Example 2.12

A certain material has a resistivity of 0.2 ohm-centimeters. Determine the resistance of a piece that is 0.3 cm wide, 0.5 cm high and 4 cm long.

A =h×w  $A = 0 . 5 \text { c m } \times 0 . 3 \text { c m }$   $A = 0 . 1 5 \text { c m } ^ 2$  R = ρl  $R = \frac { 0 . 2 . \Omega \text { c m } \times 4 \text { c m } } { 2 }$  0.15cm 2  $R = 5 . 3 3 3 \, \Omega$ 

For our next example, let's consider a spool of wire. In many cases we treat wire ideally, as if it has no resistance. While this can be a good approximation in many instances, especially with relatively short runs of wire, such is not always the case.

## Example 2.13

A certain gauge of copper wire has a diameter of 0.6 mm. Determine the resistance if the spool is 200 meters long.

The table of Figure 2.16 indicates that the resistivity of copper is 1.68E−6 ohm-centimeters. The trick here is that we must keep the units consistent. As there are 100 centimeters to the meter, the length is 200 meters times 100, or 20,000 centimeters (i.e., 20E3). Given that there are 10 millimeters to the centimeter, the diameter must be decreased by a factor of ten, yielding a diameter of 0.06 cm and thus a radius of 0.03 cm.

$$A = \pi r ^ 2
A = \pi \left ( 0 . 0 3 \, \mathrm { c m } \right ) ^ 2
A = 2 . 8 3 \text { E - } 3 \text { c m } ^ 2$$

R = ρl A

 $R = \frac { 1 . 6 8 \text { E } - 6 \Omega \text { c m } \times 2 0 \text { E } 3 \text { c m } } { \text { e m } }$  2.83E-3cm 2  $R = 1 1 . 9 \, \Omega$

---


# PDF Page 51

The amount of resistance seen in Example 2.13 would be considered excessive if the item to be connected is something as simple as a loudspeaker, which typically would be around 8 Ω. And while no one would likely need 200 meters of cable to connect a loudspeaker in their home, that sort of distance would be unremarkable in a large stadium or airport terminal. Don't forget, we'd need wire to and from the loudspeaker, achieving a total separation of 100 meters at most.

Various thicknesses of cables and wires are used for a wide variety of purposes. To make this easier, wire thicknesses have been standardized. The most common standard in North America is the American Wire Gauge, or AWG. This is a nonmetric specification with origins in the mid nineteenth century. The larger the gauge number, the smaller the wire diameter, and the less current it safely can carry. To put the gauge numbers in perspective, typical small home appliances use 16 or 18 gauge wire, basic home wiring uses 12 gauge (with a 20 amp circuit breaker), and hook-up wire used in an electrical circuits or electronics laboratory solderless breadboard is commonly 22 or 24 gauge.

For general purpose wiring, copper is by far the most common metal used because it is highly conductive and relatively inexpensive. Some other metals are used in special cases, for instance, aluminum is used for long distance power transmission lines.

| AWG        | Diameter |        | Resistance/length |            | Figure 2.18 AWG wire data for copper |
|------------|----------|--------|-------------------|------------|--------------------------------------|
|            | (in)     | (mm)   | (Ω/km)            | (Ω/1000ft) |                                      |
| 0000 (4/0) | 0.4600   | 11.684 | 0.1608            | 0.04901    | conductors.                          |
| 00 (2/0)   | 0.3648   | 9.266  | 0.2557            | 0.07793    |                                      |
| 0 (1/0)    | 0.3249   | 8.251  | 0.3224            | 0.09827    |                                      |
| 2          | 0.2576   | 6.544  | 0.5127            | 0.1563     |                                      |
| 4          | 0.2043   | 5.189  | 0.8152            | 0.2485     |                                      |
| 6          | 0.1620   | 4.115  | 1.296             | 0.3951     |                                      |
| 8          | 0.1285   | 3.264  | 2.061             | 0.6282     |                                      |
| 10         | 0.1019   | 2.588  | 3.277             | 0.9989     |                                      |
| 12         | 0.0808   | 2.053  | 5.211             | 1.588      |                                      |
| 14         | 0.0641   | 1.628  | 8.286             | 2.525      |                                      |
| 16         | 0.0508   | 1.291  | 13.17             | 4.016      |                                      |
| 18         | 0.0403   | 1.024  | 20.95             | 6.385      |                                      |
| 20         | 0.0320   | 0.812  | 33.31             | 10.15      |                                      |
| 22         | 0.0253   | 0.644  | 52.96             | 16.14      |                                      |
| 24         | 0.0201   | 0.511  | 84.22             | 25.67      |                                      |
| 26         | 0.0159   | 0.405  | 133.9             | 40.81      |                                      |
| 32         | 0.00795  | 0.202  | 538.3             | 164.1      |                                      |
| 40         | 0.00314  | 0.0799 | 3441              | 1049       |                                      |

---


# PDF Page 52

A table of gauge sizes and associated parameters is shown in Figure 2.18. This table assumes copper is being used for the wire. Note that as the diameter of the wire decreases, the amount of resistance for a particular length increases, as expected from Equation 2.11.

Using this table we can perform a quick crosscheck of Example 2.13. The wire diameter used in that example was 0.6 mm which is just a little smaller than AWG 22 as listed in the table. Further, #22 wire is listed as having a resistance of approximately 53 Ω per km. For 200 meters, as used in the example problem, this works out to 10.6 Ω. As #22 wire is slightly larger in diameter, we expect it to show slightly less resistance than the calculated value of 11.9 Ω, which it does.

While it may not be immediately apparent, gauge numbers proceed in a logarithmic fashion based on diameter. Stepping up one gauge number (e.g., from #10 to #11) decreases the diameter by a factor of approximately 0.89. As resistance is inversely proportional to the square of the diameter (i.e., the area), the resistance increases by over 25%. Even numbered sizes are particularly common in use and a jump to the next higher even gauge number (e.g., #18 to #20) produces a resistance increase of nearly 60%.

## Resistors and the Resistor Color Code

Resistors are devices used to control the currents and voltages in a circuit. They are available in many shapes and sizes, and are normally designed to maintain stable ohmic values in spite of environmental changes such as temperature and humidity. A sample of different resistor styles is shown in Figure 2.19. As a general rule, the larger the resistor, the more power it can handle. At the back of the figure is a large ceramic power resistor using a rectangular aluminum housing. This device is rated for 200 watts of dissipation. Immediately in front and to the right of it are several smaller ceramic power resistors with ratings in the 5 to 20 watt range. Along the left side is a set of carbon composition and carbon film resistors ranging from 1 watt down to one-tenth watt in dissipation. Toward the center is a multi-lead chip resistor that contains several resistors in one package. With few exceptions, all of these items are classified as “through-hole” components, that is, their leads are designed to go through pre-drilled holes in a printed circuit board. These are also the most commonly used components in an electrical lab as the leads fit into solderless breadboards and the components are a convenient size.

---


# PDF Page 53

With the increasing desire to shrink components, modern production designs use surface mounting techniques in place of through-hole construction. At the bottom-center is a small dot which is, in fact, a surface mount resistor capable of ½ watt of power dissipation. A close-up is shown in Figure 2.20. Obviously, these devices are too small to be practical to use without special equipment.

Resistors are linear bilateral devices. Being linear, their current-voltage relation can be drawn as a straight line. Bilateral means that the polarity of voltage or direction of current will not matter. In other words, unlike a battery, these devices cannot be inserted into a circuit backwards because either orientation works the same way. If the horizontal axis is voltage and the vertical is current, then the slope of the line yields the conductance. Thus, the steeper the line, the lower its resistance. This is illustrated in Figure 2.21.

Not all electrical components are linear and bilateral. A good example is the semiconductor diode, a commonly used device in electronic systems. The current-voltage plot of a diode is shown in Figure 2.22 for comparison. Note that the plot is not a simple straight line, thus it is not linear. Further, the first and third quadrant responses are wildly different, indicating that polarity is of utmost importance. Clearly, it matters which way these kinds of devices are inserted into a circuit.

Figure 2.20 Close up of a surface mount resistor.

Figure 2.21

Current-voltage plot of two resistors.

I

---


# PDF Page 54

Resistors are available in standardized ohmic values and at standardized power ratings (see Appendix A). Along with their resistance value, resistors also have a For example, a 220 ohm resistor may have a tolerance of 10%. This means that the actual value of any given specimen from a box of these resistors may be off of the nameplate or nominal value by 10% or 22 ohms. Thus, any particular resistor might be as high as 242 ohms or as low as 198 ohms.

Figure 2.22

specified tolerance. This specifies an allowable range of variation of the stated value. Current-voltage plot of a diode: neither linear nor bilateral.

General purpose resistors use a color code to denote their value and tolerance. Typically, this will involve four color stripes: two for the precision/mantissa, one for the power of ten, and the fourth to indicate the tolerance. For higher precision, a five stripe version may be used with the first three denoting the precision/ mantissa. Alternately, high precision resistors may have their nominal value printed directly on them. Refer to Figure 2.23 for an example of the basic variety. -V

The first two bands, here yellow and violet, indicate the precision or leading digits. The third band, here orange, indicates the power of ten or “number of zeroes” to add. The fourth band, silver in this example, indicates the tolerance. Note that the fourth band is spaced away from the others to avoid accidentally reversing the order.

The color code is shown in Figure 2.24. To assist in remembering the sequence, a number of mnemonic aids have been used, the first letter of each word starting with the same letter as the corresponding color. One example is the “Picnic Basket Mnemonic” which is: Black Bears Robbed Our Yummy Goodies Beating Various Gray Wolves. Another possibility is to note that the middle section follows a rainbow with black and white at the extreme ends.

Figure 2.23

Example of basic four stripe resistor color code.

| Color  | Numeral |
|--------|---------|
| Black  | 0       |
| Brown  | 1       |
| Red    | 2       |
| Orange | 3       |
| Yellow | 4       |
| Green  | 5       |
| Blue   | 6       |
| Violet | 7       |
| Gray   | 8       |
| White  | 9       |

For small resistor values If the multiplier band is gold then divide by10; if silver, divide by 100.

Figure 2.24 Resistor color code.

---


# PDF Page 55

The tolerance band colors are as follows: For basic parts silver is ±10% and gold is ±5%. If the fourth band is omitted, this indicates a tolerance of ±20%, although it is seldom used in modern designs. For precision parts some colors are reused but follow the color code numerals: Brown is ±1% tolerance and red is ±2% tolerance. Tighter tolerances are also available. Sometimes an extra band is added that indicates a reliability rating or temperature coefficient. In such cases, it is best to refer to the manufacturer's data sheets for details. We will not pursue these further.

## Example 2.14

Determine the nominal, maximum and minimum acceptable resistance values for the resistor pictured in Figure 2.17.

The colors are yellow-violet-orange. This translates to 4, 7 and 3. The value is “47 with 3 zeroes”, or 47000 ohms. The silver fourth band indicates 10% tolerance. Thus, the resistor pictured is nominally 47 kΩ with ±10% variation around the nominal value being acceptable. The tolerance yields ±4.7 kΩ, so the acceptable range is from 42.3 kΩ to 51.7 kΩ.

## Example 2.15

A precision resistor has a color code of orange-blue-green-brown-brown. Determine its value and acceptable range.

The final band indicates that this is a ±1% tolerance component. The first four colors translate to 3, 6, 5 and 1. The value is “365 with 1 zero”, and thus 3650 ohms, or 3.65 kΩ. The allowable range is 3.65 kΩ ± 36.5 Ω.

## Example 2.16

Determine the nominal value and tolerance of a resistor with the color code green-blue-gold-silver.

The first two colors translate to 5 and 6. Gold in the third band means “multiply by 0.1”. The final band indicates that this is a ±10% tolerance component. Therefore, nominal value is 5.6 Ω. The allowable range is 5.6 Ω ± 0.56 Ω.

---


# PDF Page 56

An example of a resistor data sheet is shown in Figure 2.25. This data sheet is for a series of surface mount chip resistors. The available tolerance grades range from 0.5% to 20%. Also, for each variant there are two temperature coefficients available with the most stable being 100 ppm/°C (ppm is short for “parts per million”, thus 100 ppm is equivalent to 0.01%). Note that these devices are too small to use the resistor color code. Instead, a numeric code is printed directly on them that follows the rules for color bands, meaning that the final digit is the multiplier. Thus “150” is 15 Ω (1-5 with no zeroes). The exception is very small values where the letter “R” is used in place of a decimal point. Consequently, “2R4” is 2.4 Ω.

## RPC Series

Pulse Withstanding Thick Film Chip Resistor

Figure 2.25

Example resistor data sheet.

Courtesy of Stackpole Electronics

Stackpole Electronics, Inc.

Resistive Product Solutions

Features:

• Excellent pulse withstanding performance  
• Broad resistance range  
• Higher anti-surge performance compared with RMCF Series  
• Standard power RPC, 5% and wider tolerances, are untrimmed  
• 1% and wider tolerances are qualified to AEC-Q200  
• RoHS compliant and halogen-free  
• Lower values may be available – contact factory

## Electrical Specifications

| Type/Code | Power Rating (Watts) @ 70°C | Maximum Maximum Working Overload Voltage Voltage |       | Resistance Temperature Coefficient | 0.5%               | Ohmic Range (Q) and Tolerance 1% 5%, 10%, 20% |                   |                 |          |
|-----------|-----------------------------|--------------------------------------------------|-------|------------------------------------|--------------------|-----------------------------------------------|-------------------|-----------------|----------|
| RPC0402   | 0.2W                        | 50V                                              | 100V  | ±300 ppm/C ±100 ppm/C              | 1 - 1M             |                                               | 20.5 - 1M         | 1 - 20          | 22 - 1M  |
| RPC0603   | 0.1W                        | 50V                                              | 100V  | ±200 ppm/C ±100 ppm/C              | 10 - 294           |                                               | 1 - 294 300 - 1M  |                 | 10 - 270 |
| RPC0805   | 0.25W                       | 150V                                             | 300V  | ±200 ppm/C ±100 ppm/C              | 10 - 294           |                                               | 1 - 294 300 - 20M |                 | 1 - 270  |
| RPC1206   | 0.33W                       | 200V                                             | 400V  | ±200 ppm/C ±100 ppm/C              | 10 - 20            | 20.5 - 20M                                    |                   | 1 - 20 22 - 20M |          |
| RPC1210   | 0.5W                        | 200V                                             | 400V  | ±200 ppm/C ±100 ppm/C              | 10 - 20            | 20.5 - 20M                                    |                   | 1 - 20 22 - 20M |          |
| RPC2010   | 0.75W                       | 400V                                             | 800V  | ±200 ppm/C ±100 ppm/C              | 10 - 20 20.5 - 20M |                                               |                   | 1 - 20 22 - 20M |          |
| RPC2512   | 1.5W                        | 500V                                             | 1000V | ±200 ppm/C ±100 ppm/°C             | 10 - 20            | 20.5 - 20M                                    |                   | 1 - 20 22 - 20M |          |

Working Voltage = v(P\*R) or Max. Working Voltage listed above, whichever is lower.

Overload Voltage = 2.5\*v(P\*R) or Max. Overload Voltage listed above, whichever is lower.

A particularly important characteristic of most electronic devices is their power handling capacity. For this series there are several variations with power handling from 0.1 watts to 1.5 watts, and maximum working voltages up to 500 volts. Power handling is also a function of ambient temperature. In general, devices have a maximum internal temperature that they can reach before they are damaged. Control of heat tends to be a major issue in many system designs. If the ambient temperature increases, there is less “headroom” for the device's temperature rise, and thus the device will not be able to dissipate as much power. This is illustrated in the graph of Figure 2.26.

---


# PDF Page 57

Note how the power dissipation is constant at temperatures at and below 70 °C. This temperature is considered the maximum normal operating temperature for this device and the power dissipation at this temperature is the one quoted in the data sheet. If the device is operated in a warmer environment, the power dissipation is derated by the percentage given in the graph. For example, at 100 °C the dissipation is only about 65% of the nominal rating. Of particular importance, at 155 °C the device can no longer dissipate any power, and therefore this temperature serves as the absolute ceiling. After all, a resistor that cannot dissipate any power is a resistor that cannot have any current through it or voltage across it without burning up. It is essentially non-functional.

Figure 2.26

Resistor power derating graph. Courtesy of Stackpole Electronics

|                          |    |       |     |     |     | 155°C |     |
|--------------------------|----|-------|-----|-----|-----|-------|-----|
| 20                       | 40 | 60 80 | 100 | 120 | 140 | 160   | 180 |
| Ambient Temperature (°C) |    |       |     |     |     |       |     |

Of course, just like a skillet on a stove, these devices do not heat up instantly, that is, they exhibit a thermal time constant. They take a certain amount of time to heat (and also to cool). For short periods, devices can handle considerably more power than their long term rating. The graph of Figure 2.27, shows the power dissipation for single pulses. In some cases, these resistors can handle powers of an order of magnitude greater. For example, consider the type RPC0402 (bottom-most line). From the data sheet of Figure 2.25 this device is specified as having a long term rating of 0.2 watts. In contrast, the graph of Figure 2.27 shows it is capable of withstanding a single pulse of greater than 20 watts for 100 microseconds, just under 10 watts for a millisecond pulse and roughly 2 watts for a one-tenth second pulse.

---


# PDF Page 58

10000

Figure 2.27

Pulse power dissipation. Courtesy of Stackpole Electronics

Pulse Duration Time (s)

## Other Resistive Devices

Along with standard fixed resistors, there are several other kinds of resistive devices that have been designed to be sensitive to changes in their environment. Thus, they can serve as sensors because as their resistance changes, it impacts the flow of current and the resulting voltage. We will look at examples of this in upcoming work. Some of the environmental inputs include temperature, force and light levels.

## Force Sensing Resistor (FSR)

The force sensing resistor consists of two layers of material with a nominal separation distance. It is presented as a flat membrane that is usually round or rectangular, and perhaps with an adhesive backing. An example of an FSR is shown in Figure 2.28. With no force applied, the device shows an extremely high resistance, well into the megohms. As force is applied to the surface, the two layers come into better contact which decreases the net resistance. This is borne out in the graph of Figure 2.29. The graph shows roughly a straight line response between resistance and force when plotted on a log-log scale. At the highest force levels, the resistance may drop to just a few hundred ohms.

Figure 2.28

A force sensing resistor (FSR).

---


# PDF Page 59

Figure 2.29 FSR response curve. Courtesy of Interlink Electronics

## Photoresistor

As their name implies, photoresistors are sensitive to changes in light level. They are also called LDRs, short for Light Dependent Resistor. Different materials may be used in their construction, but the most common is cadmium sulfide, CdS. As a consequence, photoresistors are sometimes generically referred to as “CdS cells”.

A photoresistor is shown in Figure 2.30 along with its corresponding resistance graph in Figure 2.31. In total darkness the device exhibits a very high resistance. As light levels increase, the resistance decreases. As with the FSR, we see an reverse relation between the resistance and the environmental factor: as the environmental input increases (force, light level), the resistance does the opposite and decreases. And once again, we see a straight line when plotted with log-log scales. Technically, we refer to this as a negative relation because the slope of the plot line is negative.

Figure 2.30

A photoresitor, or LDR.

Typical Resistance vs umination Characteristics

Figure 2.31 Photoresitor response curve. Courtesy of Advanced Photonix

100

0.01 0.1 10 100

Illumination - Footcandles (2854 K) 1.0 ftc. = 10.76 lux 1.0 lux = 0.093 ftc

---


# PDF Page 60

To put the brightness of the light into common terms, 0.01 foot-candles (roughly 0.1 lux) is equivalent to a clear moon-lit evening. At this level, the photoresistor is showing over 1 megohm of resistance. In contrast, 100 foot-candles (roughly 1000 lux) is equivalent to an overcast day (for reference, direct sunlight is perhaps 100 times stronger). At this level, the photoresistor's value has dropped to about 1000 ohms.

A point worth noting is that the light that the photoresistor “sees” is not necessarily the same as what a human sees. The sensitivity of the device at various wavelengths (i.e., colors) may differ starkly from human vision. In fact, differing materials exhibit different sensitivities at various wavelengths. Some of these may be wavelengths that the unaided human eye cannot see at all (infrared or ultraviolet, for example).

Figure 2.32

|                |     | Se) |      |
|----------------|-----|-----|------|
|                | 800 | 900 | 1000 |
| Wavelength(nm) |     |     |      |

Photoresitor sensitivity curves. Courtesy of Token Electronics

An example of sensitivity curves is shown in Figure 2.32. Note the variations between the different materials, CdS being one of the three (left side). The peak sensitivities vary as do the precise shapes. In practice, this means that some of these units will be more or less sensitive to certain colors than other units. The CdS curve indicates peak sensitivity of about 540 nm, which corresponds to green. In comparison, the CdSe (cadmium selenide) cell exhibits a peak of just over 700 nm, which corresponds to red. At some wavelengths, the relative response of one material may be no more than 10% of the response of a different material.

It is important to note that the use of cadmium, such as in CdS cells and the like, is severely restricted by the RoHS directive (see Chapter One).

## Thermistor

A thermistor is a device whose resistance is a function of temperature. These devices are available in two basic types. Either PTC, for Positive Temperature Coefficient; or NTC, for Negative Temperature Coefficient. PTC devices show an increase in resistance as temperature increases and NTC devices show a decrease in resistance as temperatures rise. Ideally, these are linear relationships with the plots showing straight lines. The reality is that linearity can only be assumed across fairly

Figure 2.33

NTC thermistor.

---


# PDF Page 61

narrow ranges of temperature. For wider ranges, there will be noticeable deviation from a straight line as the curve is logarithmic in nature. A basic NTC thermistor is shown in Figure 2.33.

Generic thermistor performance graphs are shown in Figure 2.34 with the idealized straight line response at top and the more realistic non-linear response below. Thermistors will be specified in terms of their room temperature resistance (usually taken to be 25 °C) along with their sensitivity which is denoted as beta (β). The larger the value of beta, the steeper the curve and the greater the sensitivity. The curves labeled Beta 2 show increased sensitivity, meaning that there will be a greater change in resistance for a certain change in temperature.

The following equation can be used to determine the resistance of a thermistor at some other temperature of interest with greater accuracy than using a simple linear approximation. All that is needed is a reference temperature and corresponding resistance, the beta value and the new temperature of interest. Using a reference temperature of 25 °C:

Figure 2.34 NTC thermistor response curves: Ideal (top) and real. R (log)

R

| RT =R25 e β( T 1 − 298.15) 1 | (2.12) R (log) | 50 | 75 T (C) |
|------------------------------|----------------|----|----------|
|------------------------------|----------------|----|----------|

Where  $R _ { T }$  is the resistance at the new kelvin temperature,  $T ,$   $R _ { 2 5 }$  is the resistance at 25  $^ { \circ } \mathrm { C }$  , T is the temperature of interest in kelvin, β is the device beta.

Note that the constant “298.15” in Equation 2.12 is equivalent to the reference temperature of 25 °C (0 K is −273.15 °C). Consequently, if a different reference point is used, simply insert the new reference temperature in its place and use the corresponding resistance in place of  $R _ { 2 5 }$ .

|     |   |    |    | Beta 1 |       |
|-----|---|----|----|--------|-------|
| -25 | 0 | 25 | 50 | 75     | T (C) |

## Varistor

Varistors are used as limiting devices, primarily to suppress unwanted voltage spikes in electronic equipment. The varistor is a unique device in that it has a highly nonlinear current-voltage characteristic. This is shown in Figure 2.35. Remember, when plotted with the voltage on the horizontal axis, the slope of the line represents the conductance. Consequently, the varistor shows a region of near zero conductance or extremely high resistance (the horizontal section), and two sections that are nearly vertical, which indicate extremely high conductance or near zero resistance. This characteristic allows the varistor to act as a limiting device.

Imagine that a lightning strike effects a local power line. This will create a sudden but short-lived spike in the voltage. A normal 120 volt wall outlet normally produces regular peaks of approximately 170 volts. A lightning strike might add several

---


# PDF Page 62

hundred volts to this. The resulting voltage could be so high that it would damage electronic equipment attached to the outlet. To alleviate this problem, a varistor can be placed across the incoming voltage lines. The vertical break point voltages would be set for a value just over 170 volts, the normal maximum. Under typical circumstances the varistor would see a voltage in its horizontal region and thus behave as a very high resistance. It would drain virtually no current from the outlet, and consequently it would have no impact on the rest of the circuitry. On the other hand, if a large spike hits the line, the varistor will swing into the vertical region, show a much reduced resistance, and act as a shunting path for the spike's current. It will effectively clamp the voltage to some maximum rated value. Of course, the varistor has to absorb the energy presented by that spike, and important parameters of a varistor include the amount of energy that it can absorb (in joules) and its maximum current capacity, along with the maximum clamping voltage.

## Strain gauge

The strain gauge is device used to measure mechanical strain on some item. Strain occurs when an item is under compression (its length gets shortened or squished) or when it's under tension (it gets elongated or stretched). Both of these things can happen simultaneously, for example when a bar is experiencing bending or torque (one side is under compression while the other is under tension). Engineering strain is defined as the change in length over the initial length. If an item experiences too much strain, it can become permanently deformed or fail (for example, the landing gear in an aircraft or the suspension components in a car). Simply put, strain gauges are used to measure this effect.

A strain gauge is made typically of very thin metal foil in a specific pattern. See Figure 2.36 for example shapes. Typically, the shape is that of a series of fine lines connected in a back-and-forth pattern, the two ends terminating into larger pads for soldering on connecting leads. In operation, the strain gauge is glued to the material being investigated, for example, a metal bar that is part of a suspension system. As they are glued together, the strain gauge experiences the same deformation as the metal bar. Any deformation will create changes in the length of the strain gauge's foil wires as well as their frontal surface area. For example, under tension, the length increases while the surface area decreases (the surface area must decrease because the foil wire has finite mass). Recalling the basic resistance relation, Equation 2.11, both of these effects will cause the resistance to rise. The greater the strain under tension, the greater the rise in resistance. The opposite will occur under compression and the resistance will decrease. These changes in resistance are not large but they are sufficient to alter the associated voltage or current which can then be calibrated to determine the applied strain.

Figure 2.35 Current-voltage characteristic of a varistor.

I

Figure 2.36 Strain guages. Courtesy of Zemic

---


# PDF Page 63

## 2.8 Instrumentation and Laboratory

At this point we need to shift gears and focus on a few practical aspects, the sort of things we might deal with in an electrical laboratory. It is one thing to discuss abstract concepts such as voltage and current, and quite another to deal with them in the real world.

## Sources

For starters, let's consider the idea of power sources, that is, devices that can produce reliable, stable and constant voltages and/or currents. As mentioned previously, a battery approximates an ideal voltage source. The problem, of course, is that batteries only last a finite period of time and their voltage begins to sag after being used for a while. Also, their voltage is fixed and not adjustable. An adjustable voltage source would be much more flexible in a laboratory.

To address this problem, most electrical labs use a variable DC voltage supply in place of simple batteries. These sources typically are adjustable from 0 to 25 volts or higher and can produce one amp of current or more. An example is shown in Figure 2.37. This particular unit has two main outputs plus a third auxiliary output. All outputs are independent, meaning that the voltage of each can be set independent of the others. Further, the two main outputs offer programmable current limiting. This feature can be thought of as a programmable fuse or circuit breaker: it limits the amount of current a circuit can draw to some preselected level. It is worth noting that even if a source is rated for, say, two amps, that only refers to the maximum value that can be drawn; that is not the current that it would produce by default.

Multiple output power supplies are usually wired in a “floating” form, meaning that the negative terminal is not tied back to earth ground. A separate connector is presented (usually green) that is tied back to earth ground if it is needed. Having floating supplies gives the user much more flexibility. For example, two floating supplies can be wired in sequence to create a single higher voltage. They can also be wired to present a positive voltage and a negative voltage. The unit shown in Figure 2.37 also features twin LED displays for voltage and current for each of the main outputs. It is worthwhile to point out that the color coding used for electronic equipment is not the same as that used for residential wiring in North America. The electronics standard is that the common or ground terminal is black while the “hot” or positive terminal is red.

While there are a large number of makes and models of affordable laboratory DC voltage sources available, the same is not true of DC current sources. This is not usually a problem. As we shall see in upcoming work, it is possible to emulate a constant current source using a voltage source and some attached components.

Figure 2.37

A multi-output adjustable DC

voltage supply.

I I O

---


# PDF Page 64

## Schematic Symbols

Clearly, it would not be practical to create circuit drawings (schematics) using pictures of the actual devices. Instead, we use simple schematic symbols to represent them. There are two widely used schemes: ANSI (American National Standards Institue) and IEC (International Electrotechnical Commission). For many electronic components the ANSI and IEC versions are the same, but there are notable differences. ANSI tends to dominate in North America (surprise!) while IEC tends to dominate elsewhere.

Figure 2.38 shows the symbols for DC current and voltage sources. The long bar at the top of the voltage source is the positive terminal while the shorter bar at the bottom denotes the negative terminal. For the current source, the arrow points in the direction of conventional current flow. If the source is adjustable, it will often be shown with a diagonal arrow drawn through it. In some schematics, a DC voltage source will simply be drawn as a “connection dot” or node with the voltage labeled. It is assumed that the other end of the source is tied back to the system common or ground.

Speaking of ground, there are three different symbols used for a circuit's common connection point. These are: earth ground, chassis ground and signal or digital ground. These are shown in Figure 2.39. Earth ground is used when the circuit common is tied back to true earth (e.g., to the third pin on an AC receptacle). Chassis ground is a more generic term which would represent a common reference point that did not go back to true earth (e.g., a portable device). Finally, digital or signal ground is used to distinguish between common points where they might be separated for noise or interference concerns (e.g., a sensitive analog signal common separate from a digital logic common).

The symbols for resistors and other resistive devices vary considerably between ANSI and IEC versions. ANSI uses a zig-zag line while IEC uses a simple rectangle. These are illustrated in Figure 2.40. This text will focus on using the ANSI standard symbols for resistors. One final note about component values: As decimal points are easy to lose on photocopies or small display screens, engineering notation multipliers are sometimes placed in the position of a decimal point. For example, a 4.7 k Ω resistor may be listed as simply 4k7.

Figure 2.38

Voltage (left) and current source schematic symbols.

Figure 2.39

Schematic symbols for ground. (L-R) earth, chassis, signal.

ہ ے

m •

Figure 2.40

Schematic symbols for resistive devices. (L-R) resistor (ANSI), resistor (IEC), photoresistor, thermistor.

---


# PDF Page 65

## Measurement – The Digital Multimeter

Perhaps the most handy measurement device in the electrical laboratory is the digital multimeter, or DMM for short. These handheld devices are used to measure voltage, current and resistance; and depending on model may have other measurement capabilities as well. A pair of typical units are shown in Figure 2.41.

Figure 2.41 Digital Multimeters.

Beyond the measurement functions of the DMM, perhaps the single most important characteristic is its accuracy. It is important to remember that no measurement device is perfect and there is always some uncertainly between what the device indicates and the true value of the parameter being measured. As a DMM uses a digital display, it has both finite range and resolution. As you might guess, the more digits the meter can display, the greater its potential accuracy. DMMs are commonly described as having 3 ½ digits, 3 ¾ digits, 4 ½ digits, and so on for their displays. A fractional digit is simply a leading digit that cannot go up to nine. By common use, the term “½ digit” means that the leading digit can be no more than one. A ¾ digit specification typically means that the first digit can't be larger than three (it might also be four or even five as this terminology is not standardized)9 . To clarify, a 3 ½ digit display is also referred to as a “2000 count” display. This is because there are 2000 possible values, from 0000 to 1999. Similarly, a 4 ¾ digit display is called a 40,000 count display because it has 40,000 possible values, from 00,000 to 39,999.

0.000

Using a 2000 count display as an example, the next question to ask is where to place the decimal point. This display could be set up to read from 0 to 1999 volts. For convenience, we would call that a “2000 volt scale”, meaning that the maximum voltage that can be displayed is approximately 2000 volts. With an otherwise perfect meter, the error can be as large as 1 volt because we have no way of indicating fractions of volts. To solve this limitation we could add other scales by shifting the decimal point. For instance, we could make a nominal “20 volt scale” which would range up to 19.99 volts, giving us resolution down to 10 millivolts. We could go further and make a 2 volt scale with a maximum of 1.999 volts and 1 millivolt resolution as well as a 200 millivolt scale with a maximum of 199.9 millivolts yielding a resolution of one-tenth millivolt. We might need to measure very large as well as very small voltages, so the scale setting is user adjustable.

It is important to use the lowest scale that can display the desired value otherwise a loss of resolution and accuracy will occur. For example, if we need to measure a voltage somewhere around five or six volts with this 2000 count meter, it should be set for the 20 volt scale. A lower setting, such as a 2 volt or 200 millivolt scale, will not be able to display the measurement and instead will indicate an overload condition (usually by flashing an abbreviated error message such as “Err” or “OL”). On the other hand, if the higher 2000 volt scale is used, the meter will only be able

<span id="page-64-0"></span>

9 You might rightly ask how it is that having just one numeral out of nine counts as “half”

and three out of nine counts as “three fourths”. Well, that's marketing for you.

---


# PDF Page 66

to resolve the measurement to the nearest volt. Indeed, this is so important that some meters have auto-ranging, meaning that they will automatically choose the scale setting to give the best result.

The accuracy specification for a DMM is in two parts. The first part is the percent deviation around the measured value. The second part is the added number of counts. The accuracy specification for a typical 3 ½ digit meter might be ± 2% of reading plus 3 counts. To determine the range of possible values for a reading, first determine the percentage of the reading and then add in the number of counts (i.e., one count represents the resolution of the meter on that particular scale). The resulting value represents the uncertainty of the reading. It can also be visualized as an “error envelope” surrounding the displayed value. Somewhere in that envelope is the true value measured. This is shown in the following examples.

## Example 2.17

A 3 ½ digit (2000 count) DMM has an accuracy specification of ± 2% of reading plus 3 counts. On its 20 volt scale it measures 5.01 volts. Determine the uncertainty in this measurement.

On its 20 volt scale this meter can display up to 19.99 volts. Therefore its resolution, or single count value, is 0.01 volts. Thus, 3 counts is 0.03 volts. To this we add 2% of the reading of 5.01 volts, or 0.1002 volts. The total is 0.1302 volts or 130.2 millivolts. This represents the error envelope on either side of the reading. That is, the true value is within the range of 5.01 volts ± 130.2 millivolts, or somewhere between 4.8798 volts and 5.1402 volts. In other words, the ambiguity is about 130 millivolts out of about 5 volts.

## Example 2.18

A 4 ¾ digit (40,000 count) DMM has an accuracy specification of ± 0.1% of reading plus 8 counts. On its 4 volt scale it measures 3.0035 volts. Determine the uncertainty in this measurement.

On its 4 volt scale this meter can display up to 3.9999 volts. Therefore its resolution is 0.0001 volts or 0.1 millivolts. 8 counts is 0.8 millivolts. To this we add 0.1% of the reading of 3.0035 volts, or 3.0035 millivolts. The total is 3.8035 millivolts. This represents the error envelope on either side of the reading and the true value is somewhere between 2.9996965 volts and 3.0073035 volts. The ambiguity here is just a few millivolts out of about 3 volts. Clearly, this meter's level of ambiguity is much reduced compared to the meter used in Example 2.17.

---


# PDF Page 67

## 2.9 Summary

In this chapter we have examined the basic quantities that make up an electrical circuit. Charge, measured in coulombs, is a characteristic of subatomic particles; protons being positively charged and electrons being negatively charged. Like charges repel and opposite charges attract. The Bohr model of an atom shows that electrons are contained in energy shells and a single electron in the outermost shell is only loosely bound to an atom. With an applied external energy source these electrons (and thus their charge) can be moved from place to place. The rate of charge movement over time is called current and is measured in amps. Energy is defined as the ability to do work and is measured in joules. Voltage is defined as the energy required to move a charge divided by that charge, with units of volts. Power is the rate of energy usage over time and is measured in watts.

Some materials allow the easy flow of current and are called conductors. In contrast, materials that inhibit the flow of electrical current are called insulators. The measure of this inhibition is called resistance and has units of ohms. Its reciprocal is called conductance and is measured in siemens.

Resistors are devices designed to restrict the flow of current. They are available in a wide range of resistive values, power ratings, and physical sizes and configurations. Common resistors use a series of colored stripes, or color code, to signify their resistance value and tolerance.

Efficiency is the ratio of useful power output to applied power input, normally expressed as a percentage. The higher a system's efficiency, the less energy it will use, the less it will cost to run, and generally the less heat it will generate. If the system is battery powered, higher efficiency leads to longer battery life. Battery capacity is measured in amp-hours. All other factors being equal, the higher the amp-hour rating, the longer the battery will last.

The digital multimeter, or DMM, is a versatile tool for measuring voltage, current, resistance, and possibly other circuit or electrical device parameters. The accuracy of a DMM is dependent on its resolution which is in turn set by the number of digits used, or its total count. The count specification is added to a percent tolerance to arrive at a worst case error value for some specific reading.

---


# PDF Page 68

## Review Questions

1. Describe the Bohr atomic model.  
2. How does charge relate to current and voltage?  
3. What is the relationship between energy and power?  
4. What is the relationship between resistance and conductance?  
5. Define efficiency. How does it relate to operating cost?  
6. Define count in terms of a digital multimeter accuracy specification.  
7. Describe the resistor color code and its use.

## 2.10 Exercises

## Analysis

1. A 2000 count digital multimeter has an accuracy specification of ±1%. If it reads a voltage of 34.2 volts, what is the possible range of the true voltage?  
2. A 4000 count digital multimeter has an accuracy specification of ±0.5%. If it reads a current of 142.0 mA, what is the possible range of the true current?  
3. Determine the expected voltage scales for a standard “three and a half” digit meter between 1 and 1000 volts.  
4. Determine the expected current scales for a standard “three and a half” digit meter between 1 mA and 1 amp.  
5. A 2000 count digital multimeter has an accuracy specification of ±2% and ±5 counts. If it reads a voltage of 7.00 volts, what is the possible range of the true voltage?  
6. A 50000 count digital multimeter has an accuracy specification of ±0.1% and ±4 counts. If it reads a voltage of 7.00 volts, what is the possible range of the true voltage?  
7. What is the charge in coulombs of a million million (1012) electrons?  
8. What is the charge in coulombs of 1015 electrons?  
9. How many electrons would be needed for a charge of 20 coulombs?  
10. How many electrons would be needed for a charge of 1 microcoulomb?  
11. If a charge of 2 coulombs passes through a wire in 5 seconds, what is the current?  
12. If a charge of 300 millicoulombs passes through a wire in 0.1 seconds, what is the current?

---


# PDF Page 69

13. How much charge must be transferred in 0.1 seconds in order to achieve a current of 5 amps?  
14. How much charge must be transferred in 20 seconds in order to achieve a current of 10 microamps?  
15. Determine the resulting voltage if it takes 2 joules to move 10 coulombs of charge.  
16. Determine the voltage if 15 joules is used to move 0.5 coulombs of charge.  
17. How much energy is required to create a 10 volt potential difference with a 2 coulomb charge?  
18. How much energy is required to create a 50 millivolt potential difference with a 0.1 coulomb charge?  
19. What is the wattage equivalent of two horsepower (2 hp)?  
20. What is the horsepower equivalent of 1000 watts?  
21. If a device draws 2 amps of current from a 12 volt battery, determine the power delivered.  
22. If a device draws 10 milliamps of current from a 1.5 volt battery, determine the power delivered.  
23. A 2 hp motor draws 1800 watts from its source. Determine its efficiency.  
24. A 5 hp motor draws 4.5 kw from its source. Determine its efficiency.  
25. An audio power amplifier is rated for 500 watts of maximum output at an efficiency of 80%. Determine the amount of wasted power.  
26. A compressor draws 10 amps of current from a 120 volt source. Its rated output is 1 hp. Determine the efficiency.  
27. An application requires a battery to deliver 15 mA for at least 200 hours. Determine the required amp-hour rating.  
28. Determine the required rating for a battery to deliver 0.8 A for at least 30 hours.  
29. A certain 12 volt battery has a rating of 6 Ah. Determine the expected battery life using a 5 mA draw.  
30. A certain AA battery has a rating of 800 mAh. Determine the expected battery life using a 20 mA draw.  
31. Assume that a certain piece of material has a resistance of 80 ohms. Determine the new resistance if the length of the piece is doubled and no other parameters are changed.

---


# PDF Page 70

32. Assume that a certain piece of material has a resistance of 2 k ohms. Determine the new resistance if the width and height of the piece are doubled and no other parameters are changed.  
33. Assume that a certain piece of material has a resistance of 4 ohms. Determine the new resistance if the resistivity is doubled and no other parameters are changed.  
34. Assume that a certain piece of material has a resistance of 10 k ohms. Determine the new resistance if the length, width and height of the piece are all halved.  
35. A certain material has a resistivity of 100 ohm-centimeters. Determine the resistance of a piece that is 1 cm wide, 0.5 cm high and 6 cm long.  
36. A certain material has a resistivity of 2000 ohm-centimeters. Determine the resistance of a piece that is 2 mm wide, 4 mm high and 10 mm long.  
37. A 40 ohm resistor has dimension of 0.4 cm wide by 0.2 cm high by 1 cm long. Determine the resistivity in ohm-centimeters.  
38. A 5000 ohm resistor has dimension of 5 mm wide by 3 mm high by 6 mm long. Determine the resistivity in ohm-centimeters.  
39. A resistor with the color code yellow-violet-red-silver has a measured value of 4806 ohms. Is this resistor within tolerance? As a percentage, how far is it from the nominal value?  
40. A resistor with the color code orange-orange-yellow-gold has a measured value of 33.9 k ohms. Is this resistor within tolerance? As a percentage, how far is it from the nominal value? Figure 2.42 a III b  
41. A resistor with the color code brown-black-orange-silver has a measured value of 9980 ohms. Is this resistor within tolerance? As a percentage, how far is it from the nominal value? c  
42. A resistor with the color code green-blue-black-gold has a measured value of 50 ohms. Is this resistor within tolerance? As a percentage, how far is it from the nominal value?  
43. Determine the value of the resistors pictured in Figure 2.42 (left-toright: red-black-yellow, blue-gray-orange, red-violet-red-silver).  
44. Determine the value of the resistors pictured in Figure 2.43 (left-toright: red-red-orange-gold, brown-black-red-gold, yellow-violetorange-silver).  
45. Determine the value of the resistors pictured in Figure 2.44 (left-toright: orange-orange-green-silver, white-brown-black-silver, orangewhite-brown-gold). Figure 2.43 a b III II 1 I

---


# PDF Page 71

46. Determine the value of the resistors pictured in Figure 2.45 (left-to-right: silver-orange-violet-yellow, green-blue-yellow-gold, gold-black-orangeyellow).  
47. Determine the maximum and minimum allowed values of the resistors pictured in Figure 2-42.  
48. Determine the maximum and minimum allowed values of the resistors pictured in Figure 2-43.  
49. Determine the maximum and minimum allowed values of the resistors pictured in Figure 2-44.  
50. Determine the maximum and minimum allowed values of the resistors pictured in Figure 2-45. Figure 2.44 a b c

III

## Design

51. Determine the resistor color code for the following ohmic values using 10% tolerance: a) 56 Ω b) 33 kΩ c) 470 kΩ d) 1.2 kΩ  
e) 750  $\Omega$   
52. Determine the resistor color code for the following ohmic values using 5% tolerance: a) 47 Ω b) 22 kΩ c) 390 kΩ d) 2.2 kΩ  
e) 560 Ω Figure 2.45 a 1001 b I I c

## Challenge

53. A radio transmitter is rated for 100 watts of maximum output at an efficiency of 90%. If it is fed from a 120 volt source, determine the current draw.  
54. A certain 75 watt incandescent bulb produces 71 watts worth of heat and the remainder in the form of light. Determine its efficiency as a lighting device and its efficiency as a heating device.  
55. Assume it takes an 1800 watt toaster 3 minutes to toast a bagel “just right”. If you toast a bagel every morning for a year and electricity costs 15 cents/kWh, how much will you have spent in that year to toast bagels?

---


# PDF Page 72

56. Assume that you can buy standard 60 watt incandescent light bulbs for 50 cents each and that each has an expected life span of 1000 hours. In comparison, you can buy an LED light bulb that produces the same amount of light but only consumes 7 watts. The LED bulbs cost \$5.50 each and have an expected life of 20,000 hours. Assuming electricity costs 14 cents/kWh, determine the total cost of running incandescent lights versus LEDs for 40,000 hours.  
57. Given a 1.5 volt battery with a 500 mAh rating, how much current can it produce continuously for 25 hours?.  
58. Given a 9 volt battery with a 100 mAh rating, determine the total energy storage in joules.  
59. A 2000 count DMM with ±1% accuracy is used to measure the resistance of a spool of AWG 22 wire. If the measurement is 4.50 Ω, determine the length of the wire and the possible inaccuracy (in feet or meters).  
60. A length of AWG 26 wire is attached to one end of a length of AWG 32 wire. The total length of the two wires is 200 meters. Determine the length and resistance of each piece if the total resistance is 75 Ω.

---


# PDF Page 73

## Notes

♫♫

---


# PDF Page 74

## 3 Series Resistive Circuits

## 3.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Describe the differences between conventional current flow and electron flow.  
• Identify series resistive circuits that include one or more voltage sources or a single current source.  
• Compute equivalent resistance, and component and node voltages for series resistive circuits.  
• Compute circulating current and component powers for series resistive circuits.  
• Utilize Ohm's law, Kirchhoff's voltage law (KVL) and the voltage divider rule (VDR) to aid in the analysis of series resistive circuits.  
• Identify and describe the usage of potentiometers and rheostats.  
• Utilize computer simulation tools to investigate and verify basic electric circuit quantities such as component voltages.

## 3.1 Introduction

With the requisite background information of the first two chapters now behind us, in this chapter we shall begin our analysis of electrical circuits. Here we will introduce the most simple configuration, the series loop. It can contain any number of resistors and voltage sources, or in place of the voltage sources, a single current source. We shall examine how to determine the current flow through each component, the voltage across each component and the power either dissipated or generated by each component. Other practical issues will also be examined, such as the effect of component tolerance on the circuit parameters.

## 3.2 Conventional Current Flow and Electron Flow

Before we dive into series circuits we need to consider an interesting question involving the direction of current flow. Does it flow from positive to negative or from negative to positive? For that matter, does it even make a difference as far as our analyses will be concerned?

Benjamin Franklin (pictured in Figure 3.1) began experimenting with the phenomenon of electricity in 1746. In 1752 he performed his famous kite experiment proving that lightning is a form of electricity by capturing charge from storm clouds in a leyden jar (an early form of an electrical charge storage device)10. At this time the

<span id="page-73-0"></span>

10 It is worth noting that Franklin's kite was not struck by lightning. If it had been, he likely would have been killed. The hemp string that was used for the kite was sufficiently wet from rain that it was possible to transfer charge from the atmosphere to the leyden jar, and subsequently to a metal key which would emit a spark.

---


# PDF Page 75

modern concept of an atomic model with electrons and protons did not exist and electricity was conceived of as a sort of fluid. Franklin surmised that the “electrical flow” moved from positive to negative. This idea was accepted and became the conventional view. Today we call this idea conventional current flow. In this model, current flows from a more positive voltage to a less positive voltage. We know now that the electron is the charge carrier in metals and the electrons travel in the reverse direction. Essentially, Franklin guessed wrong. Electrons move from a lower potential to a higher potential. We call this model electron flow. For most work, engineers and technicians use conventional flow, although in some cases, such as the explanation of semiconductors, electron flow is easier to visualize for some people. In short, conventional flow exists for historical reasons, and it is the model used for most analyses, including this text.

You might think the current direction would make a big difference in an analysis; after all, it certainly makes a big difference if you drive a car in the wrong direction. It turns out that both forms will achieve the desired results, we just have to be consistent with the usage.

To better understand this, consider that the movement of a net negative charge in one direction can be thought of as a movement of a net positive charge in the other direction. That is, the movement of an electron creates a “hole” where it used to be and that hole is net positive. This is illustrated in Figure 3.2. Here we start at the top with a tube of identical marbles, all pushed to the right. In each step below it we move a marble to the left, mimicking the flow of electrons in a circuit. When we reach the bottom, each marble has been pushed left by one place. We can also arrive at the bottom drawing by simply taking the right-most marble in the top drawing and inserting it to the extreme left by jumping over the other three marbles. Here's the important bit: instead of imagining the marbles moving left, we can also think in terms of “negative space” and imagine the empty slot moving to the right. That's hole flow. The two views are functionally identical as they lead to the same outcome.

Figure 3.1 Benjamin Franklin: Technically incorrect but it doesn't really matter.

## 3.3 The Series Connection

The word circuit comes from the Latin root circ, meaning “ring” or “around”. An electrical circuit consists of at least one ring or loop through which current flows. For example, if we have a battery attached to a lamp as in Figure 3.3, the current exits the battery, flows through the lamp, and then returns to the other side of the battery creating a loop or completed circuit. Without a path back to the battery, current will not flow. Thus, if we cut one of the wires connecting the battery and lamp, there is no path for current and no current flows. This is referred to as an open circuit and is a common fault that occurs when electronic systems are dropped or struck forcefully. Obviously, this will tend to render the circuit unusable. In this example, the lamp will not illuminate. The opposite of the open circuit is the short

Figure 3.2

Electron versus hole flow.

Figure 3.3

Battery and lamp circuit.

Lamp

---


# PDF Page 76

circuit. In a short circuit, an unintended alternate path for current flow exists and this also can create a malfunction. In the case of our battery and lamp, a short circuit can occur if a piece of wire or metal accidentally fell across the terminals of the lamp. The current would then have a high conductance (i.e., low resistance) path around the lamp. The vast majority of the current would take this low resistance path instead of the higher resistance path presented by the lamp. The result would be that the lamp would not light. In either the open or short case, the light does not function but there is an important difference: for the short circuit, excessive current will flow out of the battery because there is little to resist the flow of current. Thus, the battery will be drained very quickly. For the open, no current flows and thus the battery is not drained.

Series connections are not limited to just two components. In general, a series connection is any connection of components configured such that the current through each component must be the same. This is illustrated in Figure 3.4. Inside each of the lettered boxes would be a component such as a resistor or a voltage source. Note that for each component, there is one entrance point and one exit point. No matter which box you pick, the current flowing through it must be the same as the current flowing into the next box or out of the preceding box, and it doesn't matter if you follow this path in a clockwise or counterclockwise fashion. Thus, this entire configuration is a series connection. The idea that current is consistent throughout should be selfevident. After all, the only way the current through, say, item B could be different from that flowing through item C or D is if some of it somehow “disappeared” along the way by magic. It is important to remember that consistent current is the hallmark feature defining a series connection:

The current is the same everywhere in a series connection.

It is possible that only a portion of a circuit exhibits a series connection. Consider the more complex diagram presented in Figure 3.5. Some of these items are in series and some are not. For example, items A and B are in series with each other but not in series with the remaining items. Why? Because if we imagine the current flowing through A and then through B they must be the same, however, once beyond B, the current could split and flow down other branches: a portion entering C, a portion entering D and the remainder flowing into E. On the other hand, items C and F are in series with each other because whatever current is flowing through one of them must be flowing through the other. Thus, items A and B are in series with each other and items C and F are in series with each other, although all four are not in series as a group.

It is possible that no two items in a circuit are strictly in series. We will see examples of this in upcoming chapters. Further, just because the currents through two items happen to be the same, that does not necessarily mean they are in series. Identical currents could be just a by-product of the component values chosen. For example,

## (2.1)

Figure 3.4

A generic series configuration.

Figure 3.5

A more complex configuration.

---


# PDF Page 77

even if items D and E in Figure 3.5 have the same numeric value for current, we would not say that they are in series, anymore than we would say that any two people with the same last name would have to be siblings.

## 3.4 Combining Series Components

Typically, a series connection will include multiple resistors. Referring back to the resistance equation presented in Chapter 2, Equation 2.11, we can see that resistors in series add.

| R = ρl A | - |
|----------|---|
|----------|---|

If we consider two identical resistors placed in series, one after the other as in Figure 3.6, the effective length would double while keeping the resistivity and area unchanged. The combined result would be a doubling of the resistance of just one of them. If we then generalize this to two arbitrary resistors of identical resistivity and area, the lengths would dictate the resistance of each, and the combined lengths would then reflect the resistance of the pair. We can generalize this further for N resistors. Thus we find that the equivalent resistance of a group of series resistors is their sum:

$$R _ { T o u d } = R _ 1 + R _ 2 + R _ 3 + \dots + R _ N \quad ( 3 . 2 )$$

Consequently, as resistors in series add, total resistance may be found by summing the individual resistors.

Figure 3.6

Resistors in series.

## Example 3.1

|                                                                                |                                                               | Figure 3.7                  |    |
|--------------------------------------------------------------------------------|---------------------------------------------------------------|-----------------------------|----|
| A string of resistors is placed in series as shown in Figure 3.7. Their values |                                                               | Resistor string for Example |    |
| are: 120 Ω, 390 Ω, 560 Ω and 470 Ω. Determine the equivalent series            |                                                               | 3.1.                        |    |
| value.                                                                         |                                                               | -                           |    |
| R1 R2                                                                          |                                                               |                             |    |
|                                                                                | \$R _ { T } = R _ { 1 } + R _ { 2 } + R _ { 3 } + R _ { 4 }\$ |                             | R3 |
|                                                                                | RT = 120 Ω+390 Ω+560Ω+470Ω                                    | R4                          |    |
| RT =1540Ω                                                                      |                                                               |                             |    |

Multiple voltage sources in series may also be added, however, polarities must be considered as opposing voltages partially cancel each other (i.e., adding a negative). This concept is presented in the next example.

---


# PDF Page 78

## Example 3.2

|                                                                           | Figure 3.8                 |
|---------------------------------------------------------------------------|----------------------------|
| Determine the equivalent series value of the voltage sources presented in | Voltage sources in series. |
| Figure 3.8.                                                               |                            |
|                                                                           | 3 V                        |
|                                                                           | 1                          |

If we use point b as our reference, by inspection the top of the 12 volt source is 12 volts above point b (reminder, the long bar denotes the positive terminal). Also, by inspection, the right side of the 3 volt source (point a) is negative with respect to its left side. As the left side of this source is connected to the positive terminal of the 12 volt source, then it too must be 12 volts above point b. As its right side is 3 volts less than this side, point a must be 3 volts less than 12 volts, or 9 volts above point b. Thus  $V _ { a b } = 9$  volts.

12 V

Chasing this further, if the 3 volt source had been flipped so that it had the same polarity as the  $1 2$  volt source (positive toward the right) then  $V _ { a b } = 1 5$  volts. If the 12 volt source had been flipped (positive toward bottom) with the  $3$  volt source as drawn originally, then  $V _ { a b } = - 1 5$  volts. If both sources had been flipped then  $V _ { a b } \! = \! - 9$  volts. Finally, if point  $a$  had been taken as the reference then these four potentials would have the opposite polarity because, by definition,  $V _ { b a } = - V _ { a b }$ .

In contrast to voltage sources, differing current sources are not placed in series as they would each attempt to establish a different series current, a practical impossibility. Refer to Figure 3.9 as a reminder! Figure 3.9 Placing current sources in series generally is evil.

## 3.5 Ohm's Law

In Chapter 2, the concept of resistance was introduced using the following generality:

Effect = Oppostion Cause

To review, the cause is a voltage source, the opposition is the resistance, and the effect is the resulting current. If the item the current passes through is linear, such as the simple resistors depicted in Figure 3.10, then this relationship can be rewritten as: Figure 3.10 Current-voltage plots for simple resistors. I

$$I = \frac { V } { R }$$

---


# PDF Page 79

or more commonly, solved for the voltage and expressed as:

V = I×R -

(3.3)

This is called Ohm's law, and is named in honor of Georg Ohm, a researcher from the early nineteenth century. It is, along with Kirchhoff's laws that we shall see shortly, one of the most important and useful equations available for the analysis of DC electrical circuits. For the sake of completeness, Ohm's law can also be visualized in terms of resistance:

R = I V -

All three forms of this equation are useful. For example, we can use the first version if we have a known voltage applied across a resistor and we want to determine the resulting current. Similarly, Equation 3.3 can be used to find the voltage drop across a resistor if we know the current through it. Finally, we can use the last version if we need to set the current to a certain value and have to find the resistance required to do so.

Example 3.3

Figure 3.11

A 9 volt battery is used in series to power a 40 Ω resistor as shown in Figure 3.11. Determine the circulating current. Also determine the minimum power rating for the resistor.

Circuit for Example 3.3.

I = I = 9 V 40 Ω  $I = 0 . 2 2 5 \, \mathrm { a m p s }$ 

From power law, Equation 2.7,

P = I×V P = 0.225 A×9 V P =2.025watts

Power could also be determined using V 2 /R or I2R. Try it. You should get the same result.

---


# PDF Page 80

## Computer Simulation

To verify the results of the preceding example, the circuit is entered into a simulator, as shown in Figure 3.12. Multisim™ is used here, although any quality circuit simulator will do. Virtual DMMs are used to measure the current and voltage. Remember, current is the rate of charge flow and is measured at a single point; the middle of a connecting wire if you will. Consequently, the ammeter is inserted between the battery and resistor. In contrast, voltage is a potential difference which implies two points for the measurement, and thus, the voltmeter is placed across the resistor.

Note the voltage is exactly 9 volts as expected. The current is just shy of the expected 225 milliamps. This is due to the fact that all real world ammeters exhibit some finite internal resistance. This extra resistance, though very much smaller than the resistor, adds to the total resistance and thus slightly decreases the current. The simulator has been programmed to mimic this behavior and thus we see a very slight decrease in the current in the simulation, which is precisely the effect we would see in a proper physical lab.

(၁)- 63%)

Figure 3.12

Multimeter-X... 224.999 mA 지 이 回 이 Set\_ • Multimeter-X... 9 v V \_\_\_ Set. \_\_\_

The circuit of Example 3.3 in a

simulator.

40 Ohm

This simulation uses virtual instruments because they echo the layout of a physical lab and offer some familiarity. Unfortunately, they become cumbersome in larger circuits. We shall look at other, more direct, simulation techniques later in this chapter.

---


# PDF Page 81

## Example 3.4

Refer to the battery and lamp circuit shown back in Figure 3.3. Determine the resistance of the lamp if the current flowing through it is 300 mA and the battery voltage is 6 volts. Also determine the power dissipated by the lamp.

$$R = \frac { V } { I }
R = \frac { 6 \text { V } } { 0 . 3 \text { K } }
R = 2 0 \Omega$$

From power law,

 $P = I ^ { 2 } \! \times \! R$   $P = 0 . 3 \, \mathrm { A } ^ { 2 } \! \times \! 2 0 \, \Omega$  P =1.8watts

Let's continue with a couple of examples utilizing current sources.

## Example 3.5

Figure 3.13

Determine the voltage developed across the resistor in the circuit of Figure 3.13. Also determine the power dissipated.

Circuit for Example 3.5.

V = I×R  $V = \, 1 0 \, \mathrm { \ m A } \times 2 . 2 \, \mathrm { k } \, \Omega$  V =22 volts

2.2 k

From power law,

$$P = I ^ { 2 } \! \times \! R
P = \left ( 1 0 \, \mathrm { \ m A } \right ) ^ { 2 } \! \times \! 2 . 2 \, \mathrm { k } \Omega
P = 0 . 2 2 \, \mathrm { \ w a t t s }$$

Computational hint: don't forget the “milli” part of the current (milli squared is micro).

---


# PDF Page 82

Determine the resistor value required in the circuit of Figure 3.14 in order for the source to generate 24 watts of power.

Figure 3.14 Circuit for Example 3.6.

First, note that power generated must equal power dissipated. Thus, the power generated by the source must equal the power dissipated by the resistor. From power law,

$$P = I ^ 2 \times R
R = \frac { P } { T ^ 2 }$$

R = (2 A) 24 W 2  $R = 6 \, \Omega$ 

As a crosscheck, note that Ohm's law indicates that a 6 Ω resistor would produce a 12 volt drop given a 2 amp current, and that 12 volts times 2 amps yields the expected 24 watts.

It is now time to move onto series circuits using multiple resistors and/or current sources.

## 3.6 Kirchhoff's Voltage Law (KVL)

Along with Ohm's law, the key law governing series circuits is Kirchhoff's voltage law, or KVL. Named after nineteenth century German physicist Gustav Kirchhoff, this law states that the sum of voltage rises and voltage drops around a series loop must equal zero (the rises and drops having opposite polarities). Alternately, it may be reworded as the sum of voltage rises around a series loop must equal the sum of voltage drops. As a pseudo formula:

$$\sum V \uparrow = \sum V \downarrow$$

(3.4) -

## The Voltage Divider Rule (VDR)

An outgrowth of KVL is the voltage divider rule (VDR). In a series connection, the current is the same through each component. Thus, the voltage drops in a series connection must be directly proportional to the size of the resistances: the larger the resistor, the larger its voltage, and the larger its share of the total voltage applied to the series connection. Thus, the voltage across any resistor must equal the net

---


# PDF Page 83

supplied voltage times the ratio of the resistor of interest to the total resistance:

 $V _ { R x } = E \cdot R _ X / R _ { T O L 4 L }$  - - (3.5)

In fact, Equation 3.5 is just a combination of two Ohm's law calculations into a single formula. The circulating current is equal to E/RTOTAL. This current is then multiplied by the resistor of interest (RX) to arrive at the voltage across that resistor (VRx). It is worth pointing out that “the resistor of interest” can, in fact, be the sum of multiple resistors in series. While VDR is not required for any particular analysis, it serves two purposes: first, it saves some time because it skips over the computation of current, and second, it reinforces the ideal of a proportional division of voltage in a series connection. For example, if there are two resistors in series and one of them is twice the size of the other, then it must be the case that the larger resistor sees twice the voltage of the smaller resistor.

## 3.7 Series Analysis

Ohm's law, Kirchhoff's voltage law, the voltage divider rule and series component combinations are the tools we will use to solve general series circuit problems. There are multiple techniques for analyzing these circuits:

• If all voltage source and resistor values are given, the circulating current can be found by dividing the equivalent voltage by the sum of the resistances. Once the current is found, Ohm's law can be used to find the voltage drops across individual resistors. Alternately, the individual voltage drops can be found using the voltage divider rule. At that point, power law can be used to find the power dissipation in each resistor or the power developed by the source(s).  
• If the circuit uses a current source instead of a voltage source, then the circulating current is known and the voltage drop across any resistor may be determined directly using Ohm's law.  
• If the problem concerns determining resistance values, the basic idea will be to use these rules in reverse. For example, if a resistor value is needed to set a specific current, the total required resistance can be determined from this current and the given voltage supply. The values of the other series resistors can then be subtracted from the total, yielding the required resistor value. Similarly, if the voltages across two resistors are known, as long as one of the resistance values is known, the other resistance can be determined using either the voltage divider rule or Ohm's law.

---


# PDF Page 84

Often, there will be more than one way to solve a given problem. We shall refer to these as solution paths. No particular path is “more correct” than any other, although some paths may be shorter or easier in a given case, as will be illustrated next.

## Example 3.7

Determine the voltage  $V _ { b }$  (i.e., the voltage across the  $1 0 0 ~ \Omega$  resistor) in the circuit of Figure 3.15. Also determine the circulating current. First, note that there is a single voltage source that will create a clockwise current flowing through the two resistors. KVL says that the combined drops across those resistors must equal the rise of the source, or 12 volts. One solution path involves first finding the total resistance. Dividing this into the source voltage will yield the current. Ohm's law can then be used to determine the resistor voltage.

$$R _ T = R _ 1 + R _ 2
R _ T = 2 0 0 \, \Omega + 1 0 0 \, \Omega
R _ { T } = 3 0 0 \, \Omega$$

$$I = \frac { E } { R _ r }$$

I = 12 V 300Ω I = 40 mA

$$V _ b = I \times R _ 2
V _ b = 4 0 \, \mathrm { m A } \times 1 0 0 \Omega
V _ b = 4 ~ \mathrm { v o l t s }$$

Figure 3.15 Circuit for Example 3.7. 200 b > 100

A second solution path involves first finding the resistor voltage via the voltage divider rule. The current can then be found via Ohm's law.

V b = E R2 RT

$$V _ b = 1 2 \text { V } \frac { 1 0 0 \Omega } { 3 0 0 \Omega }
V _ b = 4 \text { v o l t s }$$

I = R V b I 100 Ω 4V I = 40 mA

---


# PDF Page 85

## Computer Simulation

Let's verify the preceding example using a computer simulation. Instead of using virtual instruments, we shall use a more direct route, namely a listing of node voltages. A node voltage is the voltage at a given point with respect to some other point, normally ground, as in  $V _ { b }$  in the prior example. Note that as we treat connecting wires ideally (having no resistance), a node is the entire connection wire, not a specific location on it. Normally, simulators will automatically number each node in a circuit with ground being node 0. This method skips the entire business of inserting virtual meters in the circuit and reduces schematic clutter.

Figure 3.16

The circuit of Example 3.7 in the simulator.

hm

Note that ground is node 0, the power supply connection to the first resistor is node 1 and the connection between the two resistors is node 2. Thus, node 2 is Vb. A DC operating point analysis is performed. The results are shown in a separate output window, as depicted in Figure 3.17. The values are as expected and with no loading effects as might be seen with virtual instruments.

| Analysis Graphs | < @ | 3 |
|-----------------|-----|---|
|-----------------|-----|---|

Figure 3.17

| File | Edit | View | Tools |
|------|------|------|-------|
|------|------|------|-------|

Simulation results for the circuit of Figure 3.16.

이이모이 지머리의 비티리시도 되이쉬 » DC operating point

|                    | Operating Point |
|--------------------|-----------------|
| DC Operating Point |                 |
| \$1                | 12.00000        |
| \$ 2               | 4.00000         |
| vvibranch          | -40.00000m      |

---


# PDF Page 86

Determine the voltage  $V _ { a }$  (i.e., the voltage across the current source) in the circuit of Figure 3.18.

Figure 3.18 Circuit for Example 3.8.

Given the direction of the current source, the current will flow counterclockwise. This produces voltage drops (plus to minus) left to right across the 10 Ω, bottom to top across the 3 Ω, and right to left across the 1 Ω resistor. This means that node a is negative with respect to ground (i.e., the voltage keeps dropping across the resistors as we travel counterclockwise from ground, indicating that the resulting potential keeps getting more and more negative with respect to ground). To find Va, we may simply sum the resistors and then use Ohm's law to determine their combined voltage drop, which of course, must equal the voltage rise from the current source.

$$R _ T = R _ 1 + R _ 2 + R _ 3
R _ T = 1 \Omega + 3 \Omega + 1 0 \Omega
R _ { T } = 1 4 \, \Omega$$

5A

 $V _ a = - I \times R _ T$  Va =−5 A×14 Ω  $V _ a = - 7 0$  volts

One practical point when designing circuits is to appreciate the variations in current and voltage produced by component tolerances. For example, in the preceding problem, we determined that there will be 70 volts across the current source, but this assumes that the resistor values are exactly as stated. In the previous chapter we discovered that all resistor values will vary somewhat, and we grade this variation as a percent tolerance. Thus, if the true resistor values are off a bit, we would expect this to impact the associated voltages. Often, we would like to determine worst case values such as a maximum voltage or a minimum current. Sometimes these conditions occur when all resistors are at their maximum or minimum value. For example, the maximum value of source voltage in the previous problem occurs when all of the resistor values are at their maximum. This is not always the case, though. Sometimes the minima and maxima are achieved with odd combinations, such as one resistor being at maximum and another being at minimum. For instance, in the circuit used for Example 3.7,  $V _ { b }$  will be at minimum when  $R _ { 2 }$  is at minimum and when  $R _ { I }$  is at maximum. This can be verified easily using VDR.

## Computer Simulation

Along with worst case, we might also like to know the sort of typical spread we get on a particular parameter using normal component variations. This can be performed

---


# PDF Page 87

in a simulator and it is usually called Monte Carlo Analysis or something similar. Basically, the simulator computes a series of simulation runs, each with component values chosen randomly within the specified tolerances of the chosen components, mimicking the effect of pulling the components out of a parts bins. To illustrate the Monte Carlo technique, the circuit of Example 3.8 is entered in a simulator as shown in Figure 3.19.

Figure 3.19

The circuit of Example 3.8 in the simulator.

m 3 Ohm

The resistors are given 10% tolerances. Five runs are specified for node voltage 1 which is equivalent to  $V _ { a }$  in the original circuit. The results are shown in Figure 3.20. Note that the nominal value run indicates −70 volts as expected. The other runs show variations on this voltage, some above and some below the nominal result.

| Analysis Graphs                                 | 8 | Figure 3.20                                        |
|-------------------------------------------------|---|----------------------------------------------------|
| File Edit View Tools 이이미허의 지터리의 비이리시도 비이화시 허 되뢰 |   | Simulation results for the circuit of Figure 3.19. |
| Monte Carlo                                     |   |                                                    |

|                  | Monte Carlo Analysis |
|------------------|----------------------|
| \$1, Nominal Run | -70.00000            |
| \$1, Run #1      | -64.33357            |
| \$1, Run #2      | -70.54610            |
| \$1, Run #3      | -71.71302            |
| \$1, Run #4      | -72.15871            |
| \$1, Run #5      | -68.62405            |

|             |            | Run Log Descriptions                    |
|-------------|------------|-----------------------------------------|
| # of run    | time [sec] | output value                            |
| Nominal Run |            | -70 (same as nominal,                   |
| Run #1      |            | -64.3336 (8.0949% higher than nominal,  |
| Run #2      |            | -70.5461 (0.780143% lower than nominal, |
| Run #3      |            | -71.713 (2.44717% lower than nominal,   |
| Run #4      |            | -72.1587 (3.08387% lower than nominal,  |
| Run #5      |            | -68.624 (1.96564% higher than nominal,  |
|             |            | >                                       |

---


# PDF Page 88

## The Importance of Polarity

A key item of importance when analyzing series circuits, or indeed any electrical circuit, is noting the polarity of the voltages. This was apparent in Example 3.8. Determining polarity for voltage sources is easy as their polarity is fixed (positive is always at the “long bar” and negative at the “short bar”). The polarity of any resistor will depend on the direction of current flow. To avoid confusion we will use the following standard:

• Where conventional current enters a resistor, we label this point with a plus sign, and where the current leaves, a minus sign.  
• During analysis, moving from plus to minus is a voltage drop. That is, we are moving from a more positive or higher potential to a less positive or lower potential, thus “dropping” voltage.  
• Similarly, traversing from minus to plus is a voltage rise.

Remember, Kirchhoff's voltage law states that the sum of voltage rises around a series loop must equal the sum of voltage drops.

Along with determining the voltage across single resistors, we are often interested in determining the voltage between arbitrary points in a circuit. These may span several components. It is imperative that we know the polarities of the individual voltages in order to determine the voltage between any two circuit points. The foregoing is illustrated using the series circuit schematic of Figure 3.21.

Here, the two voltage sources,  $E _ { l }$  and  $E _ { 2 }$  , aid each other because they are both trying to establish a clockwise current. This produces a net voltage of  $E _ { l } + E _ { 2 }$ . Their polarities are fixed. The current direction will be as drawn because conventional current flows out of the positive terminal of a voltage source. The value of this current will be  $( E _ { l } + E _ { 2 } ) / ( R _ { l } + R _ { 2 } )$  via Ohm’s law. Knowing the direction of current, the polarities of the voltage drops across the two resistors may be found. The point where the current enters the resistor is positive, and negative where it exits. Once these are labeled, either Ohm's law or the voltage divider rule can be used to determine the voltages developed across the two resistors. Note that KVL states that the sum of these two resistor voltages must equal the net supplied voltage, or E1+E2 in this case.

To determine the voltage from point  $a$  to point  $c ,$  or  $V _ { a c }$  , we start at point  $a$  and sum the voltage drops and rises until we get to point  $c .$  Here, the voltage across  $R _ { I }$  shows up as a drop  $( +$  to  $-$  and taken as positive) and the voltage across  $E _ { 2 }$  shows up as a rise  $( -$  to  $+ ,$  and thus negative). The result is the voltage across  $R _ { l }$  minus the voltage across  $E _ { 2 }$ . Depending on the specific values, the sum may wind up being either a positive or negative value. If it's positive, this signifies that point a is at a higher potential than is point c. Conversely, if it's negative, this signifies that point a is at a lower potential than is point c. If we reverse the order, starting at point c and moving

Figure 3.21

A multi-source, multi-resistor

series circuit.

R1

---


# PDF Page 89

to point  $a ,$  or  $V _ { c a }$  we will wind up with the same voltage magnitude but the sign will flip. In the laboratory, the first point letter (the  $a$  in  $V _ { a c }$ ) is where the red lead of the voltmeter is connected and the second letter is where the black lead is connected. As a reminder, if a single connection point is used, as in Va, the second letter is assumed to be ground. Thus,  $V _ { a }$  is the voltage from point  $a$  to ground.

To illustrate the importance of voltage source polarity, consider the series circuit shown in Figure 3.22. This circuit is identical to the previous circuit with the exception that the polarity of source  $E _ { 2 }$  has been flipped. This can have a drastic change on the resulting current and voltage drops. For example, if  $E _ { 2 }$  is larger than  $E _ { l }$  the net supplied voltage will be  $E _ { 2 } { - } E _ { l }$  and the direction of conventional current will be as drawn. Effectively,  $E _ { 2 }$  will be charging  $E _ { 1 } .$  Note that this is opposite to the prior circuit. Because both the direction and the magnitude of the current have changed, the voltage drops and polarities of  $R _ { I }$  and  $R _ { 2 }$  will change. Consequently, any point-to-point voltage, such as  $V _ { a c }$  will also change.

Figure 3.22 Series circuit with altered polarity. R1

## Example 3.9

Determine the voltages  $V _ { b }$  and  $V _ { c a }$  in the circuit of Figure 3.23. The first step here would be to note that the two sources are in opposition. The result is an effective source of 10.5 volts with the same polarity as the 12 volt source, meaning it creates a clockwise current (rather the opposite of Figure 3.22). The total resistance will be the sum of the resistors, or 500 Ω. From this we can compute the current and then the voltage drops across each resistor. The polarity across the 100 Ω will be + to − left to right, and across the 400 Ω it will be + to − right to left. The polarities for both sources are top to bottom + to −. This is shown in Figure 3.24.

I = ETotal RTotal I = 10.5 V 500 Ω

I = 21 mA

Figure 3.23 Circuit for Example 3.9.

12V 100 m

$$V _ { 1 0 0 } = I \times R _ { 1 0 0 }$$

$$V _ { 1 0 0 } = 2 1 ~ \mathrm { m A } \times 1 0 0 \Omega
V _ { 1 0 0 } = 2 . 1 \, \mathrm { v o l t s }$$

$$V _ { 4 0 0 } = I \times R _ { 4 0 0 }$$

$$V _ { 4 0 0 } = 2 1 \ \text { m A } \times 4 0 0 \Omega$$

$$V _ { 4 0 0 } = 8 . 4 \text { v o l t s }$$

Figure 3.24

Circuit for Example 3.9 with current direction and voltage polarities shown.

To find  $V _ { b }$  we start at node  $b$  and work our way to ground, summing the potentials as we go. First we see the 1.5 volt source. Even though this is a

---


# PDF Page 90

source, it is still considered a voltage drop because the polarity is + to −. The polarity on the 400 Ω resistor is the same, so we add in its 8.4 volts for 9.9 volts total. That is, node b is 9.9 volts above ground.

For  $V _ { c a }$  we proceed similarly. Starting at node  $c$  we move through the  $1 . 5$  volt source, but this time the polarity is − to +, or a rise of 1.5 volts (i.e., taken as negative). Now at node b, we continue through the 100 Ω resistor, also seeing a − to + polarity, or a rise of 2.1 volts. That adds up to 3.6 volts in magnitude, however, the starting node is lower than the ending node, thus  $V _ { c a } = - 3 . 6$  volts. We could also say  $V _ { a c } = 3 . 6$  volts.

Back in Chapter 2 the height analogy for voltage was presented. This can be applied nicely in the prior example. You can think of ground as literally ground: the earth under your feet. Voltage rises would be like climbing up a ladder and voltage drops would be like climbing down a ladder. Think of each volt as being analogous to one foot or one meter. Thus, for Vb, you climb up the ladder 8.4 feet for the 400 Ω and another 1.5 feet for the 1.5 volt source, leaving you 9.9 feet (volts) above the ground. Therefore,  $V _ { b }$  must be positive with respect to ground by  $9 . 9$  volts. This analogy works for voltages below ground as well: just think in terms of digging a hole. For voltages that are not referenced to ground, think of climbing up and down ladders, and then comparing the height of where you stopped to the height of where you started.

Precisely labeling every voltage polarity may seem like unnecessary work, but as circuit complexity increases so does the opportunity for polarity errors. This important step should not be omitted. Consider the following example which is only slightly more complex than the one preceding.

Example 3.10

| Determine the voltage Vbe in the circuit of Figure 3.25.                                                                                                                                                                                                                     | Figure 3.25 Circuit for | Example 3.10. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|---------------|
| The 24 volt and 6 volt sources are aiding each other while the 4 volt source is in opposition. The result is an effective supplied potential of 26 volts with a current circulating counterclockwise. The current direction and voltage polarities are shown in Figure 3.26. | 10 k 6 a m              | 6 V           |
| First, find the circulating current and then find the voltage drops across the resistors of interest. The total resistance is the sum of the three, or 13 kΩ.                                                                                                                | 2 k                     | d e 1 k       |

---


# PDF Page 91

I = ETotal  $R _ { T o t a l }$  I 26 V = 13 k Ω I = 2 mA  $V _ { 1 0 \text { k } } = I \times R _ 1$   $V _ { 1 0 k } = 2 \ \text { m A } \times 1 0 \text { k } \Omega$  V10k = 20 volts -

Figure 3.26 Circuit for Example 3.10 with current direction and voltage polarities shown. 6 V 10 k b

Similarly,  $V _ { 2 k } = 4$  volts and  $V _ { l k } \! = \! 2$  volts with the polarities shown. To determine  $V _ { b e }$  we can start at node  $b$  and move to node  $e$  by either going to the left or right side. We shall do both and compare the results.

w. m 2 k

Going to the left, we see + to − 20 volts across the 10 kΩ, − to + 24 across the left side source, and then + to − 4 volts across the 2 kΩ. This adds up to 0 volts, meaning that nodes b and e are at the same potential! Double checking by going down the right side we see + to − 6 volts for the top source, − to + 4 volts for the right side source, and finally − to + 2 volts for the 1 kΩ. This is also 0 volts, as expected.

It is important to understand that saying  $V _ { b e } = 0$  volts does not imply that  $V _ { b }$  or  $V _ { e }$  are 0 volts. In fact, we can see that  $V _ { e }$  is below ground by the voltage dropped across the 2 kΩ, or −4 volts. Similarly, Vb is above node a by 20 volts, and node a itself is 24 volts below ground given the polarity of the left side source. The result, once again, is −4 volts.

One more example to better illustrate the voltage divider rule in a larger circuit.

## Example 3.11

| Determine the voltages, Vb, Vd, and Vbd in the circuit of Figure 3.27.                                                                                                                                                                                                                                                                                                                                                                                                                   | Figure 3.27 Circuit for Example 3.11. |          |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|----------|
| While we could find the circulating current, then use Ohm's law to find the individual voltage drops, and finally add these pieces to find the potentials we're looking for, we shall instead focus on using VDR which may be faster.                                                                                                                                                                                                                                                    |                                       | 4 k      |
| The voltage divider rule states that the voltage across any resistor or group of resistors in a series loop is proportional to their resistance compared to the total resistance in that loop. The total resistance in this circuit is 12 kΩ. To find the voltage across any resistor or group of resistors, we simply make a ratio of the resistance of interest to the total resistance and multiply by the applied source voltage. Numbering the resistors R1 at top to R4 at bottom: | 36                                    | 2 k 4.5k |

---


# PDF Page 92

## Vd = E R4 RT

 $V _ d = 3 6 \text { V } \frac { 4 5 \text { k } \Omega } { 1 2 \text { k } \Omega }$   $V _ d = 1 3 . 5$  volts  $V _ b = E \frac { R _ 2 + R _ 3 + R _ 4 } { R _ 2 }$  RT  $V _ b = 3 6 \text { V } \frac { 8 \text { k } \Omega } { 1 2 \text { k } \Omega }$   $V _ b = 2 4 \text { v o l t s }$   $V _ { k d } = E \frac { R _ 2 + R _ 3 } { R }$   $V _ { k d } = 3 6 \text { V } \frac { 3 . 5 \text { k } \Omega } { 1 2 \text { k } \Omega }$   $V _ { b d } = 1 0 . 5 \text { v o l t s }$ 

There is another way to find  $V _ { b d }$  here, and that’s to notice that by definition  $V _ { b d } = V _ { b } - V _ { d } .$  Therefore,  $V _ { b d } \! = \! 2 4$  volts  $- 1 3 . 5$  volts, or 10.5 volts.

## 3.8 Potentiometers and Rheostats

Some applications require the use of variable resistances. One example is a basic volume control, but other examples include equipment calibration and user adjustable parameters such as the bass, treble and balance controls on a home audio system. Adjustable resistances fall under two categories, potentiometers and rheostats. Generally, these would be the same physical device, with the application and usage determining its name.

A potentiometer is a resistor with three leads. Along with the typical end leads, there is a third lead referred to as the wiper or tap. This third lead is connected to a small metallic arm that makes contact with the resistive material and which can be moved along the length of the material. Potentiometers, or pots for short, often are formed in a circular shape (rotary travel) but they can also be in the form of a straight line (linear travel). Several different types are shown in Figure 3.28. The larger circular units with shafts and the straight unit at the top are designed to be adjusted by the end user (appropriately stylish knobs being attached to said shafts, of course), while the smaller units are intended to be adjusted only by a technician (note the small adjustment screw slots intended to receive fine screwdrivers). The smaller units are designed to be mounted directly on a printed circuit board while the user adjustable units are mounted on a front panel, and have wiring lugs instead of straight leads.

---


# PDF Page 93

Figure 3.28 A variety of potentiometers.

A cutaway view of a rotary panel mount pot with its back casing removed is shown in Figure 3.29.

Most circular potentiometers utilize a 270° rotation from end to end, also known as “3/4 turn”. Some precision pots used for calibration may use an internal worm gear to move the wiper and achieve 20 or more turns to shuttle the wiper from one end to the other. This results in the ability to make very fine adjustments. The rectangular units in the right-center of Figure 3.28 are examples of this type.

The schematic symbol for a basic potentiometer is shown in Figure 3.30. For convenience, its terminals are labeled A and B for the two ends, and W for the wiper arm.

A pot can be visualized as two resistors in sequence with a tap between them. The total resistance never changes. What does change is the ratio of the two pieces.

 $R _ { A B } = R _ { A W } + R _ { M B }$  - (3.6)

<span id="page-92-0"></span>At the extreme left of travel,  $R _ { 4 W }$  will be 0 and  $R _ { W B }$  will be equal to  $R _ { A B }$ . At the extreme right,  $R _ { 4 W }$  will equal  $R _ { A B }$  and  $R _ { W B }$  will be 0. If the wiper is precisely in the middle, then  $R _ { A W } = R _ { W B } = R _ { A B } / 2$  , and so on 11.

Figure 3.29 Cutaway view of a rotary potentiometer.

Resistive Element

Wi

11 This 50/50 division is true if the pot has a linear taper, meaning that the resistance change is proportional to the wiper position. While this is typical, it is possible to have a taper that is not linear for special applications, such as audio taper. In these devices the resistance ratio at mid-position might be something like 10/90 instead of 50/50. This would be desired for a volume control because the human ear responds to changes in sound pressure in a logarithmic fashion. Using a linear taper pot would result in a volume control that is too sensitive at one end and yet produces hardly no change at the other end.

---


# PDF Page 94

As a result, potentiometers are very useful as controllable voltage dividers (hence the name). Sometimes it is desirable to control two signals simultaneously from a single knob (e.g., one volume knob for a hi-fi stereo controls both the left and right channels). For this application, multiple resistive elements can be stacked and use a common shaft to control all of the wiper arms in tandem. These are known as ganged potentiometers. The tall, round unit in the left-center of Figure 3.28 is a dual gang pot. Note that it has a total of six solder lugs, three for the top element and three for the back element. Finally, unlike fixed resistors, pots are available in limited sizes. Typical values use multiples of 1 or 5 for the total resistance (for example, 1 kΩ, 5 kΩ, 10 kΩ, etc.) although a limited selection of other sizes are also available.

If only the wiper and only one of the two end terminals is used, then the device is referred to as a rheostat. Rheostats are often used to limit current. The value of the rheostat ranges from 0 up to the nominal value of the potentiometer. The schematic symbols for a rheostat are shown in Figure 3.31. The ANSI symbol is shown at the left and the IEC version at the right.

Time for a couple of examples.

Figure 3.30 Schematic symbol for a potentiometer, with labels.

## Example 3.12

For the circuit depicted in Figure 3.32, determine the maximum and minimum voltages for Vc, as well as its value when the pot is adjusted to midway (assume linear taper).

The voltage divider rule states that the voltage across any resistor or group of resistors in a series loop is proportional to their resistance compared to the total resistance in that loop. The total resistance in this circuit is 8 kΩ. The voltage at node c will depend on the setting of the pot. The maximum voltage occurs when the wiper is all the way up, contacting node b.

A - W B

Figure 3.31 Schematic symbols for a rheostat: ANSI (right) and IEC (left).

Figure 3.32

Circuit for Example 3.12.

$$V _ c ( m a x ) = E \frac { R _ s } { R _ r }
V _ c ( m a x ) = 1 6 \text { V } \frac { 6 \text { k } \Omega } { 8 \text { k } \Omega }$$

 $V _ c ( m a x ) = 1 2$  volts

For the minimum case, the wiper is set all the way down, contacting node d.

2 k b m 16 V

---


# PDF Page 95

$$V _ c ( m i n ) = E \frac { R _ f } { R _ r }
V _ c ( m i n ) = 1 6 \text { V } \frac { 1 } { 8 \text { k } \Omega }
V _ c ( m i n ) = 2 \text { v o l t s }$$

For the midway case, the pot can be treated as two 2.5 kΩ resistors.

$$V _ c ( m i d ) = E \frac { R _ s } { R _ r }
V _ c ( m i d ) = 1 6 \text { V } \frac { 3 . 5 \text { k } ( \Omega ) } { 8 \text { k } \Omega }
V _ c ( m i d ) = 7 \text { v o l t s }$$

Note that the mid-position achieves a voltage midway between the extremes. Thus the pot allows a range of voltage adjustment between a minimum of 2 volts and a maximum of 12 volts. The upper and lower fixed resistors serve to set these limits. The larger the values of these resistors compared to the value of the pot, the more narrow the range of adjustment. If these two resistors were excluded, the pot would allow the entire range of adjustment, from ground (0 volts) up to the power supply value of 16 volts.

## Example 3.13

|                                                                                                                                                               | Figure 3.33               |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| The potentiometer in the circuit of Figure 3.33 is connected as a rheostat.                                                                                   | Circuit for Example 3.13. |
| Determine the maximum and minimum current in the circuit.                                                                                                     | 10 k                      |
| The rheostat will present a resistance value between 0 Ω and 10 kΩ. The maximum current case occurs when the wiper is set to the extreme left, producing 0 Ω. | 50                        |

 $I ( m a x ) = \frac { E } { R _ r }$  I (max) = 1 kΩ 50 V  $I \left ( m a x \right ) = 5 0 ~ \mathrm { m A }$ 

For the minimum case, the wiper is set all the way to the right, producing the full 10 kΩ.

---


# PDF Page 96

## 3.9 Summary

Electrons are the charge carrier in metals. Their direction of travel, called electron flow, runs from the negative terminal of a voltage source to the positive terminal. The more commonly used conventional current flow runs from the positive terminal to the negative terminal. As conventional current enters a resistor, we mark this point as positive, and where it exits, negative. Thus, any voltage with a + to − polarity is deemed a voltage drop (which dissipates energy in a resistor). A polarity of − to + is deemed a voltage rise.

A series connection is any connection in which the current through one component must be identical to the current flowing through any other component in that connection. In other words, the current exiting any component must be the only current flowing into the next component in line; there can no intervening connections for current flow to or from other parts of the circuit. The equivalent resistance of a string of resistors placed in series is simply the sum of their resistance values. Consequently, the larger resistors dominate the equivalent value.

Ohm's law states that the voltage across a resistor must equal the product of its resistance and the current flowing through it.

Kirchhoff's voltage law (KVL) states that the sum of voltage rises around any series loop must equal the sum of voltage drops around that loop. Alternately, it may be stated as the sum of voltage rises and drops around a series loop must be zero, as the rises and drops have opposite polarity.

The voltage divider rule (VDR) is a convenient computational shortcut based on Ohm's law and KVL. It states that the voltage across any given resistor or group of resistors in a series connection is proportional to their resistance as a percentage of the total resistance. For example, if a resistor makes up one quarter of the total resistance in a series string of resistors, then that resistor will get one quarter of the total voltage applied to that string.

A potentiometer, or pot, is a three terminal variable resistance. The resistance of the entire device is fixed, however, a third lead is attached internally to an adjustable wiper, effectively creating two resistors. The sum of the two parts always equals the nominal value of the pot with the values of each piece being determined by the position of the wiper. Pots may be either rotary or linear (straight line) in motion and

---


# PDF Page 97

are used typically to adjust a voltage level. If the wiper and only one of the end terminals is used, the device is called a rheostat. A common application for a rheostat is the control of current.

Finally, computer simulation tools may be used to build virtual circuits and determine various parameters such as voltages and currents. They may use virtual instruments that echo real world instruments or they may use more direct means, offering results in the form of tables.

## Review Questions

1. Describe the differences between electron flow and conventional current flow.  
2. Define the term series connection.  
3. How is the equivalent resistance for a string of series connected resistors computed? Is the process identical for series connected voltage sources?  
4. Why are current sources generally not placed in series?  
5. Define Ohm's law.  
6. Define Kirchhoff's voltage law.  
7. Define the voltage divider rule.  
8. What is meant by a Monte Carlo analysis?  
9. What is the difference between a potentiometer and a rheostat?

## 3.10 Exercises

## Analysis

1. For the circuit of Figure 3.34, determine the circulating current.

Figure 3.34

2. For the circuit of Figure 3.35, determine the circulating current.

Figure 3.35

---


# PDF Page 98

3. For the circuit of Figure 3.34, determine the power dissipated in the resistor.  
4. For the circuit of Figure 3.35, determine the power dissipated in the resistor.  
5. Determine the voltage at the open terminals of Figure 3.36.

Figure 3.36

6. Determine the voltage at the open terminals of Figure 3.37.

Figure 3.37

7. Determine the voltage at the open terminals of Figure 3.38.

Figure 3.38

8. Determine the equivalent resistance of circuit shown in Figure 3.39.

3.3

Figure 3.39

---


# PDF Page 99

9. Determine the equivalent resistance of circuit shown in Figure 3.40.

Figure 3.40

10. Determine the equivalent resistance of circuit shown in Figure 3.41.

Figure 3.41

11. For the circuit of Figure 3.42, determine the circulating current.

Figure 3.42

12. For the circuit of Figure 3.42, determine the voltages across each resistor and find  $V _ { a b }$ .  
13. Given the circuit of Figure 3.42, determine the power dissipated by each resistor and the power delivered by the source.

---


# PDF Page 100

14. For the circuit of Figure 3.43, determine the circulating current.

Figure 3.43

15. Given the circuit of Figure 3.43, determine the voltages across each resistor and find  $V _ { b a }$ .  
16. For the circuit of Figure 3.43, determine the power dissipated by each resistor and the power delivered by the source.  
17. For the circuit of Figure 3.44, determine the circulating current.

Figure 3.44

18. For the circuit of Figure 3.44, determine the voltages across each resistor and find Va.  
19. For the circuit of Figure 3.45, determine the circulating current and indicate all voltage polarities.

200 Figure 3.45

20. Given the circuit of Figure 3.45, determine the voltages across each resistor and find  $V _ b$ ,  $V _ { b c }$ , and  $V _ { c a }$ .  
21. For the circuit of Figure 3.45, determine the power delivered by the source.

---


# PDF Page 101

22. For the circuit of Figure 3.46, determine the circulating current and indicate all voltage polarities.

Figure 3.46

23. Given the circuit of Figure 3.46, determine the voltages across each resistor and find  $V _ c , V _ { a c }$ , and  $V _ a$ .  
24. For the circuit of Figure 3.46, determine the power dissipated by the 10 Ω resistor.  
25. For the circuit of Figure 3.47, determine the circulating current and indicate all voltage polarities.

Figure 3.47

26. For the circuit of Figure 3.47, determine the voltages across each resistor and find  $V _ b$ ,  $V _ c$ , and  $V _ { c a }$ .  
27. Referring to the circuit of 3.48, determine the voltages across each resistor and find  $V _ b$ ,  $V _ c$ , and  $V _ { a c }$ .

Figure 3.48

28. Referring to the circuit of Figure 3.48, determine the circulating current and indicate all voltage polarities.

---


# PDF Page 102

29. Given the circuit of 3.49, determine the voltages across each resistor and find  $V _ b , \, V _ c$  , and  $V _ { a c }$ .

Figure 3.49

30. Referring to the circuit of Figure 3.49, determine the circulating current and indicate all voltage polarities.  
31. Given the circuit of 3.50, determine the circulating current and indicate all voltage polarities.

Figure 3.50

32. Referring to the circuit of Figure 3.50, determine the voltages across each resistor and find  $V _ b$ ,  $V _ c$ , and  $V _ { a c }$ .  
33. Given the circuit of 3.51, determine the circulating current and indicate all voltage polarities.

Figure 3.51

34. Referring to the circuit of Figure 3.51, determine the voltages across each resistor and find  $V _ b$ ,  $V _ c$ , and  $V _ { a c }$ .

---


# PDF Page 103

35. Using the voltage divider rule, determine the voltages  $V _ { b } , \, V _ { c }$  and  $V _ { a c }$  for the circuit shown in Figure 3.52.

Figure 3.52

36. Using the voltage divider rule, determine the voltages  $V _ { b } , \, V _ { c }$  and  $V _ { b d }$  for the circuit shown in Figure 3.53.

Figure 3.53

37. For the circuit of Figure 3.53, determine  $V _ { b }$  if the 4  $\mathrm { k \Omega }$  resistor is accidentally shorted. How does this compare to the original circuit?  
38. For the circuit of Figure 3.53, determine Vb if the 4 kΩ resistor is accidentally opened. How does this compare to the original circuit?

---


# PDF Page 104

39. Given the circuit shown in Figure 3.54, find the voltage drop across the resistor.

Figure 3.54

40. Given the circuit shown in Figure 3.55, find the voltage drops across the resistor.

Figure 3.55

41. Find the voltage drops across the resistors in the circuit of Figure 3.56.

Figure 3.56

42. Find the voltage drops across the resistors in the circuit of Figure 3.57.

1 k m Figure 3.57

---


# PDF Page 105

43. Find the voltage drops across the resistors in the circuit of Figure 3.58.

Figure 3.58

44. Find the voltage drops across the resistors in the circuit of Figure 3.59.

Figure 3.59

45. The circuit of Figure  $3 . 6 0$  uses a linear taper potentiometer. Determine  $V _ { b }$  when the wiper arm is at position a, position b, and at the halfway point.

Figure 3.60

46. What is the maximum current flowing through the potentiometer of Figure 3.60? At what position(s) does this occur?

## Design

47. Redesign the circuit of Figure 3.34 using a new resistor such that the current from the 12 volt battery is 0.1 A.  
48. Redesign the circuit of Figure 3.35 using a new resistor such that the current from the 9 volt battery is 2 mA.  
49. For the circuit of Figure 3.39, find the value of a series voltage source that would generate 1 mA of current if it was connected across the terminals.

---


# PDF Page 106

50. For the circuit of Figure 3.41, find the value of a series voltage source that would generate 1 mA of current if it was connected across the terminals.  
51. Determine values for the resistors in Figure  $3 . 6 1$  such that  $R _ { I }$  is four times the size of  $R _ 2$  and  $R _ 2$  is three times the size of R3, with the total resistance equaling 8 kΩ.

Figure 3.61

52. For the circuit shown in Figure 3.62, determine values for  $R _ { I }$  and  $R _ { 2 }$  such that  $V _ { a b }$  is 6 volts if  $E$  is a  $9$  volt battery and the total current draw is 20 mA.

Figure 3.62

53. Consider the circuit shown in Figure 3.63. If all resistors have the same value, determine that value if E, a 24 volt source, generates a total power of 10 watts.

Figure 3.63

---


# PDF Page 107

54. For the circuit shown in Figure 3.64, determine values for  $R _ { I }$  and  $R _ { 2 }$  such that  $V _ { a b }$  is 6 volts if  $I$  is a 2 mA source and the total voltage drop is 24 volts.

## Figure 3.64

55. Consider the circuit of Figure 3.53. Is it possible to add a fifth resistor such that the circulating current is 0.1 mA? If so, what is that resistor value?  
56. Consider the circuit of Figure 3.53. Is it possible to add a fifth resistor such that the circulating current is 2 mA? If so, what is that resistor value?

## Challenge

57. Assume that two AA cells,  $E _ { l }$  and  $E _ { 2 } ,$  rated at  $9 0 0$  mAh each are used to drive a 2 watt lamp as shown in Figure 3.65. Determine the expected life of the batteries.

## Figure 3.65

58. Given the circuit of Figure 3.66, determine the required values of E, R1, R2 and  $R _ 3$  if there is one volt across  $R _ 3$  , the total current draw is  $1 0$  mA, the voltage across  $R _ { l }$  is twice the size of voltage across  $R _ { 2 }$  and the power dissipation in  $R _ 2$  is 100 mW.

Figure 3.66

---


# PDF Page 108

59. Given the circuit of Figure 3.66, determine the required source voltage if R1 is 1 kΩ, R2 is 1 kΩ, the power dissipation in R1 is 4 mW and the power dissipation in  $R _ 3$  is 2 mW.  
60. Given the circuit of Figure 3.67, determine  $V _ { c } , \, V _ { d b }$  and  $V _ { c e }$ .

10 V Figure 3.67 mm, d 8 k

61. Given the circuit of Figure 3.67, determine  $V _ { a c } , \, V _ { e b }$  and  $V _ { d }$ .  
62. Refer to the circuit of Figure 3.53. Assuming each resistor has a 10% tolerance, determine the maximum and minimum values for Vc.

## Simulation

63. Simulate the solution of design problem 43 and determine if the values produce the required results.  
64. Perform a DC simulation on the circuit of Figure 3.46 and find all of the node voltages along with the circulating current.  
65. Perform a DC simulation on the circuit of Figure 3.47 and find all of the node voltages along with the circulating current.  
66. Perform a DC simulation on the circuit of Figure 3.59 and find all of the node voltages.  
67. Perform a DC simulation on the circuit of Problem 34 and find all of the node voltages.  
68. Perform a DC simulation on the circuit of Problem 36 and find all of the node voltages.  
69. Simulate the solution of Challenge problem 58 and determine if the values produce the required results.  
70. Simulate the circuit of Figure 3.67 (Challenge problems 60 and 61) and determine if the node voltages produced match the expected results.  
71. Perform a Monte Carlo simulation on the circuit of Figure 3.52. Set each resistor to  $5 \%$  tolerance and run at least ten variations for  $V _ { b }$  to determine a typical spread of values.

---


# PDF Page 109

BENJAMIN FRANKUIN?

YES

I BRING A MESSAGE FROM THE FUTURE! I DONT HAVE MUCH TIME. WHAT IS T?

THE CONVENTION YOU'RE SETTING FOR ELECTRIC CHARGE IS BACKWARD. THE ONE LEFT ON GLASS BY SILK SHOULD BE THE NEGATINE CHARGE.

WE WERE GOINS TO USE THE TIME MACHINE TO PREVENT THE ROGOT APOCALYPSE, BUT THE GUY WHO BUILT IT WAS AN ELECTRICAL ENGINEER.

Source: www.xkcd.com

This page intentionally left not blank.

---


# PDF Page 110

## 4 Parallel Resistive Circuits

## 4.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Identify parallel resistive circuits that include a single voltage source or one or more current sources.  
• Compute equivalent resistance of parallel resistive networks.  
• Determine the equivalent of multiple parallel current sources.  
• Compute component and total current for parallel resistive networks.  
• Compute system voltage and component powers for parallel resistive networks.  
• Utilize Ohm's law, Kirchhoff's current law (KCL) and the current divider rule (CDR) to aid in the analysis of parallel resistive circuits.  
• Describe the function of fuses and circuit breakers.

## 4.1 Introduction

In the preceding chapter we examined series circuits, starting with series configurations of resistors and voltage sources. In this chapter we shall examine the “mirror twin” of series circuits, namely parallel circuits. Again, we shall begin by defining the parallel configuration, and explore how to combine sources and resistors in parallel. From there we shall introduce new laws and rules unique to parallel configurations. For everything said about series circuits, there are corresponding statements regarding parallel circuits. Just as there were specific laws and techniques useful in the series case, such as Kirchhoff's voltage law and the voltage divider rule, there are corresponding laws and techniques useful in the series case (e.g., Kirchhoff's current law and the current divider rule).

A parallel circuit may contain any number of resistors and current sources, or in place of the current sources, a single voltage source. We shall examine how to determine the current flow through each component, the voltage across each component and the power either dissipated or generated by each component. As usual, other practical issues will also be examined along with appropriate computer simulations.

Parallel circuits are in many ways the complement of series circuits. The hallmark of a series connection is that all components in that connection see the same current. Similarly, the most notable characteristic of a parallel connection is that all components see the same voltage. This implies that parallel connections have only two nodes, or two points of connection upon which everything is connected. Just as a series connection can be envisioned as a sort of chain with every element a link in that chain, a parallel connection can be envisioned as a sort of ladder with every element a rung on that ladder.

---


# PDF Page 111

## 4.2 The Parallel Connection

Consider the generic layout of Figure 4.1, each component represented by a box. Although it may be drawn oddly, there are only two common connection nodes in this configuration: one along the top and the other along the bottom (if you're having difficulty seeing the bottom node, simply slide box E to the right and then rotate it counterclockwise 180 degrees so that its bottom winds up on top). Each of these blocks is like a rung on a ladder. If we were to take a voltmeter and place it across any of these blocks, the meter would read the same voltage across each because the probes are always contacting the same two nodes (remember, ideally the connecting wires have negligible resistance). Thus, we come to the first observation of parallel circuits:

In a parallel connection the voltage is the same across each component. (4.1) A more complex configuration is shown in Figure 4.2. In this layout some elements are in series and some are in parallel. Only elements D and E are strictly in parallel here as they are the only two that connect to the same two nodes, and thus must see the same voltage. Items C and F might at first appear to be in parallel with them but upon closer inspection it should be noted that C and F are in series with each other. That is, C and F will split the voltage that D or E sees, in accordance with the voltage divider rule. In other words, it is not true that the voltage across C or across F must be the same as the voltage across D or E. The same can be said for items A and B.12

## 4.3 Combining Parallel Components

Our first step is to determine how to combine parallel components in order to create a single equivalent component. Unlike series connections, this can be a little more time consuming.

Figure 4.1

A parallel configuration.

Figure 4.2

A more complex configuration.

## Sources in Parallel

<span id="page-110-0"></span>First, voltage sources are not placed in parallel as a general rule, see Figure 4.3. The reason is because a parallel connection requires the same voltage across each component. This would be impossible to achieve with each source trying to maintain a different voltage across the same two nodes. This may result in damage to the sources (e.g., exploding batteries). The main exception to this rule is if the sources have the same potential and the goal is to extend operational life (e.g., multiple D cell batteries in parallel).

12 What can be said is that the series combination of C and F together is in parallel with D which is, in turn, in parallel with E. This is the basic idea behind series-parallel networks, the theme of the next chapter.

Figure 4.3

Do not place voltage sources in parallel.

---


# PDF Page 112

When it comes to current sources, they may simply be added together, however, like series voltage sources, polarity is important. Referring to the three parallel current sources in Figure 4.4, the middle and right sources are pumping current into the top node while the left source is feeding the bottom node. You can also think of the left source as draining the top node. Thus, these three sources together behave like a single source of five amps feeding the top node (eight amps in, three amps out).

## Resistors in Parallel

When placed in parallel, resistor values do not add they way they do in series connections. The reason for this is obvious if we look at the basic resistance equation from Chapter 2, Equation 2.11:

Figure 4.4 Current sources in parallel.

## R = ρl A

If we consider two identical resistors placed in parallel, side by side as in Figure 4.5, the effective area would double while keeping the resistivity and length unchanged. The combined result would be a halving of the resistance of just one of them. Thus we see that placing resistors in parallel results in a decrease in net resistance, the opposite of the series case.

This situation is simplified if we consider conductance instead of resistance. Recalling that conductance, G, is the reciprocal of resistance, we can rewrite the resistance equation:

| G = ρl A - | - - |
|------------|-----|
|------------|-----|

Now we can see that the increase in area creates a proportional increase in conductivity. If we generalize this for N resistors we find that the equivalent conductance of a group of parallel resistors is their sum:

$$G _ { T b a l } = G _ 1 + G _ 2 + G _ 3 + \dots + G _ N \quad ( 4 . 2 )$$

As we deal normally with component resistance values instead of conductance values, Equation 4.2 may be rewritten in terms of equivalent resistance:

2 A 6 A

Figure 4.5 Resistors in parallel.

RParallel 1 = R1 1 + R2 1 + R3 1 +...+ RN 1

RParallel = R 1 + R 1 + R 1 1 +...+ R 1

(4.3)

---


# PDF Page 113

Among other things, Equation 4.3 tells us that the equivalent resistance of a group of parallel resistances will always be smaller than the smallest resistance in that group. It also indicates that if we have N identical resistors of value R, the equivalent will be R/N (e.g., 3 parallel 3.6 kΩ resistors are equivalent to a single 1.2 kΩ resistor). As a convenience, it is common to use two parallel lines, ||, as a shortcut way of saying “in parallel with”, as in  $R _ { I } \parallel R _ { 2 } .$  Also,  $\|$  has higher operational precedence than  $+$ .

## Product-Sum Rule

A handy shortcut for two parallel resistors may be created from Equation 4.3. We start by writing the version for just two parallel resistors,

RParallel = R1 1 1 + R2 1

Multiply the fraction through by  $R _ { l } \, R _ { 2 }$  and simplify:

RParallel = R1+R2 R1 R2 (4.4)

For obvious reasons, Equation 4.4 is referred to as the product-sum rule. It is only applicable to two resistors, however, it can be used repeatedly on pairs of resistors within larger groups instead of using Equation 4.3. For example, a group of four resistors can be reduced to two pairs, and then those two equivalents can be reduced as a third pair. This can be a handy technique for obtaining quick estimates.

We can take the product-sum rule a step further by writing  $R _ 2$  as a multiple of  $R _ I$ :

$$R _ { 2 } = N \, R _ { I }$$

Substituting this into Equation 4.4 yields:

RParallel = R1+N R1 R1 N R1 RParallel = (N+1)R N R1 RParallel = N+1 N R1 (4.5)

Equation 4.5 is useful for quick estimates of parallel resistor pairs. For example, if we have a 24 kΩ resistor in parallel with an 8 kΩ resistor, that's a ratio (N) of 3:1.

---


# PDF Page 114

## Example 4.1

A group of resistors is placed in parallel as shown in Figure 4.6. Determine the equivalent parallel value.

Figure 4.6 Resistor arrangement for Example 4.1.

There are several solution paths. We'll try them all and compare. First, let's try the conductance form:

2 k S 6 k> > 12 k

RParallel = R1 1 + R2 1 + R3 1 +...+ RN 1  $R _ { \text { P a r a l i c l } } = -$  1 1 + 1 + 1 2 k 2k Ω 6k Ω 1Ω  $R _ { \mathrm { p a r a l l e l } } \approx 1 . 3 3 3 \, \mathrm { k } \, \Omega$ 

We could also use the product-sum rule twice. We'll use the middle and right-most resistor first (although any pairing would do, but this pairing is convenient):

$$R _ { 2 2 } = \frac { R _ 2 R _ 3 } { R _ 2 + R _ 3 }$$

R23 = 6 kΩ+12k Ω 6k Ω12 k Ω R23 = 4 k Ω

$$R _ { \text { P a r a l i c l } } = \frac { R _ 1 R _ 2 } { R _ 1 + R _ 3 }$$

RParallel = 2 kΩ+4k Ω 2 kΩ4 k Ω

$$R _ { \mathrm { P a r a l l e l } } \approx 1 . 3 3 3 \, \mathrm { k } \Omega$$

Finally, we could use the ratio technique. First, consider the 6 kΩ and 12 kΩ resistor pair. That's a 2:1 ratio, so the result will be 2/3rds of the smaller resistor, and 2/3rds of 6 kΩ is 4 kΩ. The ratio between this and the 2 kΩ resistor is also 2:1, and 2/3rds of 2 kΩ is approximately 1.333 kΩ.

The ratio technique happened to work out well here because of the convenient resistor values with perfect integer ratios. That will not always be the case.

---


# PDF Page 115

## 4.4 Kirchhoff's Current Law (KCL)

Just as Kirchhoff's voltage law is a key element in understanding series circuits, Kirchhoff's current law (KCL) is the operative rule for parallel circuits. It states that the sum of all currents entering and exiting a node must sum to zero. Alternately, it can be stated as the sum of currents entering a node must equal the sum of currents exiting that node. As a pseudo formula:

## ∑ I→ = ∑ I←

Recalling that a node is a connection area wherein the voltage is the same (ignoring the resistance of connecting wires), we see that there are two nodes in a parallel configuration. For each of these nodes, whatever currents flow in must be balanced by the same total current flowing out. For example, referring to the circuit shown in Figure 4.7, there is a current source feeding the top node. At the three-way connection with  $R _ { I }$  and  $R _ { 2 }$  , KCL along with Ohm’s law dictate that the incoming current from the source must split with one portion exiting by flowing down through  $R _ { l }$  and the remainder exiting by flowing down through  $R _ { 2 } .$  At the bottom node (ground) these two resistor currents must combine and equal the current that is being drawn back into the current source, which must be the same as the current originally produced by the source. This is perfectly sensible because it would be impossible for the current source to establish two different currents; one at its input and the other at its output. To assert otherwise would be a little like saying you're two different heights depending on whether you measure from your toes up to your head versus from your head down to your toes. Thus, a simplistic way of stating KCL is “What goes in must come out”.13

## (4.6)

## The Current Divider Rule (CDR)

Just as series circuits follow the voltage divider rule (voltage dividing in proportion to resistance), parallel circuits follow the current divider rule which states that current divides in reverse proportion to resistance (i.e., in direct proportion to conductance). This can be reduced to a simple formula when only two resistors are involved. Consider two parallel resistors,  $R _ { I }$  and  $R _ { 2 }$  , fed by a current,  $I _ { v t a l }$  as in Figure 4.7. First, we note that the voltage across the pair must equal the entering current times the effective resistance of the pair.

V = I Total R1+R2 R1R2

Figure 4.7

A simple parallel circuit.

R1 3

<span id="page-114-0"></span>

13 For details on this corollary to Fudd's First Law of Opposition, see Firesign Theatre, I Think We're All Bozos On This Bus. Remember, the future can't wait.

---


# PDF Page 116

## The current through each of the resistors must be this voltage divided by the corresponding resistance. For the current through $R _ { I }$

$$I _ { R I } = \frac { P } { R _ 1 }
I _ { R I } = I _ { D a d } \frac { R _ 1 R _ 2 } { R _ 1 ( R _ 1 + R _ 2 ) }
I _ { R I } = I _ { T o u l } \frac { R _ 2 } { R _ 1 + R _ 2 }$$

Similarly, for the current through  $R _ 2$ :

I R2 = R2 V  $I _ { R 2 } = I _ { D a d } \frac { R _ 2 R _ 2 } { R _ 2 ( R _ 1 + R _ 2 ) }$   $I _ { R 2 } = I _ { T o u d } \frac { R _ 1 } { R _ 1 + R _ 2 }$ 

Thus, the current through one of the resistors will equal the total current times the ratio of the opposite resistor over the sum of the two resistors. In general:

| I X = ITotal RX+RY RY | (4.7) |
|-----------------------|-------|
|-----------------------|-------|

This rule is convenient in that you don't have to compute the parallel equivalent resistance, but remember, it is valid only when there are just two resistors involved. A more general version that can be used for any number of resistors is  $I _ { i } = I _ { t o t a l }$  :  $R _ { P } / R _ { i } ,$  where  $R _ { P }$  is the total equivalent parallel resistance and  $R _ { i }$  is the resistor of interest. This is, in essence, merely a rewriting of the fact that all components must see the same voltage:  $I _ { i } \cdot R _ { i } = I _ { T o t a l } \cdot R _ { P }$  This is not as much of a shortcut as the two resistor version because the parallel resistance still must be calculated.

Example 4.2

|                                                                                                                                             | Figure 4.8               |    |
|---------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|----|
| A simple parallel network is shown in Figure 4.8. Determine the current through each resistor.                                              | Circuit for Example 4.2. |    |
| The current divider rule can be used to find the currents through the two resistors. At the top node the total entering current is 10 amps. | 10                       | 15 |

---


# PDF Page 117

$$I _ { R I } = I _ { T D a l } \frac { R _ 2 } { R _ 1 + R _ 2 }$$

$$I _ { 1 5 } = 1 0 \text { A } \frac { 5 0 0 } { 1 5 0 + 5 0 }$$

$$I _ { 1 5 } = 2 . 5 \text { A }$$

$$I _ { R 2 } = I _ { D a d } \frac { R _ 1 } { R _ 1 + R _ 2 }$$

I 5 = 10 A 15Ω+5Ω 15Ω

$$I _ 5 = 7 . 5 \text { A }$$

At this point it is worth taking a moment to verify the voltage polarities and current directions. Given the direction of the source, the currents through the two resistors must be flowing from top to bottom. Consequently, the voltage polarities must be + to − from top to bottom. This is illustrated in Figure 4.9. At the top node, entering current is in red with exiting current in blue. Note that KCL is satisfied as 10 amps enters while a total of 10 amps (2.5 amps plus 7.5 amps) exits.

## 4.5 Parallel Analysis

Keeping in mind that the voltage across each element in a parallel configuration is constant, Ohm's law dictates that currents divide among parallel resistors in proportion to their conductance (i.e., in inverse proportion to their resistance). As a consequence, Ohm's law, Kirchhoff's current law, the current divider rule and parallel component combinations are the tools we will use to solve general parallel circuit problems. There are multiple techniques for analyzing these circuits:

• If the circuit uses a voltage source and its value along with the resistor values are given, the resistor currents can be found by dividing the source voltage by each resistance. Once these currents are found, KCL can be used to determine the source current. At that point, power law can be used to find the power dissipation in each resistor or the power developed by the source, as needed.  
• If the circuit uses current sources, then the total circulating current can be found by combining their values (taking into account the current directions, of course). The individual resistor branch currents then can be found using the current divider rule (repeatedly, if needed). Alternately, the effective parallel resistance may be found first. Multiplying this by the total source current via Ohm's law will determine the system voltage, and from there the individual resistor branch currents may be found using Ohm's law.

---


# PDF Page 118

• If the problem concerns determining resistance values, the basic idea will be to use these rules in reverse. For example, if a resistor value is needed to set a specific voltage, the equivalent parallel resistance can be determined from this voltage and the given current source. The conductance values of the other parallel resistors can then be subtracted from the total conductance (i.e., the reciprocal of the equivalent parallel resistance), yielding the remaining required conductance value, the reciprocal being the required resistance. Similarly, if the currents through two parallel resistors are known, as long as one of the resistance values is known, the other resistance can be determined using either the current divider rule in reverse (i.e., the currents divide in inverse proportion to the resistances) or via Ohm's law.

## Example 4.3

Figure 4.10 Circuit for Example 4.3.

A simple parallel network is shown in Figure 4.10. Determine the current through each resistor as well as the total current exiting the voltage source. The most direct solution is to use Ohm's law to determine each of the resistor branch currents. KCL can then be used to determine the current flowing from the source. Recalling the voltage is the same across parallel branches: 12V 800 § 400

 $I _ { \text { e f f } } = \frac { E } { R _ 1 }$  12 V I 600 = 600 Ω  $I _ { 6 0 0 } = 2 0 \ \text { m A }$   $I _ { A 0 0 } = \frac { E } { R _ 0 }$  I 400 = 400Ω 12 V I 400 = 30 mA

KCL dictates that the entering current must equal the sum of the exiting currents, or 50 mA.

An alternate technique would be to determine the parallel resistance and divide this into the source voltage to determine the exiting source current.

RParallel = R1+R2 R1 R2 RParallel = 400 Ω+600 Ω 400 Ω600Ω

$$R _ { \text { P a r a l l e l } } = 2 4 0 \Omega$$

---


# PDF Page 119

I Total = 240 Ω 12 V  $I _ { T o t a l } = 5 0 \text { m A }$ 

Now CDR can be used to find the currents through the two resistors.

I R1= I Total R1+R2 R2

I 400 = 50mA 600Ω 400 Ω+600 Ω

$$I _ { 4 0 0 } = 3 0 \ \text { m A }$$

Figure 4.11

$$I _ { R 2 } = I _ { T o u l } \frac { R _ 1 } { R _ 1 + R _ 2 }$$

Polarities and directions for Example 4.3.

I 600 = 50 mA 400Ω 400 Ω+600 Ω I 600 = 20 mA

The voltage polarities and current directions are illustrated in Figure 4.11. The voltage polarity is + to − from top to bottom, as set by the voltage source. With these polarities, the currents through the two resistors must be flowing from top to bottom and the current from the source is flowing right, from the positive terminal. At the top node, entering current is in red with exiting current in blue.

## Computer Simulation

The circuit of Example 4.3 is entered into a simulator as shown in Figure 4.12. In this example, virtual instruments are used. Three ammeters are inserted in line to measure the current exiting the voltage source as well as the currents flowing through the two resistors. The polarities of the ammeters are set to match those illustrated in Figure 4.11. As a consequence, we expect to see all positive currents.

The result is pretty much as expected. The current through the 600 Ω resistor is precisely 20 mA and the source current is precisely the sum of the two resistor currents. The only wrinkle is that the current through the 400 Ω resistor is very slightly less than expected, 29.999 mA versus 30 mA calculated. This is due to meter loading effects. In Chapter 3 we saw that ammeters present a very low internal resistance, but this cannot always be ignored, especially when measuring in series with resistors having very small values. This slight increase in resistance forces a slight decrease in current due to Ohm's law.

---


# PDF Page 120

Figure 4.12 The circuit of Example 4.3 in a simulator.

| Multimeter-X.. | X Multimeter-X... | Multimeter-X.. |  |
|----------------|-------------------|----------------|--|
| 49.999 mA      | 20 mA             | • 29.999 mA    |  |
|                | 지 이 回ᅴ 이   Set..  |                |  |
|                | +                 | +              |  |
|                | m                 | >400 Ohm       |  |

It turns out that a similar situation exists for voltmeters. Ideally, voltmeters present a very high internal resistance which, when placed across a resistor, has minimal impact. This effect cannot always be ignored, especially when measuring across resistors having large values, as the current divider rule will come into play. Fortunately, the internal resistance of many virtual instruments is adjustable and can be set to extreme values to minimize any impact on measurements. In the world of physical instruments this is not possible so the internal resistance of any real world meter is something that must always be kept in mind.

Example 4.4

A parallel network is shown in Figure 4.13. Determine the current through each resistor. Figure 4.13 Circuit for Example 4.4.

| The current divider rule can be used to find the currents through the two  |      | S 2 ma (v) |         |
|----------------------------------------------------------------------------|------|------------|---------|
| resistors. At the bottom node (ground) the total entering current is 2 mA. | 12 k |            | > 100 k |

$$I _ { R I } = I _ { T D a d } \frac { R _ 2 } { R _ 1 + R _ 2 }
I _ { 1 2 k } = 2 \text { m A } \frac { 1 0 0 \text { K } \Omega } { 1 2 \text { k } \Omega + 0 . 0 0 \text { k } \Omega }
I _ { 1 2 \text { k } } \approx 1 . 7 8 5 7 \text { m A }$$

The current through the 100 kΩ can be found via KCL as follows:

---


# PDF Page 121

The polarities and directions are shown in Figure 4.14. Note that the currents are flowing up through the resistors producing voltage drops of + to − from ground up to the top. This means that the voltage of the top node is negative with respect to ground. 12 k 2 mA 100 k

## Computer Simulation

In order to get a better handle on the idea of meter loading, the circuit shown in Example 4.4 is entered into a simulator. This is shown in Figure 4.15 with the simulation using virtual instruments. Using Ohm's law, the voltage drop across the system should be 100 kΩ times its current, or approximately 21.4286 volts if we carry the digits out a little further.

Figure 4.15

Multimeter-X

The circuit of Example 4.4 in a simulator.

سے 1

The virtual voltmeter has been set for an internal resistance of 1 GΩ. The results are nearly the same as those calculated previously. To test the impact of the voltmeter's internal resistance the simulation is run a second time with the internal resistance set to 1 MΩ, a value seen commonly in general purpose digital multimeters. The result is shown in Figure 4.16. The voltage magnitude has dropped more than 200 mV, entirely due to meter loading.

---


# PDF Page 122

Figure 4.16 Simulation repeated using a voltmeter internal resistance of 1 MΩ.

Multimeter-X.. • -21.201 V I Va Set\_ 1 + 9 9

Depending on component values, the results could be much worse or hardly noticeable at all. As a general rule, make sure the voltmeter's internal resistance is at least 10 times (and preferably, 100 times) larger than any resistance it is placed across in order to avoid loading errors caused by unwanted current division. In the case of an ammeter, its internal resistance should be at least 10 times (and preferably, 100 times) smaller than any resistance with which it is placed in series.

Example 4.5

A parallel network is shown in Figure 4.17. Determine the current through the 200 Ω resistor.

The first step is to simplify the circuit. The two current sources aid each other as they both feed current into the top node. Thus they are equivalent to a single 1.4 amp current source with the same direction. Further, the 60 Ω and 120 Ω resistors are in parallel and can be treated as a single unit. Note this is a 2:1 ratio, and thus the result will be 2/3rds of 60 Ω, or 40 Ω. The basic product-sum rule or conductance formula could also be used.

Figure 4.17 Circuit for Example 4.5. 12 3 200 0 1 A 60 400 mA

We have simplified the circuit down to a single 1.4 amp source feeding a 200 Ω resistor in parallel with a 40 Ω resistor. The current divider rule can be used to find the current through the 200 Ω resistor as follows:

---


# PDF Page 123

$$I _ { R I } = I _ { T o a l } \frac { R _ 2 } { R _ 1 + R _ 2 }$$

I 200 = 1.4 A 200Ω+40Ω 40Ω

$$I _ { 2 0 0 } \approx 2 3 3 . 3 3 \, \mathrm { ~ m A }$$

As a crosscheck, Ohm's law indicates the system voltage must be 200 Ω times 233.33 mA, or approximately 46.667 volts. Via Ohm's law, the current through the 60 Ω must be 46.667 volts divided by 60 Ω, or approximately 777.78 mA. Similarly, the current through the 120 Ω can be determined to be approximately 388.89 mA. Via KCL, these three currents should add up to the total supplied current of 1.4 amps, which they do.

An alternate solution path would be to find the equivalent of the three parallel resistors, or 200 || 60 || 120, which is 33.333 Ω. This is fed by the combined sources yielding 1.4 amps. Ohm's law is then used to find the system voltage of approximately 46.667 volts (1.4 amps times 33.333 Ω). From there Ohm's law is used again to find the current flowing through the 200 Ω (46.667 volts divided by 200 Ω, or approximately 233.33 mA).

Let's continue with the prior example, this time with a design twist.

## Example 4.6

Using the circuit of Figure 4.17, determine the value of an additional fourth parallel resistor such that the system voltage will drop to 42 volts.

The total source current in this circuit is fixed at 1.4 amps. If the resistance it feeds is reduced, then by Ohm's law, the system voltage must also be reduced. One way to solve this problem is to first determine the required parallel equivalent resistance. Then the conductances of the three known resistors can be subtracted out, leaving the conductance of the new resistor, from which we determine its resistance.

RParallel = I V

$$R _ { \text { P a r a l i c l } } = \frac { 4 2 } { 1 4 }$$

$$R _ { \mathrm { p a r a l l e l } } = 3 0 \ \Omega$$

$$G _ 4 = G _ { \text { P a r a l e l } } - G _ 1 - G _ 2 - G _ 3
G _ { 4 } \approx 3 . 3 3 3 \, \mathrm { m S }$$

G4 = 1 − 1 − 1 − 1 30 Ω 200 Ω 60 Ω 120Ω

---


# PDF Page 124

And finally, R4 = 1/G4, thus R4 = 300 Ω.

The smaller the value of this fourth resistor, the more current it will siphon off from the other three resistors, thus reducing the system voltage further.

Time for an example involving power.

## Example 4.7

|                                                                                                                                                                                                                      |     | Figure 4.18              |         |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|--------------------------|---------|
| A parallel network is shown in Figure 4.18. Determine the total power dissipated by the four resistors.                                                                                                              |     | Circuit for Example 4.7. |         |
| While the powers for each resistor can be calculated individually and then added, it is worthwhile to note that the total power dissipated must be equal to the power generated.                                     | 9 V | 200 200                  | 600 600 |
| The power generated by the battery is dictated by power law, in other words, the battery voltage times its output current. To find this current, we can determine the effective resistance and then apply Ohm's law. |     |                          |         |

The total resistance can be found directly by using the conductance formula, however, the values can be divided into convenient pairs first. The pair of 200 Ω resistors is equivalent to a single 100 Ω. Similarly, the two 600 Ω resistors are equivalent to a single 300 Ω. Product-sum rule may be used next or 100 || 300 can be determined using the ratio rule. This is a 3:1 ratio, so the result will 3/4ths of the smaller resistor, or 75 Ω.

I Total = RTotal E I Total = 75Ω 9 V  $I _ { T o t a l } = 1 2 0 \, \mathrm { ~ m A }$ 

P = E×I  $P = 9 \, \mathrm { V } \times 1 2 0 \, \mathrm { m A }$  P = 1.08 W

Slightly quicker, we could also use the following approach:

 $P = \frac { E ^ 2 } { R }$  P = (9 V) 2 75Ω  $P = 1 . 0 8 \, \mathrm { ~ W ~ }$

---


# PDF Page 125

## 4.6 Current Limiting: Fuses and Circuit Breakers

Most electrical and electronic devices are designed to run off of a constant voltage source. Examples include battery powered devices and the numerous items that connect to standard residential and commercial electrical systems (e.g., the 120 VAC system in North America). As such, parallel connections are ideal when a variable number of devices are to be powered because, unlike a series connection, each device will see the same voltage rather than having that voltage split among them. There is another advantage to a parallel connection. Consider the two lighting schemes presented in Figure 4.19; one utilizing a series configuration and the other a parallel configuration.

Lamp 3 Lamp 1 Lamp 2 Lamp 3 Figure 4.19 Lamp connections: Series (left) and parallel (right). Figure 4.20 Various styles of fuses.

Typically, when a lamp fails, it fails creating an open. If any of the lamps in the series connection fails, current in the loop is interrupted and all of the lamps go out. In contrast, if one of the lamps in the parallel connection fails, the remaining lights will stay on. Further, in the series connection, there is no immediate way to determine which lamp has failed as none of them will be lit. Each lamp has to be tested in turn to determine the faulty unit. In the parallel system, it is obvious which lamp has failed because that's the one that's out.

In a home, school or commercial setting, any number of devices may be plugged into wall sockets with the expectation that each unit will receive the same voltage and operate correctly due to the parallel nature of the system. As convenient as this is, there is a practical problem. Every device that is added to the system presents another path for current flow. Due to KCL, this means that the total current drawn from the source must increase. This creates a potential problem because if too much current is drawn, there can be an appreciable voltage drop across the wires feeding the outlets as they can no longer be assumed to be zero ohms. This lowered voltage may present a problem for the attached devices, but more importantly, the large current results in unexpected heating of the wires because of the power dissipation in them (I2R) and creates a possible fire hazard. Consequently, we must include some method to limit the current to a safe maximum value.

---


# PDF Page 126

While some electronic systems use active current limiting schemes14, the more common approach is a fuse or circuit breaker. These devices are placed between the voltage source and the various loads, and see their combined current. If this current becomes too great, the device interrupts the current flow by opening the circuit. Nothing will operate but nothing catches fire, either.

Fuses are used typically in electronic systems, motors, automotive subsystems and the like. An array of various types of fuses is shown in Figure 4.20. Whether they're the cylindrical type found in electronic instrumentation or the blade type common in automobiles, fuses are one-shot devices. They consist of a fine wire or metal link that will heat up and melt if it experiences too high of a current. Upon melting, circuit continuity is lost and current flow stops. This is called a “blown” fuse. The fuse will then need to be replaced once the problem has been fixed (i.e., whatever it was that caused excessive current to flow in the first place).

Fuses have a nominal current rating, for example, two amps. This does not mean that as soon as two amps is reached, the fuse blows. It will take some time for the fuse to heat up. The higher the current is above the nominal rating, the faster the fuse will blow. For example, it might take this nominal two amp fuse several seconds before it blows if the current is, say, 2.5 amps, but less than a second if the current is five amps. Fuses are also available in fast-blow and slow-blow forms. Fast-blow fuses will activate many times faster than standard fuses while slow-blow types will require much long to activate (this prevents the fuse from activating accidentally with certain kinds of loads that exhibit a high initial startup current but that falls back to a more modest level once running smoothly, such as a motor). The schematic symbols for the fuse are shown in Figure 4.21. The top two are IEC standard and the bottom version is the ANSI (North American) standard.

Fuses are generally inexpensive and effective. The obvious downside to a fuse is that they need to be replaced once they do their job. A circuit breaker solves this problem. A circuit breaker, or just breaker for short, can be thought of as a resettable fuse. Breakers do not have a melting link that interrupts current flow. Instead, a breaker operates like an intelligent switch: if the current is too large, the switch is thrown open. The operator can then fix the problem and reset the breaker (i.e., return the switch to the operating position). A selection of breakers is shown in Figure 4.22. Circuit breakers are available in a variety of sizes. For residential wiring, 15 and 20 amp sizes are common for general use although higher sizes such as 30 and 50 amps are available for circuits feeding high power appliances such as electric stoves, water heaters and clothes dryers.

Figure 4.21

Schematic symbols for fuses:

IEC (top and middle), ANSI (bottom).

T

Figure 4.22

Residential circuit breakers including cutaway view.

<span id="page-125-0"></span>

14 For details, see Fiore, J., Semiconductor Devices as well as Operational Amplifiers and Linear Integrated Circuits, both OER titles.

---


# PDF Page 127

## 4.7 Summary

In this chapter we have introduced and examined parallel circuits using either one or more current sources or a single voltage source, along with two or more resistors. The hallmark of a parallel configuration is that all components are connected to just two nodes. This means that all elements in a parallel configuration see the same voltage. If multiple current sources are present, they may be combined into a single equivalent current source by adding their values, taking care to watch for the directions of source currents; like directions add while opposing directions subtract, in much the same manner as series-connected voltage sources. Voltage sources generally are not placed in parallel as it would be a practical impossibility to establish different voltages across the same two nodes. The major exception to this rule is if the sources use the same voltage and the goal is to extend battery life. Dissimilar parallel voltage sources will most likely cause excessive heat and an unstable voltage.

The equivalent resistance of a group of parallel resistors will always be smaller than the smallest resistor in the group because each resistor adds another path for current flow, thus enhancing conductivity and reducing resistance. In general, the effective resistance is found by summing the individual conductances to find the total conductance of the group and then taking the reciprocal of this value. Two shortcut techniques when just two resistors are involved are the product-sum rule and the ratio rule (which is particularly handy when one resistor is the integer multiple of the other).

Kirchhoff's current law (KCL) states that the sum of currents entering a node must equal the sum of currents leaving that node. Another way of stating this is that the sum of all currents entering and exiting a node must be zero (obeying polarities). The current divider rule (CDR) is useful for determining the division of current between two parallel resistors. It states that the current through one resistor must equal the current entering the pair times the ratio of the other resistance value to the summed resistance of the pair.

To determine individual branch currents in a circuit driven by a voltage source, Ohm's law may be used by dividing the source voltage by the individual resistor values. These branch currents must sum to the total current delivered by the voltage source due to KCL. If the parallel network is driven by current sources, the individual branch currents can be found by determining the effective parallel resistance and then using Ohm's law to find the system voltage. Once the voltage is known, Ohm's law is used again on each resistor to find the associated branch current. Alternately, the resistors can be simplified into successive pairings and then CDR can be applied repeatedly.

Real world ammeters and voltmeters exhibit internal resistances that can load down circuit elements and cause errors in measurement. It is best if voltmeters have an

---


# PDF Page 128

internal resistance that is lat east an order of magnitude (preferably two) larger than the resistors they are placed across in order to limit undesired current divider effects. Similarly, ammeters should have an internal resistance at least an order of magnitude (preferably two) smaller than the resistors with which they are placed in-line to limit undesired Ohm's law effects.

Fuses and circuit breakers are used to limit potentially damaging current in a system. Both devices will activate by opening the circuit if the current passing through them exceeds their rated value for a specified period of time. This results in zero current flow. Fuses are one-shot devices that must be replaced after being activated. In contrast, circuit breakers can be activated numerous times and are simply reset via a switch or button after being tripped.

## Review Questions

1. Define the term parallel connection.  
2. How is the equivalent resistance for a group of parallel connected resistors computed?  
3. How is the equivalent value for parallel connected current sources computed?  
4. Why are voltage sources generally not placed in parallel?  
5. Define the product-sum rule and its use.  
6. Define Kirchhoff's current law.  
7. Define the current divider rule.  
8. Explain the basic operation and usage of fuses and circuit breakers.

## 4.8 Exercises

## Analysis

1. Determine the effective resistance of the network shown in Figure 4.23.

Figure 4.23 00

---


# PDF Page 129

2. Determine the effective resistance of the network shown in Figure 4.24.

Figure 4.24

3. Determine the effective resistance of the network shown in Figure 4.25.

Figure 4.25

4. Find the effective source current of the network shown in Figure 4.26.

Figure 4.26

12 m ( ) 5 ma

5. Determine the effective source current of the network shown in Figure 4.27.

Figure 4.27

3 m ( ) 7 ma

---


# PDF Page 130

6. Find the source and resistor currents for the circuit of Figure 4.28.

Figure 4.28

7. Determine the source and resistor currents for the circuit of Figure 4.29.

Figure 4.29

8. Find the source and resistor currents for the circuit of Figure 4.30.

12 k

Figure 4.30

9. For the circuit of Figure 4.31, determine the source and resistor currents.

Figure 4.31

---


# PDF Page 131

10. Determine the current through each resistor in the circuit of Figure 4.32. Also determine the total power generated by the source.

Figure 4.32

11. Consider the circuit shown in Figure 4.32. Assume that the 100 kΩ is replaced with another resistor ten times as large. Will this have a major impact on the current exiting source? Why/why not?  
12. Consider the circuit shown in Figure 4.32. Assume that the 1 kΩ is replaced with another resistor ten times smaller. Will this have a major impact on the current exiting source? Why/why not?  
13. Find the current through each resistor in the circuit of Figure 4.33.

Figure 4.33

14. Determine the current through each resistor in the circuit of Figure 4.34. Also determine the total current exiting by the source.

Figure 4.34

---


# PDF Page 132

15. Determine the current through each resistor in the circuit of Figure 4.35.

47 k

9 V

Figure 4.35

16. For the circuit shown in Figure 4.36, determine the current through each resistor and the source voltage.

Figure 4.36

17. For the circuit shown in Figure 4.37, determine the current through each resistor and the source voltage.

Figure 4.37

18. For the circuit shown in Figure 4.38, determine the current through each resistor and the source voltage.

5 ma 240 k

Figure 4.38

---


# PDF Page 133

19. For the circuit shown in Figure 4.39, determine the current through each resistor and the source voltage.

Figure 4.39

20. For the circuit shown in Figure 4.40, determine the current through each resistor and the source voltage.

20 k Figure 4.40

21. For the circuit shown in Figure 4.41, determine the current through each resistor and the source voltage.

Figure 4.41

22. For the circuit shown in Figure 4.42, determine the current through each resistor and the source voltage.

Figure 4.42 6m (4) 25 k k 25 k 75 k 3 75k

---


# PDF Page 134

23. Referring to the circuit of Figure 4.42, determine the resistor currents if the right-most 75 kΩ resistor is accidentally opened (i.e., unconnected). How do these results compare to those of problem 22?  
24. Referring to the circuit of Figure 4.42, determine the resistor currents if the right-most 75 kΩ resistor is accidentally shorted. How do these results compare to those of problems 22 and 23?  
25. For the circuit shown in Figure 4.43, determine the current through each resistor and the source voltage.

Figure 4.43

26. Given the circuit of Figure 4.44, find the currents through the two resistors.

|     |    | Figure 4.44 |
|-----|----|-------------|
| (4) | 24 |             |

27. If the 5 mA current source shown in Figure 4.44 is accidentally wired in upside down, does the voltage across the 12 k Ω resistor become more positive or more negative with respect to ground?  
28. Given the circuit of Figure 4.45, find the voltages across the three resistors.

28 5 k ) 8 ma Figure 4.45

29. Find the currents through the three resistors in Figure 4.45.

---


# PDF Page 135

## Design

30. For the network shown in Figure 4.46, determine a for values for  $R _ { l }$  given that R2 is 12 kΩ and the equivalent combination is 8 kΩ.

Figure 4.46

31. Add a third parallel resistor to the circuit of Figure 4.30 such that the source current is 10 mA.  
32. Add a fourth parallel resistor to the circuit of Figure 4.32 such that the source current is 20 mA.  
33. Consider the circuit shown in Figure 4.36. Determine a new value for the current source such that the source voltage equals 10 volts.  
34. Consider the circuit shown in Figure 4.38. Determine a new value for the current source such that the source voltage equals 20 volts.  
35. Given the circuit of Figure 4.47, if the source is 6 volts and R1 is 2 kΩ, what must be the value of  $R _ 2$  if the total current exiting the source is 10 mA?

## Figure 4.47

36. For the circuit shown in Figure 4.48, determine values for resistors  $R _ { 2 }$  and  $R _ { 3 }$  such that the current through  $R _ { 2 }$  is twice the current through  $R _ { I }$  and the current through  $R _ { 3 }$  is half the current through  $R _ { I }$ . The source is  $6$  volts and  $R _ { I }$  is 2 k  $\Omega$ .

Figure 4.48

---


# PDF Page 136

37. For the circuit shown in Figure 4.49, determine values for resistors  $R _ { l }$  and  $R _ { 2 }$  such that the current through  $R _ { 2 }$  is twice the current through  $R _ { I } .$  The source is 10 mA and R1 is 6 kΩ.

## Figure 4.49

## Challenge

38. For the circuit shown in Figure 4.34, determine a new value for the 11 kΩ resistor such that the supply current is 50 mA.  
39. For the circuit shown in Figure 4.36, determine a new value for the 2 kΩ resistor such that the voltage drop across the 6 kΩ is 15 volts.  
40. Consider the circuit shown in Figure 4.43. If the current source was replaced with a voltage source, what value is needed so that the same currents flow through the resistors as in the original circuit?  
41. For the network shown in Figure 4.46, determine values for  $R _ { I }$  and  $R _ { 2 }$  such that R2 is twice the size of R1 and the equivalent combination is 6 kΩ.  
42. Given the network of Figure 4.25, is it possible to replace the 60 Ω resistor with another value such that the equivalent combination of the three resistors is 25 Ω? If so, what is that value?  
43. Given the network of Figure 4.33, is it possible to add a fifth parallel resistor such that the source current is 1 mA? If so, what is that value?  
44. For the circuit shown in Figure 4.48, determine values for the three resistors such that the current through  $R _ I$  is twice the current through  $R _ 2$  and four times the current through  $R _ 3$ . The source is  $1 2$  volts and should produce a total of 9 mA of current.  
45. For the circuit shown in Figure 4.49 determine values for the two resistors such that the current through  $R _ I$  is half the current through  $R _ 2$ . The source is 24 mA and should produce a drop of 16 volts across R1.

---


# PDF Page 137

46. Given three current sources with values of 1 mA, 2 mA and 7 mA; how would they need to be connected in order to deliver 4 volts across a 1 kΩ load resistor?

Figure 4.50

47. Consider the circuit of Figure 4.50. Assume I is a 4 mA source. Using only 5% standard resistor values (see Appendix A), pick values for the three resistors such that the voltage across  $R _ { l }$  is within  $1 0 \%$  of  $1 0$  volts as long as the resistors are within tolerance.

## Simulation

48. Verify the currents found in problem 11 via a DC simulation.  
49. Verify the currents found in problem 15 via a DC simulation.  
50. Verify the currents and voltages found in problem 17 via a DC simulation.  
51. Verify the results found in problem 25 via a DC simulation.  
52. Verify the results found in problem 27 via a DC simulation.  
53. Perform a DC simulation on the design of problem 44 to verify its performance.  
54. Perform a DC simulation on the design of problem 45 to verify its performance.  
55. Perform a DC simulation on the design of problem 46 to verify its performance.  
56. Perform a Monte Carlo or worst-case simulation on the design of problem 47 to verify its performance.

---


# PDF Page 138

## 5 Series-Parallel Resistive Circuits

## 5.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Identify series-parallel resistive circuits that include a single effective voltage or current source.  
• Compute component and node voltages for single-source series-parallel resistive networks.  
• Compute branch currents for single-source series-parallel resistive networks.  
• Break down series-parallel networks into smaller series-only and parallel-only sub-units, and utilize KVL, KCL and other previously established techniques to aid in the analysis of these circuits.

## 5.1 Introduction

In the preceding two chapters, series circuits and parallel circuits were examined. Each offered unique laws and rules for their configuration, such as Kirchhoff's voltage law and the current divider rule. Distinct techniques of analysis were offered to determine system current and voltage, and the currents and voltages associated with individual components. This almost mechanical approach was successful mainly because there are so few variations on the theme. In the case of a series circuit, more resistors might be added in the “daisy chain”, and likewise multiple voltage sources, but once you have experience with a few of these types of circuits, there is not much concern when simply adding more of the same because a pattern becomes apparent. The same holds true with parallel circuits: more resistors might be added as further “rungs on the ladder”, as well as multiple current sources similarly arranged, but again, once familiarity has been gained, obvious patterns emerge. This is not the case with series-parallel circuits, and thus, there are no simple recipes for our solution paths. Fortunately, laws and rules such as Ohm's law, KCL and KVL still hold true for these circuits, thus the focus shifts to their appropriate application.

To begin with, there are infinite variations of series-parallel circuits. This chapter deals with a subset, namely those that are driven by a single current or voltage source (after reducing trivial combinations), and which may be simplified using series and parallel resistor combinations. More complex configurations using multiple sources await in subsequent chapters. The key to analyzing basic series-parallel circuits is in recognizing portions of the circuit, or sub-circuits, that exhibit a series or parallel configuration by themselves, and then applying the series and parallel analysis rules to those sections. Ohm's law, KVL and KCL may be used in turn to “chip away” at the problem until all currents and voltages are found. As individual voltages and currents are determined, this makes it easier to apply these rules to determine other values. Given this observation, the number of potential solution paths tends to grow exponentially as the number of components increases. As a consequence, when faced with the same circuit, six people may solve it six different ways, no particular way being more or less correct than any other. The only thing we can say is that some solution paths might be more computationally efficient than others, meaning they take less work. Do not let this bother you. The fact that these

---


# PDF Page 139

circuits can be solved in a diverse number of ways is a strength, not a weakness. After all, you only need to recognize one of those ways, not all of them, in order to be successful. In this chapter's examples, various competing methods will be explored, but not every solution path will be spelled out for each one. Flexibility of thought and view will prove to be an asset.

## 5.2 Series-Parallel Connections

A basic series-parallel system is shown in Figure 5.1. It should be obvious that this system is neither a simple series connection nor a simple parallel connection, but rather some combination of the two. In order for it to be series, the current through each component would have to be the same. This does not have to be true here. Consider the connection node directly above block C. This also connects to items B, D and E. All we really know about that node is that there are four paths leading to it and that the four associated currents must sum to zero, thanks to KCL. There is nothing that requires the current through, say, block D to be the same as that through block E. Similarly, there is nothing that stipulates that the voltage across block C must be the same as that across block F. After all, that is the hallmark of a parallel configuration, and that would require those two blocks to be connected to the same two nodes, which they aren't.

What we can say about the configuration of Figure 5.1 is that some of the components are in series among themselves, and some are in parallel among themselves. We might recognize these groupings as sub-circuits. For example, it is true that blocks A and B are in series with each other because the current through one of them must be the same as the current through the other. The same is true of blocks C and F; they are in series with each other. Similarly, we can say that blocks D and E are in parallel with each other because they must see the same voltage as they are each connected to the same two nodes.

Figure 5.1

A series-parallel configuration.

## 5.3 Simplifying Series-Parallel Components

We can go beyond the simple observations presented above. Precisely how we approach this will depend on the components represented by the blocks (most often resistors, but possibly a voltage source or a current source) and how they are wired together. For starters, if all of the items in a sub-circuit are of the same type, they can just be combined using the techniques discussed in the previous chapters. Resistors in series are added, as are voltage sources in series-being wary of polarity. Resistors in parallel are combined using conductance or the product-sum rule while parallel current sources are added, again being wary of polarity. Things get a little trickier when there is a mix, such as two resistors in series with a voltage source, or a resistor in parallel with a couple of current sources. Precisely how this sort of

---


# PDF Page 140

situation is handled will become apparent shortly.

To illustrate, let us consider the resistor configuration presented in Figure 5.2. Imagine that an ohmmeter is connected to the two open terminals. What would it read? The ohmmeter would apply a small current to the circuit to determine the effective resistance of the group. The three resistors pictured here are not a simple series configuration because we can identify a current split at the 40 Ω and 80 Ω resistors. Similarly, it is not a parallel network because the 40 Ω and 160 Ω resistors are not both tied to the same two nodes. What we can say is that the 40 Ω and 160 Ω resistors are in series with each other as they must each see the same current. Thus, we can combine the two into a single equivalent resistance of 200 Ω. This equivalent is in parallel with the 80 Ω resistor and 80 || 200 is approximately 57.14 Ω. That's what the ohmmeter should read. Indeed, wherever we see this configuration with these precise values, we can replace it with a single resistor of 57.14 Ω.

The simplification technique can be outlined as follows:

• Identify subgroups of resistors that exhibit series or parallel configurations within themselves.  
• Replace the subgroups with a single equivalent resistance.  
• Repeat the above steps until the circuit is reduced to a single resistance, or alternately, a simple series-only or parallel-only configuration.

The looping nature of the technique outlined above may need to be invoked many times, depending on the complexity of the network. In simpler networks, a single pass may be sufficient. Initially, it may be wise to redraw the circuit for each iteration of the loop. Eventually, with practice, this will not be needed except with the most complex networks. Let's look at a somewhat more involved example.

| Figure 5.2                                 |  |    |     |
|--------------------------------------------|--|----|-----|
| A simple series-parallel resistor network. |  |    |     |
|                                            |  | 40 |     |
| M                                          |  |    |     |
| 80                                         |  |    | 160 |

Example 5.1

| A series-parallel resistor network is shown in Figure 5.3. Determine its equivalent resistance.                                                                                                                          | Figure 5.3 Network for Example 5.1. |    |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|----|
|                                                                                                                                                                                                                          | 10 b                                | 30 |
|                                                                                                                                                                                                                          | m                                   | m  |
| The first step is to recognize those subgroups that are in series or in parallel with themselves. One obvious candidate is that the two 100 Ω resistors are in parallel with each other. Two resistors of equal value in | 40                                  |    |
| parallel are equivalent to half the resistance, or 50 Ω in this case.                                                                                                                                                    | 00                                  |    |
| The other candidate is the 40 Ω, 200 Ω pair. These are in series. The equivalent resistance of the pair is the series combination, or 240 Ω.                                                                             |                                     |    |
| There are no other subsets of resistors that can be reduced (yet). The network is redrawn in Figure 5.4 with the equivalent resistances. The process is now repeated.                                                    |                                     |    |

---


# PDF Page 141

In the newly reduced network, the 50 Ω and 30 Ω resistances are in series, yielding 80 Ω.

Without redrawing, the process may be repeated again, this time the 240 Ω being in parallel with the new 80 Ω equivalent. 240 || 80 is equal to 60 Ω. This sequence has reduced the three right-most resistances down to one: the new 60 Ω equivalent.

Finally, the 60  $\Omega$  equivalent is in series with the  $1 0 \ \Omega$  resistor, yielding a final equivalent resistance of 70 Ω.

| Figure 5.4                    |      |      |    |
|-------------------------------|------|------|----|
| Partially simplified network. |      |      |    |
| a                             | 10 b | 30 m |    |
|                               | 240  |      | 50 |

## Ladders

A ladder is a unique series-parallel configuration. It is arranged in a cascade of series and parallel connections. Ladders are used in a variety of applications, one of which will be examined in the next section.

The name is obvious based on the appearance of the network. An example resistive ladder network is shown in Figure 5.5. The main thing to note is that the ladder network consists of “sections loading sections” repeatedly. By loading, we mean that this element (the load) draws off current and power from the prior section. As a result, simple two-resistor voltage dividers cannot be used. For example, it is a common error to assume that  $R _ { I }$  and  $R _ { 2 }$  create a voltage divider which can be used to determine  $V _ { b f }$  if  $V _ { g }$  is known. Similarly, the uninitiated may believe incorrectly that  $R _ { 3 }$  and  $R _ { 4 } ,$  or  $R _ { 5 }$  and  $R _ { 6 }$  create voltage dividers.

R4 R

Figure 5.5 A resistive ladder network.

In fact, the only proper voltage divider in this configuration is between  $R _ { 7 }$  and  $R _ { 8 }$ . The reason for this becomes apparent if we imagine determining the equivalent resistance of the network by placing an ohmmeter at terminals a and f. The ohmmeter will apply a current to node  $a$  which passes through  $R _ { I } .$  At node  $b$  this current splits, part going down  $R _ { 2 }$  and part continuing through  $R _ { j } .$  Clearly then,  $R _ { I }$  and  $R _ 2$  are not in series as they do not see the same current. Further, the current that flows through  $R _ { 3 }$  enters node  $c$  where it splits again, part down  $R _ { t }$  with the remainder flowing through  $R _ { 5 }$ . Thus,  $R _ { 3 }$  and  $R _ { t }$  are not in series, either. The same sort of thing happens again at node d. This would continue for as many rungs as are on the ladder, the sole exception being the final two resistors which  $a r e$  in series  $( R _ { 7 }$  and  $R _ { 8 }$  here).

---


# PDF Page 142

How then do we find the equivalent resistance of this network? We begin at the end farthest from the open terminals. We have already noted that  $R _ { 7 }$  and  $R _ { 8 }$  are in series. This pair, if treated as a single resistance, is in parallel with  $R _ 6$  , or  $R _ 6 \| ( R _ 7 + R _ 8 )$ . This group of three is in series with  $R _ { 5 } ,$  yielding  $R _ { 5 } { + } R _ { 6 } \| ( R _ { 7 } + R _ { 8 } ) ^ { 1 5 } .$  This new group of four is in parallel with  $R _ { + }$  yielding  $R _ { t } \| ( R _ { 5 } + R _ { 6 } \| ( R _ { 7 } + R _ { 8 } ) )$ . This group is in series with  $R _ { 3 }$ , and that new group is in turn in parallel with R2. Finally, that penultimate grouping is in series with R1. Therefore, the equivalent resistance of the network is  $R _ { I } + R _ { 2 } | | ( R _ { j } + R _ { 4 } | | ( R _ { 7 } + R _ { 6 } ) ) ) .$  Surely, it is a tad tedious to compute the value, but particularly difficult. A word to the wise: if the goal is determine the voltages at the various nodes or the myriad branch currents, it will be helpful to keep track of the equivalent resistances of the various groupings. For example, if  $V _ { c f }$  is known and the goal is to find  $V _ { d 5 }$  the voltage divider would be  $R _ { \theta } | | ( R _ { 7 } + R _ { \delta } ) / ( R _ { 5 } + R _ { 6 } \| ( R _ { 7 } + R _ { 8 } ) )$ .

## Example 5.2

A resistive ladder network is shown in Figure 5.6. Determine its equivalent resistance.

Starting at the far end from the open terminals, we note that the 7 kΩ and 5 kΩ resistors are in series, yielding 12 kΩ. This is in parallel with the 8 kΩ. 12 k || 8 k is 4.8 kΩ. This is in series with the 1.2 kΩ yielding 6 kΩ. The 6 kΩ equivalent is in parallel with the 1.5 kΩ which yields 1.2 kΩ.

Finally, the 1.2 kΩ equivalent is in series with the 3 kΩ, yielding a final equivalent resistance of 4.2 kΩ.

Figure 5.6

Network for Example 5.2.

| 3 k b   | 1.2 k m | c | M | 7k d |
|---------|---------|---|---|------|
| 1.5 k 2 | 8 k 3   |   |   | 5 k  |

Remember, always start at the far end and work toward the open terminals, i.e., the terminals into which you are trying to find the equivalent resistance.

## Example 5.3

A resistive ladder network is shown in Figure 5.7. Determine its equivalent resistance. Network for Example 5.3.

The far end from the open terminals is the extreme left. First, the 6 kΩ and 4 kΩ resistors are in series, yielding 10 kΩ. This is in parallel with the 8 kΩ, achieving approximately 4.444 kΩ. In turn, this is in series with the 2 kΩ yielding 6.444 kΩ. That result is in parallel with the 12 kΩ which yields 4.193 kΩ. Placing this in series

Figure 5.7

|       | 4 k m | b |       | 2k m | c | 10 k m | d | 5 k m |
|-------|-------|---|-------|------|---|--------|---|-------|
| 6 k < |       |   | < 8 k |      | < | 12 k   |   | 20 k  |

<span id="page-141-0"></span>

15 Recall that || has higher precedence than + or –, therefore || is performed first, rather like multiplication when mixed with addition and subtraction.

---


# PDF Page 143

with the 10 kΩ resistor yields 14.193 kΩ. This is in parallel with the 20 kΩ yielding 8.302 kΩ.

Finally, the 8.302 kΩ equivalent is in series with the 5 kΩ, yielding a final equivalent resistance of approximately 13.3 kΩ.

## 5.4 Series-Parallel Analysis

Analysis of series-parallel networks involves recognizing those sub-circuits that are in series or that are in parallel among themselves, performing simplifications as needed, and winding up with a simple series-only or parallel-only equivalent. Then the various laws such as Ohm's law, KVL, KCL, VDR and CDR are applied to the various simplified networks to determine the parameters of interest. There is no single solution technique, each circuit being unique.

Let's begin by considering the circuit of Figure 5.8. To review, this is neither just a series circuit nor just a parallel circuit. If it was a series circuit then the current through all components would have to be same, that is, there would no nodes where the current could divide. This is clearly not the case as the current flowing through  $R _ { l }$  can divide at node  $b ,$  with one portion flowing down through  $R _ { 2 }$  and the remainder through  $R _ { 3 } .$  On the other hand, if it was strictly parallel, then all of the components would have to exhibit the same voltage and therefore there would be only two connection points in the circuit. This is also not the case as there are three such points: a, b and ground.

What  $i s$  true is that resistors  $R _ { 2 }$  and  $R _ { 3 }$  are in parallel. We know this because both components are attached to the same two nodes, b and ground, and must exhibit the same voltage, Vb. As such, we can find the equivalent resistance of this pair and treat the result as a single resistance, let's call it Rx. In this newly simplified circuit, Rx is in series with  $R _ { I }$  and the source,  $E .$  We have reduced the original circuit down to a simple series circuit and thus the series analysis rules may be applied.

There are many solution paths at this point. For example, we could find the total resistance,  $R _ { t } ,$  by adding  $R _ { I }$  to  $R _ { x } .$  Dividing this by  $E$  yields the total current flowing out of the source,  $I _ { i o i a l }$ . This current must flow through  $R _ { I }$  so Ohm’s law can be used to find the voltage drop across  $R _ { I }$ . This same current must be flowing through  $R _ { x }$  so Ohm’s law can be used to find the associated voltage  $( V _ { b } )$ . The currents through  $R _ { 2 }$  and  $R _ { 3 }$  may then be found using Ohm’s law for each resistor (e.g., the current through  $R _ { 2 }$  must be  $V _ { b } / R _ { 2 } ) .$  Alternately, these currents may be found by using the current divider rule between  $R _ { 2 }$  and  $R _ { 3 }$  (e.g., the current through  $R _ { 2 }$  must be  $I _ { w t a l } \cdot R _ { l } / ( R _ { l } + R _ { 2 } ) ;$  remember, the current divider rule uses the ratio of the  $o p p o s i t e$  resistor over the sum).

Figure 5.8 A simple series-parallel circuit.

R1 M b

---


# PDF Page 144

Another solution path would be to apply the voltage divider rule to  $R _ { l }$  and  $R _ { x }$  in order to derive the two voltage drops (or the rule can be applied to find just one of the drops and the other voltage may be found by subtracting that from the source, an application of KVL). Once the voltages are determined, Ohm's law can be used to find the currents. If powers are needed, they are easily determined once the voltages and currents are found.

## Example 5.4

A series-parallel circuit is shown in Figure 5.9. Determine Vb. As we are only interested in finding one voltage, the voltage divider rule is a good candidate. The 1 kΩ is in parallel with the 3 kΩ, yielding an equivalent resistance of 750 Ω. From here we apply VDR.

Figure 5.9 Circuit for Example 5.4. 250 a

Vb = E R1+Req Req Vb = 6V 250Ω+750Ω 750 Ω  $V _ b = 4 . 5 \text { V }$ 

To clarify the current directions and voltage polarities, the circuit is redrawn and appropriately labeled in Figure 5.10. We can crosscheck the answer in a variety of ways. For example, Figure 5.10 indicates, via KVL, that the voltage drop across the  $2 5 0 ~ \Omega$  resistor plus  $V _ { b }$  must equal the source voltage of 6 volts. Consequently, V250 must be 6 volts minus 4.5 volts, or 1.5 volts. Ohm's law then indicates that the current through the 250 Ω must be 1.5 V/250 Ω, or 6 milliamps. Based on the earlier resistive equivalence, the total resistance as seen by the source must be 250 Ω in series with 750 Ω, or 1 kΩ. This indicates the source current must be 6 V/1 kΩ, or 6 milliamps. As the source and the 250 Ω are in series, they must see the same current. This crosscheck shows that they do: happy happy joy joy.

We can go further and verify the currents via KCL. For the first parallel resistor we find:

I 1k = 1 kΩ Vb

Figure 5.10 Circuit for Example 5.4 with polarities and directions included.

I 1k = 4.5V 1 kΩ

$$I _ { 1 \text { k } } = 4 . 5 \text { m A }$$

250 m

---


# PDF Page 145

And for the second resistor we see:

I 3k = 1 kΩ V b  $I _ { 3 k } = \frac { 4 . 5 V } { 3 k \Omega }$   $I _ { 3 \text { k } } = 1 . 5 \text { m A }$ 

Obviously, these sum to the entering current of 6 mA.

## Example 5.5

Determine  $V _ { b }$  and the source current in the circuit of Figure 5.11.

In this circuit the 3 kΩ resistor is in parallel with the series combination of the 2 kΩ and 1 kΩ. This leads to an equivalent resistance of 3 kΩ in parallel with 3 kΩ, or 1.5 kΩ. From here we can find the source current.

Figure 5.11 Circuit for Example 5.5.

I s = RTotal E I s = 15k Ω 30 V  $I _ s = 2 0 \text { m A }$ 

This current should split evenly down the two vertical paths as they each present 3 kΩ of resistance (10 mA each achieves 30 volts for Va, which is the source).

The voltage divider rule is a good choice for  $V _ { b }$  as we know the applied voltage.

Vb = E R1+Req Req

$$V _ b = 3 0 \text { V } \frac { 1 8 0 \text { k } } { 1 \text { k } \Omega + 2 \text { k N } \Omega }
V _ b = 1 0 \text { V }$$

- -

30 V 3 KS 2 k

For clarity, the circuit is redrawn and relabeled with current directions and voltage polarities in Figure 5.12. As a further exercise, try to verify the answers above using alternate means, as illustrated in Exercise 5.4.

Figure 5.12

Circuit for Example 5.5 with polarities and directions included.

---


# PDF Page 146

As the circuit grows, more and more solution paths exist. Consider the circuit of Figure 5.13. In this case,  $R _ { 3 }$  and  $R _ { t }$  are in parallel. This parallel combination is in series with  $R _ 2$ . Finally, this set of three resistors is in parallel with  $R _ { l }$  and  $E$ , reducing to a parallel circuit. Consequently, we know that the voltage across  $R _ { l }$  must be equal to  $E .$  Also, the currents through  $R _ { l }$  and  $R _ { 2 }$  must add up to the current exiting the source (KCL). Further, the currents through  $R _ { 3 }$  and  $R _ { 4 }$  must add up to the current flowing through  $R _ { 2 }$  (KCL). Also, the voltages across  $R _ { 3 }$  and  $R _ { 4 }$  must be the same (they are in parallel) and that this voltage plus the voltage across  $R _ { 2 }$  must equal  $E$  (KVL). One solution path would be to find the total resistance as seen by the source,  $R _ { I } \parallel ( R _ { 2 } + ( R _ { 3 } \parallel R _ { 4 } ) )$  , and use this to find the total current flowing out of the source. The current divider rule can then be used between R1 and the equivalent resistance  $( R _ { 2 } + ( R _ { 3 } \parallel R _ { 4 } ) ) .$  Ohm’s law can be used subsequently to find various voltage drops. Alternately, the voltage divider rule can be used between  $R _ { 2 }$  and the parallel equivalent  $( R _ { j } \parallel R _ { t } )$  as this combination is driven by E. Knowing the voltages, the currents may be determined. With so many possible solution paths for large circuits, it is often worthwhile to take a moment to map out a strategy rather than just “diving in” and hoping it will all work out.

| Figure 5.13 A slightly more complex series-parallel circuit. |    |      |    |
|--------------------------------------------------------------|----|------|----|
| a R2 b                                                       |    |      |    |
| E                                                            | R1 | R3 S | R4 |

Example 5.6

| The circuit of Figure 5.14 is the same as the resistive network presented in                                                                                                              |    |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----|
| Example 5.1 but with the addition of a voltage source.                                                                                                                                    |    |
| Determine Vb, Vc, Vd, the source current Is, and the current flowing through the 40 Ω resistor, I40.                                                                                      |    |
| Thanks to Example 5.1, the equivalent resistances of various portions have already been determined, saving some time. To reiterate, the pair of 100 Ω resistors are in parallel for 50 Ω. | 16 |
| That's in series with the 30 Ω for 80 Ω. In the middle path, the                                                                                                                          |    |
| 200 Ω and 40 Ω are in series, yielding 240 Ω. 240    80 = 60 Ω.                                                                                                                           |    |
| This is in series with the 10 Ω, yielding a total resistance loading the source of 70 Ω.                                                                                                  |    |

| Figure 5.14              |    |
|--------------------------|----|
| Circuit for Example 5.6. |    |
| 10                       | 30 |

I s = RTotal E I s = 70Ω 16V  $I _ s \approx 2 2 8 . 6 \text { m A }$ 

The three voltages can be quickly found via VDR as we know all of the associated sub-circuit resistances.

---


# PDF Page 147

## Vb = E Rx+Ry Rx

Vb = 16V 60Ω+10Ω 60 Ω

$$V _ b \approx 1 3 . 7 1 \text { V }$$

## V c = Vb Rx+Ry Rx

Vc =13.71 V 50 Ω+30Ω 50Ω

$$V _ c \approx 8 . 5 7 \text { V }$$

## V d = Vb Rx+Ry Rx

Vd = 13.71V 200 Ω+40 Ω 200 Ω

$$V _ d \approx 1 1 . 4 3 \text { V }$$

Lastly, the current through the 40 Ω resistor can be found by dividing its voltage by its resistance. Its voltage is  $V _ { b } - V _ { d } .$  A quicker method is to note that because it is in series with the 240 Ω, their currents are the same.

I 40 = RSeries V b

I 40 = 13.71 V 240 Ω

$$I _ { 4 0 } \approx 5 7 . 1 \text { m A }$$

Figure 5.15

Once again the circuit is redrawn in Figure 5.15 to illustrate the current directions and voltage polarities. The usefulness of this will become even more apparent in the next example.

Circuit for Example 5.6 with directions and polarities.

## Example 5.6

| Determine Vac and the voltages across each resistor in the circuit of Figure                                                                                                                                                                                                                                                                                                                                                                                         |   |     |          | Figure 5.16 Circuit for Example 5.6. |        |   |      |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---|-----|----------|--------------------------------------|--------|---|------|
| 5.16.                                                                                                                                                                                                                                                                                                                                                                                                                                                                |   |     |          |                                      |        |   |      |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | a |     | 7 k      | b                                    | 10k    | c |      |
| This circuit is perhaps the most complex offered so far. It may not be immediately apparent what the voltage polarities are for the various resistors or the proper current directions. Without these data, it will be impossible to determine Vac. To complicate matters, the voltage of interest is not ground referenced, but instead refers to two nodes located in arbitrary points of the circuit. It is worth recognizing that, by definition, Vac = Va − Vc, |   |     |          | 1 k                                  |        |   |      |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |   | 2 k | 10 m ( ) |                                      | 12 k 3 |   | 24 k |

---


# PDF Page 148

but how are those voltages determined?

To assist with this minor quandary, the circuit has been redrawn in Figure 5.17. Note that the current source and associated 1 kΩ resistor have been flipped to the side, essentially trading places with the 2 kΩ and 7 kΩ series combination. This is entirely acceptable as both subgroups share node b and ground, meaning they are in parallel. Of course, the order of parallel elements in a situation like this does not matter. This orientation, having the source at one end of the circuit, tends to make visualization of current flows a little easier.

In any case, the current exits the source and then splits at node b, some heading through the 10 kΩ with the rest flowing down the 7 kΩ with 2 kΩ series combo. At node  $c$  the current that entered the  $1 0 ~ \mathrm { k } \Omega$  splits again, flowing down into the parallel subgroup of the 12 kΩ and 24 kΩ. Knowing the current directions, the voltage polarities are determined directly.

Now that the circuit has been redrawn, several solution paths might come to mind. For starters, the voltage drop across the 1 kΩ is trivial as both its current and resistance are known. From there, a current divider can be used to find the current flowing down into the series 7 kΩ plus 2 kΩ combo. Ohm's law could then be used to find their voltages. Following that, KCL can be used to find the current through the 10 kΩ (and thus its voltage), and then Ohm's law can be applied to find  $V _ { c }$  by treating the two right-most parallel resistors as a single unit. 10 mA

Another solution path would be to determine the equivalent resistance that loads the current source. This allows the source voltage to be determined, after which a voltage divider may be applied between the 1 kΩ and the remaining five resistors to find Vb. From there, two more voltage dividers can be used to find  $V _ { a }$  and  $V _ { c }$  which will allow determination of the remaining resistor voltages via KVL. There are other possible paths as well but for lack of a better reason, we shall chase the first path that was outlined.

Before getting too deep, it would be wise to determine the equivalent resistances of a few subgroups. First, the 12 kΩ || 24 kΩ combo reduces down to 8 kΩ. This is in series with the 10 kΩ, leaving 18 kΩ for the three right-most resistors. In the middle branch, the 2 kΩ + 7 kΩ series combo is equivalent to 9 kΩ. The parallel combination of 9 kΩ || 18 kΩ yields 6 kΩ. Finally, this last bit is in series with the 1 kΩ producing 7 kΩ for the equivalent resistance of all resistors.

Figure 5.17

Circuit for Example 5.6

redrawn and with polarities

and current directions added.

10 k

---


# PDF Page 149

The source voltage and the voltage across the 1 kΩ resistor are determined via Ohm's law:

V source = I source×Requivalent V source = 10 mA×7k Ω V source = 70 V

 $V _ { 1 k } = I _ { s o u r c e } \times R$  V1k = 10mA×1k Ω V1k = 10 V

As the source produces 70 volts and the drop on the 1 kΩ is 10 volts, then by KVL,  $V _ { b }$  must be  $7 0$  volts  $- 1 0$  volts, or 60 volts (which will be useful for a crosscheck in a moment). Using a current divider, the 10 mA source splits between the middle and right branches. The equivalent resistances of those branches are 9 kΩ and 18 kΩ, as found earlier.

I middle = I source Rih+Riddl Rright I middle = 10 mA 18k Ω 18 k Ω+9k Ω

$$I _ { m i d d e } \approx 6 . 6 6 7 \text { m A }$$

Via KCL, the right branch current must be 10 mA − 6.667 mA, or approximately 3.333 mA. As a crosscheck, if 6.667 mA passes through a total of 9 kΩ, that produces a voltage drop of 60 volts, exactly as expected from the earlier calculation for node b. At this point, the current through each resistor is known (treating the 12 kΩ || 24 kΩ combo as a unit) and therefore Ohm's law may be used to determine their voltage drops. They are summarized below.

$$V _ { 7 k } \approx 4 6 . 6 7 \mathrm { ~ V ~ }$$

$$V _ { 2 k } \approx 1 3 . 3 3 \mathrm { ~ V ~ }$$

$$V _ { I 0 k } \approx 3 3 . 3 3 \text { V }$$

$$V _ { I 2 k } = V _ { 2 4 k } \approx 2 6 . 6 7 \text { V }$$

Finally, to determine  $V _ { a c }$  we know that  $V _ { a c } = V _ { a } - V _ { c }$  and by observation  $V _ { a }$  is the drop across the 2 kΩ while Vc is the drop across the 12 kΩ || 24 kΩ combo.

Vac = Va−V c Vac ≈ 13.33V−26.67 V

$$V _ { a c } \approx - 1 3 . 3 3 \mathrm { ~ V ~ }$$

---


# PDF Page 150

Do not let the negative sign be bothersome. All it indicates is that node a is at a lower potential than node c, i.e., that node a is 13.33 volts below node c. It is also purely coincidental that  $V _ { a c }$  and  $V _ { a }$  have the same magnitude. In the lab, if a voltmeter is connected such that the red (positive) lead is attached to node a and the black (negative or reference) lead is attached to node c, the meter will show a negative value. If the leads are connected in reverse, thus measuring  $V _ { c a }$  the voltage will show up as positive (meaning that node  $c$  is higher in potential than node a, the reverse way of looking at the situation)16 .

## Any Route Works

In the example just completed it was noted that, by definition,  $V _ { a c } = V _ { a } - V _ { c }$  and this dictated the method employed to find said voltage. It turns out that this is just one of many ways of determining a voltage from one point to another. In general:

To find some voltage  $V _ { x y }$  start at point X and proceed along  $a n y$  convenient route to Y, subtracting voltage rises (polarities of − to +) and adding voltage drops (polarities of + to −) along the way.

In the prior example, an obvious route for  $V _ { a c }$  would be to go down the  $2 ~ \mathrm { k \Omega }$  and then up the 12 kΩ. That gives a drop of approximately13.33 volts (positive). Going up the 12 kΩ produces a rise of approximately 26.67 volts (negative). The result is approximately −13.33 volts, as previously calculated. The technique states that any route may be used, no matter how inefficient or wacky it might be. To verify this, one odd route might be to go up the 7 kΩ, down through the 1 kΩ and source, and then up through the 24 kΩ. The summation would be − 46.67 − 10 + 70 − 26.67, or approximately −13.33 volts once again. An easy way to remember whether the potential is added or subtracted is to just look at the polarity sign where the component is entered along your chosen route.

## R-2R Ladder

As promised earlier in the chapter, it's time to look at a ladder network. While ladders can use any resistance values desired, certain ratios turn out to be eminently practical. Of particular note is the R-2R ladder, an example of which is shown in Figure 5.18, and which is being driven by a current source. In this configuration, only two different resistor values are used; some initial value and a second value of precisely twice that size. As drawn in Figure 5.18, all horizontal resistors use value R (6 kΩ here) while all of the vertical resistors use 2R (12 kΩ here) with the exception of the very last, or terminating, resistor which uses R.

<span id="page-149-0"></span>

16 Or, if you prefer this situation posed as a question: When standing normally, is your head above your feet or are your feet below your head? Answer: Yes!

---


# PDF Page 151

It turns out that this arrangement offers something very unique: a halving of successive node voltages and branch currents. This is extremely useful in digital to analog conversion circuits; the sort of hardware that would turn the digital bits of an MP3 or WAV file into listenable analog signals to feed loudspeakers or headphones.

Here is how it works. Starting at the far right end, it should be obvious that the last two  $6 ~ \mathrm { k } \Omega$  resistors comprise a  $5 0 \%$  voltage divider, and thus  $V _ { e }$  will half of  $V _ { d } .$  The combination of the final three resistors works out to 12 kΩ || (6 kΩ + 6 kΩ), or 6 kΩ again. Thus, the divider from c to d is also 50%. This process repeats as we move to the left, each equivalent working out to R and resulting in a 50% voltage divider. It will not matter what value is chosen for R. As long as 2R is used for the other set of resistors, the result will always be successive 50% voltage dividers.

## Example 5.7

Determine all lettered node voltages in the circuit of Figure 5.18. Continuing the prior analysis, the entire resistor network presents an equivalent resistance of 12 kΩ. The node a voltage is determined by Ohm's law:

 $V _ a = I \times R$  Va = 24mA×12 kΩ  $V _ a = 2 8 8 \text { V }$ 

The prior analysis indicated that the subsequent node voltages should be, from left to right, 144 volts, 72 volts, 36 volts and 18 volts. A quick check follows. The source of 24 mA flows into the left-most 6 kΩ, producing a drop of  $1 4 4$  volts by Ohm’s law. This can be subtracted from  $V _ { a }$  (288 V) to arrive at Vb, or 144 volts, or half of the prior node voltage, as expected. The current through the left-most vertical resistor must be Vb/12 kΩ, or 12 mA. That's half of the entering current, as expected. KCL indicates that the remaining current, 24 mA − 12 mA, or 12 mA, must be flowing into the second 6  $\mathrm { k } \Omega$  between nodes  $b$  and  $c .$  This will produce a voltage drop of  $7 2$  volts across that resistor. In other words,  $V _ { c }$  must be  $7 2$  volts less than  $V _ { b }$  (144 volts), or 72 volts. This is half of Vb, as expected. Likewise, the current

---


# PDF Page 152

flowing down through the second 12 kΩ must be Vc/12 kΩ, or 6 mA, once again half of the preceding current, as expected. The process continues as we move to the right, each subsequent node seeing half the voltage of the prior node and each current getting cut in half as well.

## Computer Simulation

In order to verify the results of Example 5.7, the R-2R ladder circuit is entered into a simulator, as shown in Figure 5.19. The numbered nodes 1 through 5 in the simulation schematic correspond to the lettered nodes of the original circuit, a through e, respectively. This is one example where the use of virtual instruments would result in a very cluttered display with five multimeters. Consequently, the simulation uses a DC operating point analysis with a single output window, as shown in Figure 5.20.

Although the node numbers are not in ascending order, the voltages are a perfect match to the results computed previously. Each successive node sees half the voltage of the prior node. Although not explicitly listed here, it should be obvious that the currents will also be cut in half when progressing from left to right, via a quick application of Ohm's law.

|     |        |        |            | 5 |
|-----|--------|--------|------------|---|
| Ohm | 6kOhm  | 6kOhm  | 6kOhm      |   |
| 4mA | 12kOhm | 12kohm | 12khm 6Ohm |   |
| 0   |        |        |            |   |

Figure 5.19

The circuit of Example 5.6 in a simulator.

---


# PDF Page 153

Analysis Graphs

|                      | File Edit View | Tools |            |
|----------------------|----------------|-------|------------|
| 0                    |                |       | - 비티비시 회이회 |
| » DC operating point |                |       |            |

Figure 5.20 Simulation results of the circuit of Example 5.7.

|                    | Operating Point |
|--------------------|-----------------|
| DC Operating Point |                 |
| \$3                | 72.00000        |
| \$1                | 288.00000       |
| \$ 2               | 144.00000       |
| \$ 4               | 36.00000        |
| \$ 5               | 18.00000        |

## Bridges

A bridge is a particular series-parallel configuration consisting of two pairs of series connected elements placed in parallel. An example of a resistive bridge being driven by a voltage source is shown in Figure 5.21. In this circuit,  $R _ { l }$  and  $R _ { 2 }$  create one series connection while  $R _ { 2 }$  and  $R _ { 3 }$  create the other. The two pairs are then placed in parallel. While this circuit is shown with a voltage source, it could also be driven by a current source. Other elements might also be added.

A typical use for a bridge is the measurement of some environmental quantity. As stated in Chapter 2, there are certain resistive devices that are sensitive to environmental change. Examples include photoresistors, whose resistance is a function of light level; and thermistors, whose resistance is a function of temperature.

To understand the operation, the voltages  $V _ { b }$  and  $V _ { c }$  are established by the voltage dividers comprised of  $R _ { l }$  and  $R _ { 2 }$  ; and  $R _ { 3 }$  and  $R _ { 4 }$  , respectively. With ordinary resistors, these voltages would be unchanging and therefore  $V _ { b c }$  would also be a fixed value. We shall set it up such that  $V _ { b }$  and  $V _ { c }$  are the same voltage, and thus  $V _ { b c }$  will be zero. Now assume that we replace  $R _ { I }$  with a photoresistor. As the light level increases, its resistance decreases. This will cause  $V _ { b }$  to rise which will cause  $V _ { b c }$  to go positive. If the light level decreases, the resistance of  $R _ { I }$  will increase, forcing  $V _ { b }$  to drop which will cause  $V _ { b c }$  to go negative. The greater the change in light, the larger  $V _ { b c }$  will be, and its sign indicates whether the light level has increased or decreased compared to the original set point. By simply placing some manner of voltmeter between points b and c, we can create a display that indicates light levels.

Figure 5.21

A resistive bridge network.

2 c R4

---


# PDF Page 154

If we want to flip the sign, we would place the photoresistor in the position of R2 instead of R1. Further, it is possible to increase the sensitivity by using sensors at opposite corners (e.g.,  $R _ { l }$  and  $R _ { t }$  and comparative or differential measurements are possible by using both sides (e.g.,  $R _ { I }$  with  $R _ { 3 } )$ .

## Example 5.8

Figure 5.22

Determine  $V _ { b c }$  in the circuit of Figure 5.22.

Circuit for Example 5.8.

Perhaps the most straightforward way to do this is to treat each half as a voltage divider and then subtract  $V _ { c }$  from  $V _ { b }$ .

 $V _ b = E \frac { R _ s } { R _ 2 + R _ 1 }$  Vb = 12V 2k Ω+1k Ω 2k Ω  $V _ b = 8 \text { V }$  Vc = E R4+R3 R4 Vc =12 V 4k Ω+3k Ω 4k Ω  $V _ c \approx 6 . 8 5 7 \text { V }$ 

12 V

Thus,  $V _ { b c }$  is  $8$  volts minus  $6 . 8 5 7$  volts, or  $1 . 1 4 3$  volts.

## Computer Simulation

In order to verify the results of Example 5.8, the bridge network of Figure 5.22 is entered into a simulator, as depicted in Figure 5.23.

Figure 5.23

The circuit of Example 5.8 in a simulator.

kOhm 2 khm >4kOhm 0

---


# PDF Page 155

A DC operating point analysis is run and the results are shown in Figure 5.24. The voltages are precisely as expected.

\* File Edit View Analysis Graphs Tools 이이모지오 지머리의 비티비시ᄒ 도비시 ) DC operating point

- E 83

Figure 5.24

Simulation results for the bridge circuit of Example 5.8.

|                    | Operating Point |
|--------------------|-----------------|
| DC Operating Point |                 |
| \$3                | 6.85714         |
| \$1                | 12.00000        |
| § 2                | 8.00000         |

## Final Comments

Series-parallel simplification techniques will not work for all circuits. Complex multi-source circuits and some resistive networks such as delta configurations or five-element bridge configurations require other techniques that will be addressed in later chapters.

## 5.5 Summary

In this chapter we have determined how to identify basic series-parallel networks driven by a single effective voltage or current source. A key element here is to identify sub-circuits or subgroups of resistors that are comprised of either series-only or parallel-only configurations within themselves. These groupings can then be reduced to equivalent resistances using series and parallel combination techniques examined in earlier chapters. This process may be repeated until the entire circuit is simplified down to either a single series loop or parallel arrangement of resistors driven by a voltage or current source.

Once a circuit has been simplified, series and parallel analysis techniques, and laws such as Ohm's law, KVL, KCL, VDR and CDR, may be employed to determine various voltages and currents in the simplified equivalent. Given these results, the circuit may be expanded back into its original form in stages, reapplying these rules and techniques to determine voltages and currents within the sub-circuits. The process may be iterated until every current and voltage in the original circuit is

---


# PDF Page 156

discovered, if desired. Once these values are determined, power calculations are trivial.

There is an infinite variety of series-parallel configurations and consequently no single solution technique will work for all of them. Indeed, the more complex the circuit, the more solution paths there are for that circuit. It is therefore wise to plan some strategy for a solution instead of randomly “diving in” in order to ease the ultimate effort.

Two series-parallel configurations of note are the ladder network and the bridge network. A resistive ladder may be used to derive several different currents or voltages from a single source; the R-2R variation being particularly useful in that it divides the source down by powers of two. A basic resistive bridge is comprised of four elements arranged as a pair of series resistors in parallel with another pair of series resistors. Bridges can be used as part of a measurement scheme. For example, one or more of the resistors could be environmentally sensitive, such as a photoresistor, force sensing resistor or thermistor. As the associated variable changes, the resistance of the sensor changes which unbalances the bridge, and the resulting voltage indicates both the magnitude and sign of said environmental change.

## Review Questions

1. In general, describe the process of reducing a series-parallel resistive network down to a single equivalent resistance.  
2. Do Ohm's law, KVL and KCL still apply in series-parallel networks? Why?  
3. Is there a finite number of variations of series-parallel networks? Why/why not?  
4. Describe the primary functional characteristic of an R-2R ladder network.  
5. What is meant by the terms “load” and “loading”, as in  $^ { e } R _ { l }$  loads  $R _ { 2 }$ ”?  
6. How might a bridge network be used to sense changes in temperature?  
7. Describe a general procedure to find the voltage between two arbitrary points in a series-parallel circuit.

---


# PDF Page 157

## 5.6 Exercises

## Analysis

1. In the circuit of Figure 5.1, which individual resistors are strictly in series and which are in parallel?

5 k

Figure 5.1

2. In the circuit of Figure 5.2, which individual resistors are strictly in series and which are in parallel?

Figure 5.2

3. In the circuit of Figure 5.3, which individual resistors are strictly in series and which are in parallel?

10

Figure 5.3

---


# PDF Page 158

4. In the circuit of Figure 5.4, which individual resistors are strictly in series and which are in parallel?

Figure 5.4

5. In the circuit of Figure 5.5, which individual resistors are strictly in series and which are in parallel?

|     | 400 |            |
|-----|-----|------------|
|     |     | Figure 5.5 |
| 200 | 0   |            |

6. In the circuit of Figure 5.6, which individual resistors are strictly in series and which are in parallel?

Figure 5.6

7. In the circuit of Figure 5.7, which individual resistors are strictly in series and which are in parallel?

Figure 5.7

---


# PDF Page 159

8. In the circuit of Figure 5.8, which individual resistors are strictly in series and which are in parallel?

| 1 k |   | 5 k |     | 6 k |     |            |
|-----|---|-----|-----|-----|-----|------------|
|     | m | m   |     |     |     | Figure 5.8 |
|     |   |     | 7 k |     | 8 k |            |

9. Determine the equivalent resistance of the network shown in Figure 5.1 (i.e., as if an ohmmeter is connected to the two terminals).  
10. Determine the equivalent resistance of the network shown in Figure 5.2.  
11. Determine the equivalent resistance of the network shown in Figure 5.3.  
12. Determine the equivalent resistance of the network shown in Figure 5.4.  
13. Determine the equivalent resistance of the network shown in Figure 5.5.  
14. Determine the equivalent resistance of the network shown in Figure 5.6.  
15. Determine the equivalent resistance of the network shown in Figure 5.7.  
16. Determine the equivalent resistance of the network shown in Figure 5.8.  
17. For the circuit of Figure 5.9, find voltages  $V _ a$ ,  $V _ b$  and Vab.

Figure 5.9

18. For the circuit of Figure 5.9, find the current through each resistor.  
19. For the circuit of Figure 5.10, find the current through each resistor.

3 k

Figure 5.10

20. For the circuit of Figure 5.10, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

---


# PDF Page 160

21. For the circuit of Figure 5.11, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

36

Figure 5.11

22. For the circuit of Figure 5.11, find the current through each resistor.

23. For the circuit of Figure 5.12, find the current through each resistor.

Figure 5.12

24. For the circuit of Figure 5.12, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .  
25. In the circuit of Figure 5.13, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

Figure 5.13

26. In the circuit of Figure 5.13, find the current through each resistor.

27. In the circuit of Figure 5.14, find the current through each resistor.

---


# PDF Page 161

28. In the circuit of Figure 5.14, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

Figure 5.14

29. For the circuit of Figure 5.15, find voltages  $V _ b$ ,  $V _ c$  and Vcb.

Figure 5.15

30. For the circuit of Figure 5.15, find the current through the 470 Ω and 3.6 kΩ resistors along with the source current.  
31. For the circuit of Figure 5.16, find the current through the 2 kΩ and 5.1 kΩ resistors along with the source current.

Figure 5.16

32. For the circuit of Figure 5.16, find voltages  $V _ { c } , \, V _ { b c }$  and  $V _ { a b }$ .

---


# PDF Page 162

33. For the circuit of Figure 5.17, find voltages  $V _ { a }$  and  $V _ { b }$ .

b k Figure 5.17

34. For the circuit of Figure 5.17, find the current through the 10 kΩ and 4 kΩ resistors along with the source current.  
35. For the circuit of Figure 5.18, find the current through the 30 kΩ and the left-most 36 kΩ resistors along with the source current.

Figure 5.18

48 k

36. For the circuit of Figure 5.18, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .  
37. In the circuit of Figure 5.18, must the currents through the two 36 kΩ resistors be the same? Why/why not?  
38. In the circuit of Figure 5.18, must the currents through the two 48 kΩ resistors be the same? Further, must these currents be the same as the currents through the two 36 kΩ resistors Why/why not?  
39. For the circuit of Figure 5.19, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

3 k b Figure 5.19

40. For the circuit of Figure 5.19, find the current through the 3 kΩ, 11 kΩ, and both 9 kΩ resistors.

---


# PDF Page 163

41. Given the circuit of Figure 5.20, find the current through the 47 kΩ, 5.1 kΩ, and 3.9 kΩ resistors.

47 k VV Figure 5.20

42. Given the circuit of Figure 5.20, find voltages  $V _ a$ ,  $V _ b$  and  $V _ { a b }$ .

43. For the circuit of Figure 5.21, find voltages  $V _ { b } , \, V _ { c }$  and  $V _ { d }$ .

|   | 20 k |      | Figure 5.21 |
|---|------|------|-------------|
| k |      | 70 k |             |

44. For the circuit of Figure 5.21, find the current through the 6.8 kΩ, 8.5 kΩ, and 20 kΩ resistors.  
45. The circuit of Figure 5.22 is called an R-2R ladder. Find the current through each of the 60 kΩ resistors.

60 k 60 k 60 k 30 k Figure 5.22

46. Given the circuit of Figure 5.22, find voltages  $V _ b , V _ c , V _ d$  and Ve. What is unique about this configuration?

---


# PDF Page 164

47. For the circuit of Figure 5.23, find voltages  $V _ a$ ,  $V _ b$  and  $V _ { a b }$ .

Figure 5.23

48. For the circuit of Figure 5.23, find the current through each of the resistors.

49. For the circuit of Figure 5.24, find the current through each of the resistors.

Figure 5.24

50. For the circuit of Figure 5.24, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .  
51. Given the circuit of Figure 5.25, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

Figure 5.25

52. Given the circuit of Figure 5.25, find the current through each of the resistors.  
53. For the circuit of Figure 5.26, find the current through the 200 Ω, 400 Ω, and 100 Ω resistors.

Figure 5.26

300

---


# PDF Page 165

54. For the circuit of Figure 5.26, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .  
55. Given the circuit of Figure 5.27, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

5 k b Figure 5.27

56. Given the circuit of Figure 5.27, find the current through the 5 kΩ, and 6 kΩ resistors.  
57. For the circuit of Figure 5.28, find the current through the 9 kΩ and rightmost 82 kΩ resistors.

Figure 5.28

58. For the circuit of Figure 5.28, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .  
61. For the circuit of Figure 5.29, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

59. Must the current through the 82 kΩ resistors be identical in the circuit of 4.28? Why/why not?  
60. Must the current through the 25 kΩ resistors be identical in the circuit of 4.28? Must they be the same as the currents through the 82 kΩ resistors?

Why/why not?

30 k

Figure 5.29

62. For the circuit of Figure 5.29, find the current through the 30 kΩ, 5 kΩ, and 1 kΩ resistors.

---


# PDF Page 166

63. For the circuit of Figure 5.30, find the current through the 1 kΩ, 2.2 kΩ, and 18 kΩ resistors.

Figure 5.30

64. For the circuit of Figure 5.30, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { c } .$  65. Given the circuit of Figure 5.31, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ .

Figure 5.31

66. Given the circuit of Figure 5.31, find the current through the 20 kΩ, 15 kΩ, and 3.3 kΩ resistors.  
67. The circuit of Figure 5.32 is referred to as an R-2R ladder network. Find the current through each of the 4 kΩ resistors.

Figure 5.32

68. For the circuit of Figure 5.32, find voltages  $V _ { a } , \, V _ { b }$  and  $V _ { a b }$ . What is the unique characteristic of this configuration?

---


# PDF Page 167

## Design

69. Determine a new value for the 33 Ω resistor in Figure 5.9 such that the source current is 10 mA.  
70. Determine a new value for the 20  $\mathrm { k } \Omega$  resistor in Figure 5.12 such that  $V _ { b }$  is 4 volts.  
71. Determine a new value for the 470  $\Omega$  resistor in Figure  $5 . 1 5$  such that  $V _ { b }$  is 6 volts.  
72. Determine a new value for the 1 kΩ resistor in Figure 5.14 such that the source current is 20 mA.  
73. Determine a new value for the 12  $\mathrm { k } \Omega$  resistor in Figure  $5 . 1 6$  such that  $V _ { b c }$  is 0 volts.  
74. Given the circuit of Figure 5.24, determine a new value for the 100 k Ω resistor such that  $V _ { a }$  is  $7 5$  volts.  
75. Given the circuit of Figure 5.23, determine a new value for the current source such that  $V _ b$  is  $8$  volts.  
76. Determine a new value for the 2.2 kΩ resistor in Figure 5.30 such that Vbc is 0 volts.  
77. Given the circuit of Figure 5.32, determine a new value for the current source such that  $V _ e$  is 1 volt.

## Challenge

78. Utilizing only 1 kΩ resistors, create a series-parallel combination that achieves 1.25 kΩ of total resistance.  
79. Utilizing only 12 kΩ resistors, create a series-parallel combination that achieves 9 kΩ of total resistance.  
80. Consider the circuit of Figure 5.22. Alter the values of the two right-most 30  $\mathrm { k \Omega }$  resistors such that  $V _ { e }$  is  $1 . 2$  volts. The remaining node voltages should be unchanged from the original circuit.  
81. Alter the circuit shown in Figure 5.22 such that another “wrung” is added to the ladder creating a new right-most node f. If the former terminating 30 kΩ resistor (i.e., the vertical one) is reset to 60 kΩ, determine the values of the resistors on the new wrung such that  $V _ { f }$  is 0.5 volts.

---


# PDF Page 168

82. Given the circuit of Figure 5.25, determine a new value for the 2 k Ω resistor such that  $V _ { b }$  is  $1 2$  volts.  
83. Given the circuit of Figure 5.32, determine new values for the resistors such that all of the node voltages are twice the value of the original circuit's node voltages.

## Simulation

84. Perform a DC simulation on the result of problem 24 to verify the node voltages.  
85. Perform a DC simulation on the result of problem 25 to verify the node voltages.  
86. Perform a DC simulation on the result of problem 43 to verify the node voltages.  
87. Perform a DC simulation on the result of problem 46 to verify the node voltages.  
88. Perform a DC simulation on the result of problem 51 to verify the node voltages.  
89. Perform a DC simulation on the result of problem 68 to verify the node voltages.  
90. Perform a DC simulation on the proposed solution to problem 69 to verify the new design.  
91. Perform a DC simulation of the alteration presented in Challenge problem  
80. Does the new design meet all of the requirements?  
92. Perform a DC simulation of the alteration requested in Challenge problem  
83. Does the new design meet all of the requirements?

---


# PDF Page 169

## Notes

♫♫

---


# PDF Page 170

## 6 Analysis Theorems and Techniques

## 6.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Define whether or not a circuit is a linear bilateral network.  
• Find the voltage source equivalent of a current source and vice versa.  
• Compute voltages and currents in multi-source networks using superposition.  
• Simplify networks using Thévenin's and Norton's theorems.  
• Determine conditions for maximum power transfer and compute the maximum power.  
• Utilize delta-Y and Y-delta conversions for circuit simplification and analysis.

## 6.1 Introduction

As presented in the previous chapter, series-parallel analysis broadened our ability to analyze circuits beyond simple series and parallel networks, and leveraged the laws and techniques learned in earlier chapters. In this chapter we shall examine a number of theorems and techniques to help us analyze yet more complex circuits and address specialized applications. Specifically, we will address a method of analyzing circuits that contain multiple current and/or voltage sources that are connected in a non-trivial fashion (i.e., not just series voltage sources or parallel current sources). It is called the superposition theorem and can be applied to any circuit or parameter that meets certain requirements, including circuits that have both current sources and voltage sources together.

We shall also examine several ways of simplifying circuits or making functional equivalents for them. These are more tools to aid in the process of circuit simplification and analysis. The first item in this category is to make more accurate models of our idealized constant voltage and current sources. Once this is completed, it will be possible to convert from one type of source to another, such as creating a current source that is the functional equivalent of a voltage source. By this we mean that if we swap one for the other in any circuit, the remainder of the circuit will behave identically, producing the same component voltage drops and branch currents. This technique is useful in a number of ways, not the least of which is that it can help reduce more complex circuits to ease analysis.

The concept of equivalence can be extended beyond just a single source to an entire network. For this we will explore Thévenin's and Norton's theorems. Using these theorems, entire circuits utilizing dozens of components can be modeled as a single source with an associated resistance. When coupled with the maximum power transfer theorem, these theorems will allow us to determine component values that produce the maximum amount of load power.

---


# PDF Page 171

Finally, we will examine how to find equivalent circuits for certain resistor arrangements that use three connecting points, in other words, resistor arrangements shaped like the letter Y or like a triangle. These are known as delta and Y configurations. These configurations are difficult to address with basic seriesparallel simplification techniques but the conversion equivalences will help solve that issue.

## 6.2 Source Conversions

We begin by considering a more realistic model for constant voltage and constant current sources. The ideal voltage source produces a stated potential forever, and without regard to what it is connected to. The ideal current source behaves similarly; it will always produce the same current regardless of its load. These expectations are not realistic. For example, if we were to place a solid bar of copper across the terminals of a voltage source, the bar may exhibit a resistance of mere milliohms, implying an output current of thousands of amps. Similarly, if we were to disconnect a current source from any load, its effective load would be the resistance of the air between its terminals and Ohm's law would dictate an output voltage of perhaps thousands or even millions of volts. Real world sources do not behave like this.

## Realistic Models for Sources

A highly precise model for any voltage source or current source could be fairly complex but for general purpose work, we can greatly improve our ideal sources by simply adding a resistor to them. This resistance is referred to as the internal resistance of the source. It is important to understand that this is not a resistor, as in an internal component that can be altered, but rather a mathematical addition to the source that better predicts how it will behave. Further, the value of this effective resistance can be deduced in a laboratory via proper measurements.

The model for a voltage source adds a resistance in series, as shown in Figure 6.1.

This resistance sets an upper limit on the source's current output. Even if the output terminals are shorted, the maximum current will be dictated via Ohm's law to be the source voltage divided by the internal resistance, or E/R. Obviously, this internal resistance will create some voltage divider effect with the attached load. To minimize this effect, the internal resistance should be as small as practicably possible. Thus,

The ideal internal resistance of a voltage source is zero ohms (a short).

Given a zero ohm internal resistance, this improved model reverts back to the original ideal source. In the case of a lab power supply, the internal resistance typically will be a small fraction of an ohm.

Figure 6.1

Practical voltage source model.

R

---


# PDF Page 172

For a current source, the improved model adds a resistance in parallel, as shown in Figure 6.2. This resistance sets an upper limit on the source's voltage output. If the output terminals are opened, the maximum voltage will no longer produce a huge voltage. Instead, it is dictated by Ohm's law to be the source current times the internal resistance, or I∙R. This internal resistance will create some current divider effect with the attached load. To minimize this effect, the internal resistance should be as large as practicably possible. Thus,

Figure 6.2 Practical current source model.

The ideal internal resistance of a current source is infinite ohms.

Given an infinite ohm internal resistance (i.e., an open), this improved model reverts back to the original ideal source. From here on, whenever we deal with practical voltage and current sources, we understand that these sources have some associated internal resistance, even if they're not shown explicitly in a schematic diagram. Further, whenever we talk about ideal sources, we simply use a short for the internal resistance of a voltage source and an open for the internal resistance of a current source.

## Source Equivalences

For any simple voltage source consisting of an ideal voltage source with a series internal resistance, an equivalent current source may be created. Similarly, for any simple current source consisting of an ideal current source with a parallel internal resistance, an equivalent voltage source may be created. By “equivalent”, we mean the load currents must be identical for both circuits given any value of load resistance. (Note that if the currents are the same then the voltages must also be the same due to Ohm’s Law.) Consider the simple voltage source of Figure 6.1. Its equivalent current source would be that shown in Figure 6.2. The opposite is also true.

For reasons that will become apparent under the section on Thévenin's theorem following, the internal resistances of these two circuits must be identical if they are to behave identically. Knowing that, it is a straightforward process to find the required value of the other source. As the current/voltage characteristic is linear for these circuits, a plot line can be defined by just two points. The two obvious points to use are the opened and shorted load cases. In other words, if it's equivalent for these two situations, it must work for any load. The shorted load case produces the maximum load current with zero load voltage, while in contrast, the opened load case produces the maximum load voltage with zero load current.

Given a voltage source, the maximum current is developed when the load is shorted producing a current of E/R. Under that same load condition, all of the current from the current source version must be flowing through the load. Therefore, the value of the equivalent current source must be the maximum current of E/R. It would be nonsensical to use a current source that was larger or smaller than this value.

---


# PDF Page 173

To continue, if we look at the open load case, for the voltage source the load current would be zero and the load voltage would be the entire source voltage of E. For the current source, the load would also see no current and its voltage would be the voltage appearing across its internal resistance which is R times the current E/R, or just E. Thus, the two behave identically at the load limits.

Similarly, if we start with a current source, an open load produces the maximum load voltage of I∙R. Therefore, the equivalent voltage source must have a value of I∙R. For the current source, a shorted load would produce a load current equal to the source value, or I. The voltage source version would produce a current of E/R, where the value of E was just found to be equal to I∙R, and thus the load current would be I∙R/R, or just I. Once again, the two versions behave identically at the load limits.

To summarize the process of source conversion:

• The internal resistance will be the same for both versions.  
• If converting from a voltage source to a current source, the value of the current source will be the maximum current available from the voltage source (shorted load case), and is equal to E/R.  
• If converting from a current source to a voltage source, the value of the voltage source will be the maximum voltage available from the current source (opened load case), and is equal to I∙R.

If a multi-source is being converted (i.e., voltage sources in series or current sources in parallel), first combine the sources to arrive at the simplest source and then do the conversion. Do not convert the sources first and then combine them as you will wind up with series-parallel configurations rather than simple sources.

Judicious use of source conversions can sometimes simplify multi-source circuits by allowing converted sources to be combined, resulting in a single source.

Example 6.1

| Determine the current source equivalent for the source of Figure 6.3.                                                                                                                                                                                                                                                                          | Figure 6.3 Source for Example 6.1. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| First off, the resistance value is simply copied over, therefore the internal resistance of the current source is 50 Ω. The value of the current source is computed using Ohm's law based on the maximum current produced under the shorted load case. Thus, all 15 volts drops across the 50 Ω resistance. I s = R E I s = 50Ω 15V I s = 0.3A | 50 m 15 V                          |

---


# PDF Page 174

The equivalent current source is shown in Figure 6.4. We know that this will work for the shorted an opened cases, but if any doubt is left as to its universal nature, simply substitute any other resistance value and compare the outcomes of the two circuits. For no particular reason, let's try using a load of 200 Ω and see if the load currents are identical.

For the original voltage source we can use Ohm's law:

Figure 6.4 Equivalent current source for the source of Figure 6.3.

 $I _ L = \frac { E } { R _ s + R _ L }$  I L = 50Ω+200Ω 15 V  $I _ L = 6 0 \text { m A }$ 

300 m ( )

> 50

For the equivalent current source we can use CDR:

I L = I s Rs+RL Rs  $I _ L = 0 . 3 A \frac { 5 0 \Omega } { 5 0 \Omega + 2 0 0 \Omega }$   $I _ L = 6 0 \text { m A }$ 

Try this with any other load resistor. The results should always be identical.

Now let's try one going the other way.

## Example 6.2

Figure 6.5

Source for Example 6.2.

Determine the voltage source equivalent for the source of Figure 6.5. Once again, the resistance value is simply copied over, therefore the internal resistance of the voltage source is 22 kΩ. The value of the voltage source is based on the maximum voltage produced under the opened load case and is computed using Ohm's law. For the open case, all 15 milliamps flows through the 22 kΩ resistance. 15 mA \$ 22 k

Es = I×Rs

Es = 15 mA×22k Ω

$$E _ s = 3 3 0 \text { V }$$

The equivalent voltage source is shown in Figure 6.6. Again, let's try using another value of load resistor to see if the load current and voltage results are identical between the two sources. This time, we'll match the load to the internal resistance of 22 kΩ.

---


# PDF Page 175

For a voltage source with matched resistances we wind up with a simple 50% voltage divider, thus the load voltage will be half the source voltage, or 165 volts. The original current source sees the current split in half due to the current divider rule. Thus, the load current should be 7.5 mA. Given this current, the load voltage will be,

 $V _ L = I \times R _ s$  V L = 7.5mA×22 k Ω  $V _ { \mathrm { ~ L ~ } } = 1 6 5 \, \mathrm { V }$ 

Figure 6.6

Equivalent current source for the source of Figure 6.5. 22 k

Once again the results turn out to be identical.

Now that we have it is possible to substitute one kind of source for another, it is time to investigate how we might put this to use beyond just giving us a different way of driving a circuit. If applied intelligently, source conversions can be used to simplify and reduce complex circuits, and thus ease computational difficulty. For example, consider the circuit of Figure 6.7.

This circuit is unlike any circuit we have seen so far. Although we have analyzed circuits using multiple voltage sources, they have always been in a simple series loop. As such, their voltages may be added together to find a single equivalent voltage source. Such is not the case here. In this circuit the voltage sources are part of a series-parallel network and thus their potentials cannot be merely added. In fact, there are no further simplifications to be performed on this circuit using basic series-parallel techniques. We appear to be stuck.

But we're not. This circuit can be simplified into a straight all-parallel network through the use of source conversions. The  $E _ { I } , \, R _ { l }$  combo can be converted into one current source while the E2, R2 combo can be converted into a second source. Once these are converted, the resulting circuit will consist of two current sources and three resistors, all in parallel. This is the sort of circuit we solved back in Chapter 4.

Figure 6.7

A dual source circuit.

Example 6.3

| Figure 6.8                                  |                          |     |
|---------------------------------------------|--------------------------|-----|
| Determine Vb for the circuit of Figure 6.8. | Circuit for Example 6.3. |     |
|                                             | 1 k                      | 4 k |

|                                                                 |    | b m |     |
|-----------------------------------------------------------------|----|-----|-----|
| sources. We will treat the resistors attached to their positive | 15 |     | 6 V |

| terminals as their internal resistances. In other words, we have a 15 | 5 k |
|-----------------------------------------------------------------------|-----|
| volt source with 1 kΩ resistance and a 6 volt source with a 4 kΩ      |     |
| resistance.                                                           |     |

---


# PDF Page 176

For the first source, the current will be:

| I s = R E                                     | Figure 6.9                                                               |
|-----------------------------------------------|--------------------------------------------------------------------------|
| I s = 1k 15 V Ω \$I _ s = 1 5 \text { m A }\$ | Equivalent current source version of the circuit depicted in Figure 6.8. |

And for the second source:

|                                          |  | 1.5 mA |
|------------------------------------------|--|--------|
| 1k                                       |  |        |
| I s = R E                                |  |        |
| I s = 4 6V kΩ                            |  |        |
| \$I _ { s } = 1 . 5 \, \mathrm { m A }\$ |  |        |

The equivalent converted circuit is shown in Figure 6.9. Before continuing, it is worth noting that connection nodes a and c no longer exist in this circuit. More on this in a moment. This new circuit consists of a pair of current sources that sum to 16.5 mA and which drive three parallel resistors, 1 kΩ || 4 kΩ || 5 kΩ, or approximately 689.7 Ω. Ohm's law tells us Vb is:

$$V _ b = I _ { T o u a l } \times R _ { E q u i v a l e n t }
V _ b \approx 1 6 . 5 \text { m A } \times 6 8 9 . 7 \Omega
V _ { b } = 1 1 . 3 8 \, \mathrm { V }$$

We can now take this voltage and apply it back into the original (unconverted) circuit. With this potential known, it is relatively easy to determine the other currents and voltages using KVL and Ohm's law. Looking at the 1  $\mathrm { k } \Omega$  resistor, the voltage across it must be 15 V  $- 1 1 . 3 8$  V, or 3.62 V. Therefore, the current through it must be 3.62 mA. Similarly, the voltage across the  $4 ~ \mathrm { k } \Omega$  resistor must be  $1 1 . 3 8$  V  $- 6$  V, or  $5 . 3 8$  V, which yields a current of 1.345 mA. Both of these currents are flowing left to right. Then third current, flowing down through the 5 kΩ, is 11.38 V/5 kΩ, or 2.276 mA. KCL states that the current entering node b must equal the currents leaving. The entering current is 3.62 mA. The exiting currents are 1.345 mA and 2.276 mA, or 3.62 mA when rounded to three places (like the entering current).

As mentioned, nodes a and c disappeared in the converted circuit in Example 6.3. This brings up an important point. Equivalent circuits are equivalent in terms that the items connected to the equivalent behave the same way as they do with the original circuit. That does not mean that the items within the equivalent see the same current or voltage. We do not expect the voltage across the 1 kΩ or 4 kΩ resistors in the converted version to be the same as those in the original version.

---


# PDF Page 177

## 6.3 Superposition Theorem

As useful as the source conversion technique proved to be in Example 6.3, it will not work for all circuits. Thus, more general approaches are needed. One of these methods is superposition.

Superposition allows the analysis of multi-source series-parallel circuits. Superposition can only be applied to networks that are linear and bilateral. Further, it cannot be used to find values for non-linear functions, such as power, directly. Fortunately, if the circuit contains nothing but resistors, and ordinary voltage sources and current sources, the circuit will be a linear bilateral network. Also, although power is a square law function (i.e., it is proportional to the square of voltage or current), it can be computed from the resulting voltage or current values so this presents no limits to analysis.

The basic idea is to determine the contribution of each source by itself, and then adding the results to get the final answer(s). Let's start with an almost trivial example to illustrate the idea. Consider the circuit of Figure 6.10. Here we have two voltage sources driving a pair of resistors. It is a basic series circuit. The way this was approached in Chapter 3 was to combine the sources and the resistors into a single source and resistor. The circulating current could then be found using Ohm's law. As the two sources are in opposition, the net voltage is 10.5 volts while the total resistance is 500 Ω. This yields a circulating current of 21 mA.

Instead of this approach, let's consider the contribution of each source by itself. To do that, we will replace all other sources in the circuit with their ideal internal resistance. From earlier work we have discovered that the ideal internal resistance of a voltage source is a short, or zero ohms. Thus, we wind up with two circuits: one with a 12 volt source that drives 100 Ω, 400 Ω and a short; and a second circuit with a 1.5 volt source that drives pretty much the same thing, but with an opposing current direction. The first circuit produces a clockwise current of 12 V/ 500 Ω, or 24 milliamps. Meanwhile, the second circuit produces a counterclockwise current of 1.5 V / 500 Ω, or 3 mA. As these two currents oppose each other, the resulting current is 24 mA − 3 mA, or 21 mA, the same value originally computed. Granted, this second method is less efficient than the original method but it illustrates the process. More importantly, this process can be applied to a variety of multi-source series-parallel circuits. A key element is to remember the directions of the currents and polarities of the voltages created in the sub-circuits. Without these data, it will be impossible to determine whether the various pieces of the puzzle are added to or subtracted from the total.

Figure 6.10

A dual source circuit.

100

---


# PDF Page 178

To summarize the superposition technique:

• For every voltage or current source in the original circuit, create a new subcircuit. The sub-circuits will be identical to the original except that all sources other than the one under consideration will be replaced by their ideal internal resistance. This means that all remaining voltage sources will be shorted and all remaining current sources will be opened.  
• Label the current directions and voltage polarities on each of the new subcircuits, as generated by the source under consideration.  
• Solve each of the sub-circuits for the desired voltages and/or currents using standard series-parallel analysis techniques. Make sure to note the voltage polarities and current directions for these items.  
• Add all of the contributions from each of the sub-circuits to arrive at the final values, being sure to account for current directions and voltage polarities in the process.

In order to get a better handle on the superposition technique, let's reexamine the the dual source circuit shown in Figure 6.8 (repeated in Figure 6.11 for ease of reference). We will solve this using superposition. As the circuit has two sources, it will require two sub-circuits.

## Example 6.4

| Determine Vb for the circuit of Figure 6.11 using superposition.                                                                                                                                                                                                                           |    |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----|
| As this circuit has two voltage sources, two sub-circuits will be needed. The first sub-circuit will use the 15 volt source. Consequently, the 6 volt source will be replaced with its ideal internal resistance, a short. This new circuit is shown in Figure 6.12.                       | 15 |
| The current directions are as follows: current exits the source and travels through the 1 kΩ producing a voltage drop + to − from left to right. At node b the current splits. The 4 kΩ and 5 kΩ are in parallel so they both see the same voltage. Some of the current flows down through |    |
| the 5 kΩ resistor producing a voltage drop + to − from top to bottom.                                                                                                                                                                                                                      |    |
| The remainder of the current flows to the right, through the 4 kΩ, producing a voltage drop + to − from left to right. Vb can be determined via voltage divider between the 1 kΩ and the parallel                                                                                          |    |
| combo of the 5 kΩ and 4 kΩ. 5 kΩ in parallel with 4 kΩ is approximately 2.222 kΩ.                                                                                                                                                                                                          |    |

|                                   | Figure 6.11              |         |       |
|-----------------------------------|--------------------------|---------|-------|
|                                   | Circuit for Example 6.4. |         |       |
|                                   |                          | 1 k b   | 4 k m |
| Figure 6.12                       |                          |         |       |
| First sub-circuit for the circuit |                          |         |       |
| of Figure 6.11.                   |                          |         |       |
|                                   | a                        | 1 k b m | 4 k m |
| 15                                |                          |         |       |

---


# PDF Page 179

$$V _ b = E \frac { R } { R _ x + R _ y }$$

Vb = 15V 2.222 kΩ+1 kΩ 2.222 kΩ

$$V _ b \approx 1 0 . 3 4 \text { V }$$

The second sub-circuit will use the 6 volt source. Therefore, the 15 volt source will be replaced with its ideal internal resistance, a short. This new circuit is shown in Figure 6.13.

The current directions are as follows: current exits the source and travels through the  $4 ~ \mathrm { k \Omega }$  producing a voltage drop  $+$  to  $-$  from right to left. At node  $b$  the current splits. Now the 1  $\mathrm { k } \Omega$  and  $5 ~ \mathrm { k } \Omega$  are in parallel so they both see the same voltage. Some of the current flows down through the  $5 ~ \mathrm { k } \Omega$  resistor producing a voltage drop  $+$  to  $-$  from top to bottom, just as it did in the first sub-circuit. The remainder of the a current flows to the left, through the 1 kΩ, producing a voltage drop + to  $-$  from right to left. Once again,  $V _ { b }$  can be determined via voltage divider, this time between the 4 kΩ and the parallel combo of the 5 kΩ and 1 kΩ is approximately 833.3 Ω.

Figure 6.13

$$V _ b = E \frac { R _ s } { R _ s + R _ y }$$

Vb = 6V 833.3Ω+4 kΩ 833.3Ω

$$V _ b \approx 1 . 0 3 4 \text { V }$$

Second sub-circuit for the circuit of Figure 6.11.

Both sub-circuits show polarities of  $+$  to  $-$  from top to bottom for  $V _ b$  , therefore these two voltages simply add, for a total of approximately 11.37 volts. This agrees nicely with the result obtained using source conversions. The slight deviation in the final digit is no doubt due to the rounding of intermediate values, such as resistor combinations.

It is instructive to pursue this example further and investigate a current. In the source conversion version it was discovered that the current through the 1 kΩ resistor is 3.62 mA and flowing left to right. Using superposition, the corresponding current in the first sub-circuit can be found using KVL and Ohm's law, (15 V − 10.34 V)/ 1 kΩ, or 4.66 mA flowing left to right. In the second sub-circuit, this current can be obtained using Ohm's law alone, 1.034 V / 1 kΩ, or 1.034 mA flowing right to left. As this current opposes the current from the first sub-circuit, the two values are subtracting leaving approximately 3.63 mA flowing left to right, agreeing with the original answer within rounding error.

| 1 k b |       | 4 k |     |
|-------|-------|-----|-----|
| M     |       |     |     |
|       | 5 k 3 |     | 6 V |

---


# PDF Page 180

## Computer Simulation

For further verification, the circuit of Example 6.4 is entered into a simulator as shown in Figure 6.14.

Figure 6.14 The circuit of Example 6.4 in a simulator.

A DC operating point analysis is performed, as shown in Figure 6.15.

Analysis Graphs = 0 8 File Edit View Tools

» DC operating point

Operating Point DC Operating Point \$ 2 11.37931

Figure 6.15

Simulation results for the circuit of Example 6.4.

The voltage at node 2, which is  $V _ { b }$  in the original circuit, agrees nicely with the values computed previously.

This exploration shows that the superposition technique offers a fairly straightforward method of solving a variety of multi-source series-parallel circuits. It is not without its limitations, though. First, if a circuit has a large number of sources, superposition can become a bit tedious as it requires as many sub-circuits as there are sources, and every one of these sub-circuits requires separate solutions. Second, there are some series-parallel configurations that superposition along with seriesparallel analysis techniques will not solve. We will investigate methods of dealing with these issues later in this chapter and in the following chapter.

---


# PDF Page 181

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


# PDF Page 182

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


# PDF Page 183

Whether determined analytically or empirically, the Thévenin equivalent circuit can replace the original single port network regardless of what the original was connected to. The same voltages and currents will be seen in this other portion, and it won't matter if the other portion is comprised of a single resistor, multiple resistors, multiple resistors and multiple sources, or even multiple resistors and sources wired to a selection of piquant cheeses. The Thévenin equivalent is a true functional equivalent and can be used on any linear bilateral network. Example 6.5

Determine the Thévenin equivalent of the circuit driving the 1 kΩ in Figure 6.21. Verify that the equivalent produces the same voltage across this resistor as the original circuit.

First, we'll redraw the circuit showing the portion to be Théveninized, as shown in Figure 6.22. The open circuit output voltage will be the voltage across the 800 Ω resistor as there will be no voltage drop across the 200 Ω resistor (as no current flows through it into the open). This is found via a simple voltage divider. 10 V

Figure 6.21

Circuit for Example 6.5.

## Eth = E Rx+R Rx

Eth = 10 V 800Ω+100 Ω 800 Ω

| a | 100 b |     | 200 c |
|---|-------|-----|-------|
|   | M     |     | M     |
|   |       | 800 | 1 k   |

$$E _ { i h } \approx 8 . 8 8 9 \, \mathrm { V }$$

The equivalent resistance is found by shorting the voltage source and then combination of the  $1 0 0 \ \Omega$  and 800  $\Omega . \ 2 0 0 + 1 0 0 \parallel 8 0 0 \approx 2 8 8 . 8 9 \ \Omega$ .

simplifying the circuit. The result is 200 Ω in series with the parallel

To determine Vc, we can use a voltage divider between the 1 kΩ and the 288.89 Ω along with the equivalent source voltage of 8.889 volts.

Vc = Eth RL+Rth RL

Figure 6.22

Finding Eth.

10

| a       | 100 b |  | 200 c |
|---------|-------|--|-------|
| 800 Eth |       |  |       |

Vc = 8.889V 1 kΩ+288.89Ω 1k Ω

$$V _ c \approx 6 . 8 9 7 \text { V }$$

Now let’s determine  $V _ { c }$  in the original circuit using series-parallel analysis techniques. Perhaps the quickest approach is a pair of voltage dividers.  $V _ { b }$  is found via a divider between the parallel combination of the 1 kΩ + 200 Ω and the 800 Ω, against the 100 Ω. Vc is is then found using that voltage with a divider between the 1 kΩ and 200 Ω. Using this approach, Vb is approximately  $8 . 2 7 6$  volts and  $V _ { c }$  is approximately  $6 . 8 9 7$  volts, providing an excellent match.

---


# PDF Page 184

It might seem that the Thévenin method is the “long way home” in this example, and it is, but it has the advantage of being more efficient if several different loads are being considered. For example, suppose we decided to determine the output voltage not just for the 1 kΩ, but for a group of a half dozen different resistors. The double voltage divider would have to be determined for each load resistor using the straight series-parallel method but only a single divider needs to be computed for each load when using the Thévenin method. The Thévenin method is also of great use when determining maximum power transfer, as we shall see a later in this chapter.

## Computer Simulation

To verify the results of Example 6.5, the original circuit is recreated in a simulator along its Thévenin equivalent, as shown in Figure 6.23.

3 200 Ohm >800 Ohm >1kOhm

Figure 6.23

The original circuit of Example 6.5 in a simulator along with the equivalent.

A DC operating point analysis is performed and the results are shown in Figure 6.24. Note that the voltages across the identical 1 kΩ loads (nodes 3 and 5) are virtually the same, indicating functional equivalence between the two. The slight deviation is due to the rounding of the Thévenin voltage and resistance.

---


# PDF Page 185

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


# PDF Page 186

Figure 6.26 Circuit for Example 6.6.

| Determine the Thévenin equivalent of the circuit driving the resistor/voltage source combo in Figure 6.26. Verify that the equivalent produces the same voltage across this resistor as the original circuit.                                                                                                                    |       |         | Thevenize |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|---------|-----------|
| 1 Determining Rth is not particularly difficult here. After                                                                                                                                                                                                                                                                      |       | 1250    |           |
|                                                                                                                                                                                                                                                                                                                                  | 15 mA |         | 500       |
| shorting the 10 volt source and open the current source, it                                                                                                                                                                                                                                                                      |       | 23k 6k2 |           |
| can be seen that the 1 kΩ and 3 kΩ are in parallel, yielding 10 V 750 Ω. This is in series with the 1250 Ω for a total of 2 kΩ,                                                                                                                                                                                                  |       |         | 6         |
| which is in turn in parallel with the 6 kΩ. The final result is 1.5 kΩ.                                                                                                                                                                                                                                                          |       |         |           |
| Finding \$E _ { t h }\$ is a little more involved. One possibility is to use a source                                                                                                                                                                                                                                            |       |         |           |
| conversion on the 10 volt source as that will leave us with two parallel current sources that may be combined directly. The converted source will be                                                                                                                                                                             |       |         |           |
| 10 V/ 1kΩ, or 10 mA, in parallel with 1 kΩ. This results in a total of 25 mA feeding upwards with 1 kΩ    3 kΩ, or 750 Ω. We can use the current divider rule to determine the current flowing through the 1250 Ω plus 6 kΩ branch, and then use Ohm's law to find the open circuit voltage (i.e., the voltage across the 6 kΩ). |       |         |           |

I 6k = I S Rx+R Rx I 6k = 25 mA 750Ω 750Ω+7250Ω  $I _ { 6 k } = 2 . 3 4 3 7 5 \text { m A }$   $E _ { i h } = I _ { 6 k } \times R _ { 6 k }$   $E _ { i h } = 2 . 3 4 3 7 5 \mathrm { ~ m A } \times 6 \mathrm { ~ k ~ } \Omega$   $E _ { i h } = 1 4 . 0 6 2 5 \mathrm { ~ V ~ }$ 

Another approach to determine this value would be to use superposition. This is left as an additional exercise.

Turning our attention to the voltage produced across the 6 volt with 500 Ω sub-circuit, we have a simple series loop with  $E _ { m }$  opposing this  $6$  volt source, leaving  $8 . 0 6 2 5$  volts to produce a clockwise current through  $R _ { m }$  in series with the 500 Ω (a total of 2 kΩ). That current will be 8.0625 V / 2 kΩ, or 4.03125 mA. This will produce a drop across the 500 Ω of 2.015625 volts with a polarity of + to − from top to bottom. This will add to the 6 volt source resulting in a final potential of 8.015625 volts. The results are verified via the simulation technique used previously. The node voltages for both the original and equivalent circuits are shown in Figure 6.27.

---


# PDF Page 187

## 이어모ᄋ 지리리의 비티리시

| Analysis Graphs      |         |
|----------------------|---------|
| File Edit View Tools |         |
| DC operating point   |         |
| DC Operating Point   |         |
| \$ 4                 | 8.01562 |
| §7                   | 8.01562 |

| Figure 6.27                     |
|---------------------------------|
| Results of the simulation using |
| the original and equivalent     |
| circuits.                       |

## 6.5 Norton's Theorem

Norton's theorem is credited to Edward Lawry Norton. In a nutshell, Norton's theorem is the current source version of Thévenin's theorem. That is, a single port DC network can be reduced to a single current source, IN, with parallel internal resistance, RN. Indeed, once you understand one of them, the other is but a minor extension, so we will not need to spend a great deal of time here once the basics are outlined sufficiently.

The process of determining the Norton equivalent current and resistance is very similar to that employed for the Thévenin equivalent. First, the Norton resistance is found the same way as is the Thévenin resistance: replace all sources with their ideal internal resistance and then perform appropriate series and parallel combinations to reduce this to a single resistance value. Consequently, the Norton and Thévenin resistance values are identical,  $R _ { N } \! = \! R _ { t h } .$  Second, instead of finding the open circuit output voltage, we find the short circuit output current. This is the Norton current. Instead of thinking in terms of a voltmeter at the opened load, we think in terms of connecting a shorting ammeter across the load. Either way, we're looking for the maximum value that can be obtained.

Perhaps the most useful thing to remember here is that if we can create a Thévenin equivalent for a network then it must be possible to create a Norton equivalent. Indeed, once a Thévenin equivalent is found, a source conversion can be performed on it to yield the Norton equivalent! The opposite, of course, is also true.

---


# PDF Page 188

## 6.6 Maximum Power Transfer Theorem

Given a simple voltage source with internal resistance, a useful question to ask is “What value of load resistance will yield the maximum amount of power in the load?” While it is not true that maximizing load power is a goal of all circuit designs, it is a goal of a portion of them and thus worth a closer look. Consider the basic circuit depicted in Figure  $6 . 2 8$  with source  $E$  , source internal resistance  $R _ { i }$  and load resistance R.

We would like to describe the load power in terms of the load resistance. To make the job easier, we may normalize the voltage source E to 1 volt and the source resistance  $R _ { i }$  to  $1$  Ohm. By doing this,  $R$  also becomes a normalized value, that is, it no longer represents a simple resistance value but rather represents a ratio in comparison to Ri. In this way the analysis will work for any set of source values. Note that the value of  $E$  will equally scale the power in both  $R _ { i }$  and  $R ,$  so a precise value is not needed, and thus, we may as well chose 1 volt for convenience.

The power in the load can be determined by using  $P R$  where  $I = E / ( R _ { i } + R ) .$  Using our normalized values I = 1 / (1+R) and thus the load power is:

$$P = \left ( \frac { 1 } { 1 + R } \right ) ^ 2 R \quad \text { o r a t e r e x p a n d i n g } , \quad P = \frac { R } { R ^ 2 + 2 R + 1 }$$

We now have an equation that describes the load power in terms of the load resistance. Before we go any further, take a look at what this equation tells you, in general. It is obvious that maximum power will not occur at the extremes. If R = 0 or  $R = \infty$  (i.e., shorted or opened load) the load power is zero. While shorting the load will yield the maximum load current, it will also yield zero load voltage and thus no power. Similarly, opening the load will yield maximum load voltage but it will also yield zero load current, and again, no load power. To find the precise value that produces the maximum load power, the proof can be divided into two major portions. The first involves graphing the function and the second requires differential calculus to solve for a precise value. We shall proceed with the graphing portion which will lead us to the answer. The more rigorous proof of the second method is detailed in Appendix C.

Figure 6.28

## Graphing the Power Function P = R / (R 2+2R+1)

This may be done in parts, looking at the contribution of each term, and then combining to form the final result. First, consider the denominator  $R ^ { 2 } + 2 R + 1 .$  It consists of three segments. The most simple is the horizontal line at +1. The 2R term creates a straight line with slope 2 starting at the origin. The  $R ^ { 2 }$  term creates a simple curve with increasing slope that starts at the origin, crosses the horizontal +1 line at R = 1 and also crosses the 2R line at R = 2. These items are drawn individually and

Defining maximum power transfer.

Ri

---


# PDF Page 189

## then added together as illustrated in Figure 6.29.

| 10.0 |
|------|
| 9.0  |

Figure 6.29 The three terms of the power equation plotted individually and then summed.

Normalized Components and Total R 2+2R+1 0.5 Normalized Load Resistance 1.5

Of course, we must remember that we really want 1 / (  $R ^ { 2 } + 2 R + 1$  and so we plot the reciprocal of the combo as shown in Figure 6.30 (red curve). We also include the numerator term, R. This is shown as a straight line (blue) with a slope of 1. Finally, these two curves are multiplied together to produce the load power equation (black).

2.5 0.25 Figure 6.30 The power equation and components plotted.

Normalized Components 0.5 1/(R2+2R+1) 1.5 Normalized Load Resistance 2 Normalized Load Power 0.05 0 2.5

---


# PDF Page 190

A close examination of the power curve will show that the peak occurs at R = 1. This is easier to see if we plot the completed power curve using a logarithmic horizontal axis and also scale the vertical axis to 100%, as shown in Figure 6.31. The peak is more apparent and the curve is symmetrical in shape rather than lopsided. This reinforces the idea that the ratio of the resistances is what matters.

|                                                    | 10   |  |    |     | Figure 6.31 |
|----------------------------------------------------|------|--|----|-----|-------------|
| The load power curve with logarithmic axis showing |      |  |    |     |             |
| symmetry.                                          |      |  |    |     |             |
| Load Power as a Percentage of Maximum              |      |  |    |     |             |
|                                                    | 0.01 |  | 10 | 100 |             |
| Normalized Load Resistance                         |      |  |    |     |             |

Finally, we can state:

Maximum load power will be achieved when the load resistance is equal to the internal resistance of the driving source.

No other value of load resistance will produce a higher load power. For the circuit of Figure 6.28, this means that  $R$  must equal  $R _ { i }$  As an exercise, we can try substituting a few values around the peak to verify this. For example, given  $E = 1$  V and  $R _ { i } = 1$   $\Omega$ , we calculate P for R = 0.5 Ω, 1 Ω, and 2 Ω:

 $P _ { 0 . 5 } = 0 . 5 / ( 0 . 5 ^ { 2 } + 2 \cdot 0 . 5 + 1 ) = 2 / 9$   $P _ I = 1 / ( 1 ^ 2 + 2 \cdot 1 + 1 ) = 2 / 8 = 1 4$  P2 = 2/(22+2∙2+1) = 2/9

You can also try this with extremely small variations such as  $R = 0 . 9 9 9 9 \, \Omega$  along with  $R = 1 . 0 0 0 1 \ \Omega$  and you will not achieve a value equal to or greater than  $\%$  Watt.

While matching the resistance produces the maximum load power, it does not produce maximum load current or maximum load voltage. In fact, this condition produces a load voltage and a load current that are half of their maximums. Their

---


# PDF Page 191

product, however, is at the maximum. Further, efficiency at maximum load power is only 50% (i.e., only half of all generated power goes to the load with the other half being wasted internally). Values of  $R$  greater than  $R _ { i }$  will achieve higher efficiency but at reduced load power. Sometimes we favor efficiency over maximal load power.

As any linear two point network can be reduced to something like Figure 6.28 by using Thévenin's theorem, combining the two theorems allows us to determine maximum power conditions for any resistor in a complex circuit.

## 6.7 Delta-Y Conversions

Certain component configurations, such as bridged networks, cannot be reduced to a single resistance using basic series-parallel conversion techniques. One method for simplification involves converting sections into more convenient forms. The configurations in question are three-point networks containing three resistors. Due to the manner in which they drawn, they are referred to as delta networks and Y networks17. These configurations are shown in Figures 6.32. In this particular case the delta version is drawn upside down so that its terminal designations match those of the Y configuration.

Figure 6.32

Delta and Y (Δ-Y) networks.

Alternately, if they are slightly redrawn they are known as pi (also called “π”) networks and T (also called “tee”) networks. These configurations are shown in Figure 6.33.

Figure 6.33 Alternate form: Pi and T(π-T) networks.

<span id="page-190-0"></span>

17 In some sources the capital Greek letter delta (Δ) is used instead of spelling out “delta” and the letter Y is spelled out as “wye”. Thus, you may come across discussion of “Δ-Y ”, “Δ-wye” or “delta-wye” networks. It's all the same stuff.

---


# PDF Page 192

It is possible to convert back and forth between delta and Y networks. That is, for every delta network, there exists a Y network such that the resistances seen between the X, Y and Z terminals are identical, and vice versa. Consequently, one configuration can replace another in order to simplify a larger circuit.

## Δ-Y Conversion

A true equivalent circuit would present the same resistance between any two terminals as the original circuit. Consider the unloaded case for the circuits of Figure 6.32 (i.e., just these networks with nothing else connected to them). The equivalent resistances seen between each pair of terminals for the delta and Y respectively are:

 $R _ { X Y } = R _ a \parallel ( R _ b + R _ c ) = R _ d + R _ e$   $R _ { X Z } = R _ b \parallel ( R _ a + R _ c ) = R _ d + R _ f$   $R _ { Z Y } = R _ c \parallel ( R _ b + R _ a ) = R _ e + R _ f$  - - - - (6.1) (6.2) (6.3)

Assuming we have the delta and are looking for the Y equivalent, note that we have three equations with three unknowns  $( R _ { d } , R _ { e }$  and  $R _ { f } )$ . Thus, they can be solved using a term elimination process. If we subtract Equation 6.3 from Equation 6.1 we eliminate the second resistance  $( R _ { e } )$  and arrive at a difference between the first and third unknown resistances  $( R _ { d } - R _ { f } )$ . This quantity can then be added to Equation  $6 . 2$  to eliminate the third resistance  $( R _ { f } ) ,$  leaving just the first unknown resistance  $( R _ { d } )$ .

$$( R _ d + R _ e ) - ( R _ e + R _ f ) = ( R _ d - R _ f ) = R _ a \parallel ( R _ b + R _ c ) - R _ b \parallel ( R _ a + R _ c )
( R _ d + R _ f ) + ( R _ d - R _ f ) = 2 R _ d = 2 ( R _ b \mid ( R _ a + R _ c ) + R _ a \mid ( R _ b + R _ c ) - R _ c \mid ( R _ a + R _ b ) )$$

## Therefore,

$$R _ d = R _ b \parallel ( R _ a + R _ c ) + R _ a \parallel ( R _ b + R _ c ) - R _ c \parallel ( R _ a + R _ b )$$

which, after simplifying, is:

$$R _ d = \frac { R _ s R _ s } { R _ s + R _ s + R _ s }$$

## Similarly, we can show that

(6.4)

| Re = Ra+Rb+Rc Ra Rc | - - - | (6.5) |
|---------------------|-------|-------|
| Rf = R+Rb+R Rb Rc - |       | (6.6) |

Note that if three identical resistors are used, the values of the Y equivalent will all be one-third of that value.

---


# PDF Page 193

## Y-Δ Conversion

For the reverse process of converting Y to delta, start by noting the similarities of the expressions for  $R _ { d } , R _ { e }$  and  $R _ { f }$  If two of these expressions are divided, a single equation for  $R _ { a } , R _ { b }$  or  $R _ { c }$  will result. For example, using Equations  $6 . 4$  and 6.5:

 $R _ a R _ b$   $\frac { R _ d } { R _ d } = - \frac { R _ a + R _ b + R _ c } { R _ B }$  Ra+Rb+Rc Rd = Ra Rb  $\overline { R _ e } = \overline { R _ a R _ c }$   $\frac { R _ d } { \dots } = \frac { R _ b } { \dots }$  R Re Rc

## Therefore,

Rb Rd Rc = Re  $R _ b = \frac { R _ e R _ d } { R _ c }$ 

This process can be repeated for Equations 6.4 and 6.6 to obtain an expression for  $R _ { a }$  The two expressions for  $R _ { a }$  and  $R _ { b }$  can then be substituted into Equation  $6 . 4$  to obtain an expression for  $R _ { c }$  that utilizes only  $R _ { d } , R _ { e }$  and  $R _ { f }$  A similar process is followed for  $R _ { a }$  and  $R _ { b }$  resulting in:

| Ra = Rd Re+ReR f +Rd Rf R f | (.) 67 |
|-----------------------------|--------|
| Rb = Rd Re+Re Rf +Rd Rf -   | (6.8)  |
| Rc = Rd Re+Re Rf +Rd Rf Rd  | (6.9)  |

If three identical resistors are used, the values of the delta equivalent will all be three times that value, the inverse of the situation when converting from delta to Y.

Thus, equations 6.4, 6.5 and 6.6 can be used to convert a delta network into a Y network, and equations 6.7, 6.8 and 6.9 can be used to convert a Y network into a delta network. An example of how this will tame an otherwise incorrigible seriesparallel network is next.

---


# PDF Page 194

| Determine the equivalent of the bridge circuit shown in Figure 6.34.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Figure 6.34 Circuit for Example 6.7. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | a                                    |
| This circuit uses a five resistor bridge which cannot be further simplified using basic series-parallel combinations. As a result, the techniques presented in Chapter 5 will not be sufficient to obtain a solution. A delta-Y conversion is proposed to simplify the circuit 12 V instead. We begin by defining a delta configuration using the top three resistors (shown in blue). When replaced with a Y configuration, we will have resistors in series with the 2 kΩ and 4 kΩ, and a third resistor in series with the source. This new network can solved using basic series-parallel techniques. | 5 k b                                |
| Note that a Y-delta is not as good of a choice. For example, using the 1 kΩ, 2 kΩ and the 5kΩ as a sideways Y, the delta version leaves resistors in parallel with the 3 kΩ and the 4 kΩ, and another in parallel with the source.                                                                                                                                                                                                                                                                                                                                                                        |                                      |
| This is straightforward to solve, but unfortunately, node b disappears in the process.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |                                      |
| We shall use Equations 6.4, 6.5 and 6.6 to perform the delta-Y conversion. The orientation in Figure 6.34 is skewed compared to the reference of Figure 6.32. To make them match, imagine rotating the networks of Figure 6.32 slightly clockwise so that point X is at the very top (matching node a), leaving Y and Z at the bottom (matching c and b, respectively). Given this new orientation, Ra is the 3 kΩ, Rb is the 1 kΩ and Rc is the 5 kΩ.                                                                                                                                                    |                                      |

Rd = Ra+Rb+Rc Ra Rb Rd = 3 kΩ+1 kΩ+5kΩ 3k Ω1 kΩ  $R _ { d } \approx 3 3 3 . 3 3 3 \, \Omega$ 

Figure 6.35 Equivalent for the circuit of Figure 6.34.

Re = 3k Ω+1k Ω+5k Ω 5

$$R _ c = \frac { R _ s R _ s } { R _ s + R _ s + R _ s }
R _ { e } \approx 1 . 6 6 6 6 6 7 \, \mathrm { k } \, \Omega$$

Rf = R+Rb+R Rb Rc Rf = 3 kΩ+1 kΩ+5 kΩ  $R _ { f } \approx 5 5 5 . 5 5 6 \, \Omega$

---


# PDF Page 195

The equivalent network is placed back into the original circuit as shown in Figure 6.35 (red replaces blue). We now have a 333.333 Ω in series with 2.555556 kΩ || 5.666667 kΩ. To determine Vb and Vc the total equivalent resistance can be used to find the source current. From there, a current divider may be employed along with Ohm's law to find the node voltages.

$$R _ { T o t a l } = 3 3 3 . 3 3 3 \, \Omega + 2 . 5 5 5 5 5 6 \, \mathrm { k } \, \Omega \, | \, 5 . 6 6 6 6 6 7 \, \mathrm { k } \, \Omega
R _ { T o u a l } \approx 2 . 0 9 4 6 \, \mathrm { k } \, \Omega$$

I s = RTl E I s ≈ 20946 kΩ 12 V

$$I _ s \approx 5 . 7 2 9 \text { m A }$$

I b = I s Rlft+Riht Rright 5.666667 kΩ I b ≈ 5.729mA 2.555556 k Ω+5.666667 kΩ  $I _ b \approx 3 . 9 4 8 4 \text { m A }$ 

$$V _ b = I _ b \times R$$

$$V _ { b } \approx 3 . 9 4 8 \, \mathrm { m A } \times 2 \, \mathrm { k } \, \Omega
V _ { b } \approx 7 . 8 9 6 8 \, \mathrm { V }$$

By similar process,  $V _ { c }$  is approximately  $7 . 1 2 2 6$  volts.

To verify the results of Example 6.7, we can take the two node voltages, apply them back to the original circuit, and determine whether or not they satisfy KVL or KCL.

For example, examining node  $b ,$  the current flowing through the  $1 ~ \mathrm { k } \Omega$  resistor has to equal the sum of the currents flowing through the 2 kΩ and 5 kΩ resistors, via KCL.

I 1k = Va−V b R I 1k ≈ 12 V−7.8968V 1kΩ  $I _ { 1 \text { k } } \approx 4 . 1 0 3 2 \text { m A }$ 

I 5k = Vb−V R c I 5k ≈ 7.8968 V−7.1226 V 5 kΩ I 5k ≈ 0.1548mA

---


# PDF Page 196

$$I _ { 2 \mathrm { k } } = I _ { 1 \mathrm { k } } - I _ { 5 \mathrm { k } }
I _ { 2 k } \approx 4 . 1 0 3 2 \text { m A } - 0 . 1 5 4 8 \text { m A }
I _ { \mathrm { 2 k } } \approx 3 . 9 4 8 4 \, \mathrm { m A }$$

This result matches the current Ib calculated previously. For completeness sake, the process can be replicated for node c.

## Computer Simulation

For further verification, both the original circuit of Figure 6.34 and the converted circuit of Figure 6.35 are entered into a simulator, as shown in Figure 6.36.

Figure 6.36

|      |      |        |   | 333.333 Ohm |        |
|------|------|--------|---|-------------|--------|
|      |      | Ohm    |   | 1.66667kOhm |        |
| kOhn |      |        |   |             |        |
|      | kOhm | >2kOhm |   |             | >4kOhm |
|      |      |        | 0 |             |        |

Original and converted bridge circuits in simulator.

Both resistive networks are connected to a common power supply. Nodes 2 and 4 correspond to Vb, while nodes 3 and 5 correspond to Vc. The results of a DC operating point simulation are shown in Figure 6.37.

---


# PDF Page 197

|                      | Analysis Graphs | = • 3 | Figure 6.37                                            |
|----------------------|-----------------|-------|--------------------------------------------------------|
| File Edit View Tools |                 |       | Simulation results for original and converted bridges. |

## 이이미허의 지터리의 비이이시디 회이회지 ᄒ 되몽 ) DC operating point

|                    | Operating Point |
|--------------------|-----------------|
| DC Operating Point |                 |
| \$5                | 7.12258         |
| \$ 4               | 7.89677         |
| \$ 2               | 7.89677         |
| \$3                | 7.12258         |

The voltages match each other perfectly, along with the manual calculation. In closing, we see that it is possible to swap delta networks with Y networks, and achieve identical results.

## 6.8 Summary

In this chapter we have examined several new techniques and theorems to assist with the analysis of DC electrical circuits. Beginning with more practical models for voltage and current sources, we added an internal resistance which sets limits on the source's maximum output. For a voltage source, this resistance is in series, its ideal value being a short. For current sources, the resistance is in parallel, its ideal value being an open.

Source conversions allow us to create an equivalent current source for any practical voltage source and vice versa. An equivalent source is one that will create the same voltage across (and current into) whatever the new source is connected to as did the original source. In some cases, this swap allows differing sources to be combined into a single source, simplifying analysis.

The superposition theorem states that, for any multi-source linear bilateral network, the contributions of each source may be determined independent of all other sources, the final result being the summation of the contributions, cognizant of current directions and voltage polarities. Thus, the original circuit of N sources generates N new circuits, one for each source under consideration and with all other sources replaced by their ideal internal resistance.

---


# PDF Page 198

Thévenin's and Norton's theorems allow the simplification of complex linear single port (i.e., two connecting points) networks. The Thévenin equivalent consists of a voltage source with series a resistance while the Norton equivalent consists of a current source with a parallel resistance. These equivalents, when replacing the original sub-circuit, will create the same voltage across the remainder of the circuit with the same current draw. That is, the remainder of the circuit will see no difference between being driven by the original sub-circuit or by either the Thévenin or Norton equivalents.

The maximum power transfer theorem states that for a simple voltage source with an internal resistance driving a single resistor load, the maximum load power will be achieved when the load resistance equals the internal resistance. At this point, efficiency will be 50%. If the load resistance is higher than the internal resistance, the load power will not be as great, however, the system efficiency will increase.

Delta-Y conversions allow the generation of equivalent “three connection point” resistor networks. Resistor networks with three elements in the shape of a triangle or delta (with one connection point at each corner) can be converted into a three element network in the shape of a Y or T, or vice versa. The two versions will behave identically to the remainder of the circuit. This allows the simplification of some circuits and eases analysis.

## Review Questions

1. Define the term linear bilateral network.  
2. What are the ideal internal resistances of voltage sources and current sources?  
3. Outline the process of converting a voltage source into a current source, and vice versa.  
4. In general, describe the process of using superposition to analyze a multisource circuit.  
5. What do Thévenin's and Norton's theorems state? How are they related?  
6. What does the maximum power transfer theorem state? How might it be used with Thévenin's or Norton's theorems?  
7. What are delta and Y configurations? How are they related?

---


# PDF Page 199

## 6.9 Exercises

## Analysis

1. For the circuit shown in Figure 6.38, determine the equivalent current source. 4.7 k

Figure 6.38

2. Given the circuit shown in Figure 6.39, determine the equivalent current source. 560 Figure 6.39

3. Determine the equivalent current source for the circuit shown in Figure 6.40.

3.9 k Figure 6.40

4. For the circuit shown in Figure 6.41, determine the equivalent current source.

330

Figure 6.41

---


# PDF Page 200

5. For the circuit shown in Figure 6.42, determine the equivalent voltage source.

Figure 6.42

6. Given the circuit shown in Figure 6.43, determine the equivalent voltage source.

k Figure 6.43

7. Determine the equivalent voltage source for the circuit shown in Figure 6.44.

Figure 6.44

8. For the circuit shown in Figure 6.45, determine the equivalent voltage source.

2 ma D 3 08 Figure 6.45

---


# PDF Page 201

9. Given the circuit shown in Figure 6.46, determine the equivalent voltage source.

Figure 6.46

10. Using source conversion, find  $V _ { b }$  for the circuit shown in Figure 6.47.

Figure 6.47

11. Using source conversion, find the current through the 3 kΩ resistor in the circuit of Figure 6.48.

Figure 6.48

## ma

12. Using source conversion, find  $V _ { b }$  for the circuit shown in Figure 6.49.

Figure 6.49

---


# PDF Page 202

13. Using source conversion, find  $V _ { a }$  for the circuit shown in Figure 6.50.

30 k b Figure 6.50

14. Using source conversion, find  $V _ b$  for the circuit shown in Figure 6.51.

Figure 6.51

15. Using superposition, determine  $V _ { b }$  for the circuit shown in Figure 6.47.  
16. Using superposition, find the current through the 3 kΩ resistor for the circuit of Figure 6.47.  
17. Using superposition, find the current through the 3 kΩ resistor for the circuit of Figure 6.48.  
18. Using superposition, determine  $V _ { a b }$  for the circuit shown in Figure 6.48.  
19. Using superposition, determine  $V _ { b }$  for the circuit shown in Figure 6.49.  
20. Using superposition, find the current through the 4 kΩ resistor for the circuit of Figure 6.49.  
21. Using superposition, find the current through the 30 kΩ resistor for the circuit of Figure 6.50.  
22. Using superposition, determine  $V _ { a }$  for the circuit shown in Figure 6.50.  
23. Using superposition, determine  $V _ { b a }$  for the circuit shown in Figure 6.51.  
24. Using superposition, find the current through the 10 kΩ resistor for the circuit of Figure 6.51.

---


# PDF Page 203

25. Using superposition, find the current through the 1.5 kΩ resistor for the circuit of Figure 6.52.

Figure 6.52

26. Using superposition, determine  $V _ { a b }$  for the circuit shown in Figure 6.52.  
27. Using superposition, determine  $V _ b$  for the circuit shown in Figure 6.53.

Figure 6.53

28. Using superposition, find the current through the 200 Ω resistor for the circuit of Figure 6.53.  
29. Using superposition, find the current through the 4 kΩ resistor for the circuit of Figure 6.54.

2k

Figure 6.54

30. Using superposition, determine  $V _ { b }$  for the circuit shown in Figure 6.54.  
31. Is it possible to determine  $V _ { b }$  in Figure  $6 . 5 4$  by using source conversions instead of superposition? Why/why not?

---


# PDF Page 204

32. Using superposition, determine  $V _ { b c }$  for the circuit shown in Figure 6.55.

Figure 6.55

O V

33. Using superposition, find the current through the 10 kΩ resistor for the circuit of Figure 6.55.  
34. Using superposition, find the currents through the 100 Ω and 700 Ω resistors for the circuit shown in Figure 6.56.

15 Figure 6.56

35. Using superposition, determine  $V _ { b d }$  for the circuit shown in Figure 6.56.  
36. Is it possible to determine  $V _ { b d }$  in Figure  $6 . 5 6$  by using source conversions instead of superposition? Why/why not?  
37. Using superposition, determine  $V _ { a d }$  for the circuit shown in Figure 6.57.

7.5 k k Figure 6.57

20 V

3 k 30 V

---


# PDF Page 205

38. Using superposition, find the current through the 20 kΩ resistor for the circuit shown in Figure 6.57.  
39. Using superposition, find the current through the 12 kΩ resistor for the circuit shown in Figure 6.58.

9 k Figure 6.58

40. Using superposition, determine  $V _ b$  for the circuit shown in Figure 6.58.  
41. Using superposition, determine  $V _ b$  for the circuit shown in Figure 6.59.

200 b Figure 6.59

## 12 m

42. Using superposition, find the current through the 100 Ω resistor for the circuit of Figure 6.59.  
43. Using superposition, find the current through the 5 kΩ resistor for the circuit of Figure 6.60.

Figure 6.60

## 2 ma

44. Using superposition, determine  $V _ c$  for the circuit shown in Figure 6.60.

---


# PDF Page 206

45. Given the circuit shown in Figure 6.61, determine the Thévenin equivalent circuit that is driving the 4 kΩ resistor.

2 k 5 k Figure 6.61

46. Given the circuit shown in Figure 6.61, determine the Norton equivalent circuit driving the 4 kΩ resistor.  
47. Given the circuit shown in Figure 6.61, determine the Norton equivalent circuit driving the 12 kΩ resistor.

Figure 6.62

48. Determine the Thévenin equivalent circuit driving the 12 kΩ resistor for the circuit shown in Figure 6.62.  
49. Given the circuit shown in Figure 6.63, determine the Thévenin equivalent circuit that is driving the 20 kΩ resistor.

Figure 6.63

20 k

50. For the circuit shown in Figure 6.63, determine the Norton equivalent circuit driving the 4 kΩ resistor.

---


# PDF Page 207

51. Given the circuit shown in Figure 6.64, determine the Norton equivalent circuit driving the 40 Ω resistor.

Figure 6.64

52. Determine the Thévenin equivalent circuit driving the 10 Ω resistor for the circuit shown in Figure 6.64.  
53. Given the circuit shown in Figure 6.65, determine the Norton equivalent circuit driving the 12 kΩ resistor.

Figure 6.65

54. Given the circuit of Figure 6.61, determine the power in the 4 kΩ resistor. If this resistor can be replaced with any other value, is it possible to achieve a higher power? Why/why not?  
55. Given the circuit of Figure 6.62, determine the power in the 12 kΩ resistor. If this resistor can be replaced with any other value, is it possible to achieve a higher power? Why/why not?  
56. Given the circuit of Figure 6.64, determine the power in the 40 Ω resistor. If this resistor can be replaced with any other value, is it possible to achieve a higher power? Why/why not?  
57. Given the circuit of Figure 6.65, determine the power in the 6 kΩ resistor. If this resistor can be replaced with any other value, is it possible to achieve a higher power? Why/why not?

---


# PDF Page 208

## Design

58. Consider the 4 kΩ resistor to be the load in Figure 6.61. Determine a new value for the load in order to achieve maximum load power. Also determine the maximum load power.  
59. Consider the 12 kΩ resistor to be the load in Figure 6.62. Determine a new value for the load in order to achieve maximum load power. Also determine the maximum load power.  
60. Consider the 40 Ω resistor to be the load in Figure 6.64. Determine a new value for the load in order to achieve maximum load power. Also determine the maximum load power.  
61. Consider the 6 kΩ resistor to be the load in Figure 6.65. Determine a new value for the load in order to achieve maximum load power. Also determine the maximum load power.  
62. Redesign the circuit of Figure 6.52 so that it uses only current sources and produces the same component currents and voltages as the original circuit.  
63. Redesign the circuit of Figure 6.54 so that it uses only current sources and produces the same component currents and voltages as the original circuit.  
64. Redesign the circuit of Figure 6.58 so that it uses only voltage sources and produces the same component currents and voltages as the original circuit.  
65. Redesign the circuit of Figure 6.60 so that it uses only voltage sources and produces the same component currents and voltages as the original circuit.  
66. Convert the delta network of Figure 6.66 into a Y network.

Figure 6.66

---


# PDF Page 209

67. Convert the pi network of Figure 6.67 into a T network.

k Figure 6.67

68. Convert the Y network of Figure 6.68 into a delta network.

X Figure 6.68

69. Convert the T network of Figure 6.69 into a pi network.

| M     |     | Figure 6.69 |
|-------|-----|-------------|
| 50    | 600 |             |
| 200 < |     |             |

---


# PDF Page 210

## Challenge

70. Redesign the circuit of Figure 6.70 so that it uses only current sources and produces the same node voltages as the original circuit.

30 V

Figure 6.70

9 k 10 k d

71. Using any combination of techniques, find the current through the 9 kΩ resistor for the circuit of Figure 6.70.  
72. Using any combination of techniques, determine  $V _ { b c }$  for the circuit shown in Figure 6.70.  
73. Is it possible to determine  $V _ { b c }$  in Figure  $6 . 7 0$  by using just source conversions? Why/why not?  
74. Using superposition, find the current through the 25 Ω resistor for the circuit of Figure 6.71.

25 Figure 6.71

|          |    | 5 mA     |      |
|----------|----|----------|------|
|          |    | 100      |      |
| 15 m ( ) | 50 | 8 mA (4) | 2 40 |

---


# PDF Page 211

75. Using superposition, find  $V _ { a b }$  in the circuit of Figure 6.71.  
76. Redesign the circuit of Figure 6.71 using only voltage sources so that it achieves the same node voltages as the original.

|    | 40     |     | Figure 6.72 |
|----|--------|-----|-------------|
| 10 | 300 mA | 250 |             |

## 20 mA

77. Is it possible to determine  $V _ { b c }$  in Figure  $6 . 7 2$  by using just source conversions or just superposition? Why/why not?  
78. Using any combination of techniques, find the current through the 100 Ω resistor for the circuit shown in Figure 6.72.  
79. Redesign the circuit of Figure 6.72 so that it uses only voltage sources and produces the same node voltages as the original circuit.  
80. Determine the Thévenin and Norton equivalents driving the 40 Ω resistor for the circuit shown in Figure 6.53.  
81. Determine the Thévenin and Norton equivalents driving the 12 kΩ resistor for the circuit shown in Figure 6.54.  
82. Given the circuit of Figure 6.63, determine if the 4 kΩ resistor is the optimal value to achieve maximum power dissipation in that resistor. If it is not, determine the value that will produce maximum power in the resistor along with the resulting power.  
83. For the circuit of Figure 6.73, determine an equivalent circuit using just a single voltage source.

Figure 6.73

---


# PDF Page 212

## Simulation

84. Using DC bias simulations, compare the original circuit of problem 1 to its converted equivalent. Do this by connecting a resistor to the output terminals, trying several different resistance values and checking to see if the two circuits always produce the same voltage across this resistor.  
85. Using DC bias simulations, compare the original circuit of problem 5 to its converted equivalent. Do this by connecting a resistor to the output terminals, trying several different resistance values and checking to see if the two circuits always produce the same voltage across this resistor.  
86. Perform a DC bias simulation on the circuit of problem 11 to verify the node voltages.  
87. Perform a DC bias simulation on the circuit of problem 13 to verify the node voltages.  
88. Perform a DC bias simulation on the circuit of problem 19 to verify the node voltages.  
89. Perform a DC bias simulation on the circuit of problem 21 to verify the resistor current.  
90. Create DC bias simulations of the original and equivalent circuits generated in problem 45 to determine if the equivalent circuit is truly equivalent. Do this by substituting several different values for the 4 kΩ resistor in both circuits to see if the same load voltage is obtained for both circuits.  
91. Create DC bias simulations of the original and equivalent circuits generated in problem 49 to determine if the equivalent circuit is truly equivalent. Do this by substituting several different values for the 20 kΩ resistor in both circuits to see if the same load voltage is obtained for both circuits.  
92. Create DC bias simulations of the original and equivalent circuits generated in problem 53 to determine if the equivalent circuit is truly equivalent. Do this by substituting several different values for the 12 kΩ resistor in both circuits to see if the same load voltage is obtained for both circuits.  
93. Perform a DC bias simulation on the circuit of problem 63 to verify that the node voltages of the new design match those of the original.  
94. Perform a DC bias simulation on the circuit of problem 65 to verify that the node voltages of the new design match those of the original.  
95. Using either Monte Carlo simulation or multiple DC bias simulations, verify that the resistance calculated in problem 55 achieves maximum power. Do this by trying several resistor values near the calculated value, and determining the power for each based on the squared load voltages.

---


# PDF Page 213

96. Using either Monte Carlo simulation or multiple DC bias simulations, verify that the resistance calculated in problem 56 achieves maximum power. Do this by trying several resistor values near the calculated value, and determining the power for each based on the squared load voltages.

This XKCD comic is too large to fit on this page. Just go to this link instead:

https://xkcd.com/1732/

---


# PDF Page 214

## 7 Nodal & Mesh Analysis, Dependent Sources

## 7.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Utilize nodal analysis techniques to solve for voltages in multi-source series-parallel networks.  
• Utilize mesh analysis techniques to solve for currents in multi-source series-parallel networks.  
• Analyze networks using dependent voltage and current sources.

## 7.1 Introduction

This chapter presents the culmination of the analysis of DC circuits that employ resistors along with any number of voltage and/or current sources. Here we shall focus on nodal analysis and mesh analysis. Both nodal analysis and mesh analysis generate a system of simultaneous linear equations that are used to solve the circuit for various voltages or currents. There are several methods that can be used to solve the simultaneous equations including substitution, Gauss-Jordan elimination and expansion by minors. These methods are reviewed in Appendix B and are not covered in this chapter. Instead, to keep clutter to a minimum and focus on the circuit analysis aspects, the explanations and examples will simply detail the process of examining the circuit and applying basic circuit laws to create the system of equations. From there, the specific technique used to solve these simultaneous equations is up to you based on your personal preferences.

It is particularly efficient to obtain a more advanced scientific calculator that can solve these equations directly rather than plowing through the solution manually. By doing so, you can spend your precious time mastering the process of circuit analysis and creating the equations. Manual solution techniques, though not necessarily difficult, can be tedious, time consuming and error prone. If you plan on continuing your study into AC electrical circuits, you should consider obtaining a calculator that can solve simultaneous equations with complex coefficients. Such calculators can be expensive when purchased new, such as the Texas Instruments TI-89 and Nspire models. On the used market, perfectly satisfactory older models such as the TI-85 and TI-86 can be found at considerable discount. Another model to consider is the Casio FX-9750GII, although it is not quite as powerful as some of the other units mentioned.

Along with nodal and mesh, we shall also introduce the concept of dependent sources. These are current and voltage sources whose value is not fixed to some particular value, but rather is dependent on some other current or voltage in the circuit. What makes this interesting is that this controlling current or voltage may itself be affected by the value produced by the dependent source. Dependent sources are often used to model the behavior of active electronic devices such as bipolar and field effect transistors.

---


# PDF Page 215

## 7.2 Nodal Analysis

Nodal analysis is a technique that can be applied to virtually any circuit. In general use, it might be considered a universal solution technique as there are no practical circuit configurations that it cannot handle. Nodal analysis relies on the application of Kirchhoff's current law to create a series of node equations that can be solved for node voltages. These equations are based on Ohm's law and will be of the form  $I = V / R ,$  or more generally,  $I = ( I / R _ { \mathcal { Y } } \cdot V _ { 4 } + ( I / R _ { \mathcal { Y } } \cdot V _ { B } . . .$  Once the node voltages are obtained, finding any branch currents or component powers becomes an almost trivial exercise. We will examine two variations; a general version that can be used with both voltage and current sources, and a second somewhat quicker version that can be used with circuits only driven by current sources.

## General Method

Consider the circuit shown in Figure 7.1. We begin by labeling connection nodes and assigning current directions. We are particularly interested in current junctions, that is, places where currents can combine or split. These are also known as summing nodes and are circled in green on the figure. The current directions are chosen arbitrarily and may be the opposite of reality. This is not a problem. If we assign directions that are wrong, the resulting directions will ultimately show up reversed but the computed node voltages will be just fine.

One node is chosen as the reference. This is the point to which all other node voltages will be measured against. Typically, the reference node is ground, although it does not have to be.

Figure 7.1

Basic dual voltage source circuit with currents and nodes defined.

We now write a current summation equation for each summing node, except for the reference node. In this circuit there is only one node where currents combine (other than ground) and that's node b. Points a and c are places where components connect, but they are not summing nodes, so we can ignore them for now. Using KCL on node b we can say:

$$I _ I + I _ 2 = I _ 3$$

---


# PDF Page 216

Next, we describe these currents in terms of the node voltages and associated components via Ohm’s law. For example,  $I _ { 3 }$  is the node  $b$  voltage divided by  $R _ { 3 }$  while  $I _ { l }$  is the voltage across  $R _ { l }$  divided by  $R _ { l } .$  This voltage is  $V _ { a } - V _ { b } .$  Therefore,

## V a −Vb R + V c −V b R = R Vb

Noting that  $V _ { a } = E _ { l }$  and  $V _ { c } = E _ { 2 }$  , with a little algebra this can be reduced to a series of products of conductances and voltages:

$$\left ( \frac { 1 } { R _ 1 } \right ) E _ 1 + \left ( \frac { 1 } { R _ 2 } \right ) E _ 2 = \left ( \frac { 1 } { R _ 1 } + \frac { 1 } { R _ 2 } + \frac { 1 } { R _ 2 } + \frac { 1 } { R _ 2 } \right ) V _ B$$

All quantities are known except for  $V _ { b }$  and thus it is easily found with a little more algebra. As we shall see, this conductance-voltage product format turns out to be a convenient way of writing these equations. Also, note that the first two terms on the left reduce to fixed current values. If there had been more nodes, there would have been more equations, one for each node.

Figure 7.2 Basic dual current source circuit.

For current sources, a more direct approach is possible. Consider the circuit of Figure 7.2. We start as before, identifying nodes and labeling currents. This is shown in Figure 7.3. We then write current summation equations at each node (except for ground). We consider currents entering a node as positive, and exiting as negative.

Figure 7.3

Basic dual current source circuit with currents and nodes defined.

Node  $a$ :  $\ I _ { l } = I _ { 3 } + I _ { 4 }$  Node  $b : \ \ I _ { 3 } = I _ { 2 } + I _ { 5 } ,$  and rearranging in terms of the fixed source, Node  $b$ :  $- I _ 2 = - I _ 3 + I _ 5$

---


# PDF Page 217

The currents are then described by their Ohm's law equivalents:

Node  $a : \quad I _ 1 = \frac { V _ 2 - V _ b } { R _ 1 } + \frac { V _ 2 } { R _ 1 }$  Node  $b : - I _ 2 = - \frac { V _ 2 - V _ k } { R _ 2 } + \frac { V _ 2 } { R _ 2 }$ 

## Expanding and collecting terms yields:

Node  $\alpha : = \left ( \frac { 1 } { R _ 1 } + \frac { 1 } { R _ 2 } \right ) r _ { \alpha } - \left ( \frac { 1 } { R _ 2 } \right ) V _ { \beta _ 2 }$  Node  $b : - I _ 2 = - \left ( \frac { 1 } { R _ 3 } \right ) V _ { \sigma _ a } + \left ( \frac { 1 } { R _ 3 } + \frac { 1 } { R _ 2 } \right ) V _ { o b }$ 

As the resistor values and currents are known, simultaneous equation solution techniques may be used to solve for the node voltages. Once again, there will be as many equations as node voltages. It is very important that the terms “line up” when the final system of equations is written out. That is, there should be a column for the  $V _ { a }$  terms, a column for the  $V _ { b }$  terms, and so on. They should not be written out in random order. This format will make it much it easier to enter the coefficients into a calculator or solve manually.

## Example 7.1

Determine  $V _ { b }$  in the circuit of Figure 7.4.

This circuit has two current summing nodes, ground and node b. Let us assume that the currents from the two sources flow into node b and the exiting current flows down through the 5 kΩ resistor. It will be convenient if we find the conductance equivalents of the resistors before continuing. Taking the reciprocals we find: 1 kΩ = 1 mS, 4  $\mathrm { k } \Omega = 0 . 2 5 0$  mS, and 5  $\mathrm { k \Omega } = 0 . 2$  mS. Through KCL we can say:

$$I _ { I k } + I _ { f k } = I _ { 5 k }$$

Replacing these currents with their Ohm's law equivalents yields,

| Figure 7.4               |         |     |     |
|--------------------------|---------|-----|-----|
| Circuit for Example 7.1. |         |     |     |
|                          | 1 k b M |     | 4 k |
|                          |         |     |     |
| 15 V                     |         | k S |     |

$$\frac { 1 5 V - V _ b } { 1 8 0 } + \frac { 6 V - V _ b } { 4 8 8 0 } = \frac { V _ b } { 5 8 8 0 }$$

collecting terms,

$$1 5 \text { m A } + 1 . 5 \text { m A } = \left ( \frac { 1 } { 1 \text { k S } \Omega } + \frac { 1 } { 4 \text { k S } \Omega } + \frac { 1 } { 5 \text { k } \Omega } \right ) V _ b$$

---


# PDF Page 218

16.5 mA Vb = 1mS +0.25mS +0.2mS  $V _ { b } = 1 1 . 3 7 9 \, \mathrm { v o l t s }$ 

As Vb is higher than the 6 volt source, our assumed current direction for the 4 kΩ resistor was incorrect; we assumed right to left but it is in fact left to right, flowing from 11.379 volts to 6 volts. As you can see, this did not present a problem.

For comparison sake, this circuit was solved in Chapter 6 using source conversions and also using superposition.

## Inspection Method

The system of equations can be obtained directly through inspection if the circuit contains no voltage sources. For the node under inspection, sum all of the current sources connected to it to obtain the current constant. The conductance term for that node will be the sum of all of the conductances connected to that node. For the other node conductances, determine the conductances between the node under inspection and these other nodes. These terms will all be negative. As a crosscheck, the set of equations produced must exhibit diagonal symmetry, that is, if a diagonal is drawn from the upper left to the lower right through the conductance-voltage pairs, then the coefficients found above the diagonal will have to match those found below the diagonal as we move perpendicular from the diagonal. This is illustrated in Figure 7.5. Diagonal symmetry can be seen in Example 7.1 by noting the matching “−1/R3” coefficients in the final pair of equations. As an example of the inspection method, focusing on node a in Figure 7.2, we find the fixed current source  $I _ { l }$  feeding it (entering, therefore positive). The conductances directly connected to node  $a$  are  $1 / R _ { l }$  and  $1 / R _ { 3 } ,$  yielding the coefficient for  $V _ { a }$  The only conductance common between nodes  $a$  and  $b$  is  $1 / R _ { 3 } ,$  yielding the  $V _ { b }$  coefficient.

The inspection method is summarized as follows:

1. Verify that the circuit uses only current sources with resistors and no voltage sources. If voltage sources exist, they must be converted to current sources before proceeding.  
2. Find all of the current summing nodes and number them. Also decide on the reference node (usually ground).  
3. To generate an equation, locate the first node. This is the node of interest and the next few steps will be associated with it.

Figure 7.5

Diagonal symmetry.

1 V a -2 Vb -6 Vc -9 Vd -2 Va 5 V b -4 Vc -7 Vd -6 Va -4 Vb 8 V c 0 V d -9 Va -7 Vb 0 V c 3 V d

---


# PDF Page 219

4. Sum the current sources feeding the node of interest. Entering is deemed positive while exiting is deemed negative. The sum is placed on one side of the equals sign.  
5. Next, find all of the resistors connected to the node of interest and write them as a sum of conductances on the other side of the equals sign, the group being multiplied by this node's voltage (e.g., V1).  
6. Now find all of the resistors that are connected to the node of interest and to other nodes (except the ground reference). For each of these other nodes, multiply the sum of the conductances between the node of interest and this other node by this other node's voltage, and then subtract that product from the equation built so far. Once all other nodes are considered, this equation is finished.  
7. Find the next node and treat this as the new node of interest.  
8. Repeat steps 4 through 7 until all nodes have been treated as the node of interest. Each iteration creates a new equation. There will be as many equations as there are nodes, less the reference node. Check for diagonal symmetry and solve.

The inspection method is best observed in action; as in the following example.

Example 7.2

| Determine Va and Vb in the circuit of Figure 7.6. Also determine the current flowing through the 100 Ω resistor.                                                                                                                                         |     | Figure 7.6 Circuit for Example 7.2. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|-------------------------------------|
| This circuit has three current summing nodes; ground, node a and node b. Also, it uses only current sources and no voltage sources. Therefore, we are able to use the inspection method to obtain the system of equations (in this case, two equations). |     | 800 mA 100                          |
| We begin by focusing on node a, our first node of interest. We will build the first expression piece by piece. First we find the current sources feeding this node:                                                                                      |     | 50 10 <                             |
| 800mA − 2A =                                                                                                                                                                                                                                             | 2 A | 300 mA                              |
| Next, we find all of the resistors connected to node a and write them as conductances, the group being multiplied by node voltage a: 800mA − 2A =( 10 1 Ω + 50 1 Ω + 100Ω) 1 Va                                                                          |     |                                     |
| Now find all of the resistors that are connected to this node and to the other nodes. Multiply those resistors (expressed as conductances) by the other associated node voltages and subtract the products from the expression built                     |     |                                     |

---


# PDF Page 220

so far. Repeat for all remaining nodes except the ground reference. In this example there is only one other node, node b, and thus only one iteration.

800mA −2 A = ( 10Ω 1 + 50Ω 1 + 100Ω) 1 Va −( 50Ω 1 + 100 Ω) 1 V b

Finally, simplify the constants and coefficients, and the first expression is complete:

$$- 1 . 2 \text { A } = 1 3 0 \text { m S } V _ a - 3 0 \text { m S } V _ b$$

Now we repeat the entire process for the next equation. Node b is our new node of interest. The fixed current sources are:

−800mA −300 mA = ...

Next, we find all of the resistors connected to node b and write them as conductances, the group being multiplied by node voltage b:

$$- 8 0 0 \text { m A } - 3 0 0 \text { m A } = \left ( \frac { 1 } { 2 5 \Omega } + \frac { 1 } { 5 0 \Omega } + \frac { 1 } { 1 0 0 \Omega } \right ) V _ b \dots$$

Now we find all of the resistors that are connected to this node and to the other nodes. Multiply those resistors (expressed as conductances) by these other node voltages and subtract those products from the expression built so far. Make sure the terms align vertically based on the node voltages.

$$- 8 0 0 \text { m A } - 3 0 0 \text { m A } = - \left ( \frac { 1 } { 5 0 \Omega } + \frac { 1 } { 1 0 0 \Omega } \right ) V _ a + \left ( \frac { 1 } { 2 5 \Omega } + \frac { 1 } { 5 0 \Omega } + \frac { 1 } { 1 0 0 \Omega } \right ) V _ b$$

Finally, simplify the constants and coefficients, and this expression is complete:

$$- 1 . 1 \text { A } = - 3 0 \text { m S } V _ a + 7 0 \text { m S } V _ b$$

We now have two equations with two unknowns. Let's check for diagonal symmetry:

$$- 1 . 2$ A = 130 mS $V _ { a } - 3 0 \, \mathrm { m S } \, V _ { b }
- 1 . 1 \text { A } = - 3 0 \text { m S } V _ a + 7 0 \text { m S } V _ b$$

The perpendicular coefficient is −30 mS on each side. We can now solve the system. The results are  $V _ { a } = - 1 4 . 2 7$  volts and  $V _ { b } = - 2 1 . 8 3$  volts. The current flowing through the 100 resistor is (−14.27 V − (−21.83 V))/100 Ω, or approximately 75.6 mA flowing left to right.

---


# PDF Page 221

Let's verify that these values are correct. We can perform a KCL summation at node a and see if it balances. We already know that 2 amps and 75.6 milliamps exit while 800 milliamps enters. We only need to find the currents through the 10 Ω and 50 Ω resistors. First, notice that the 50 Ω sees the same voltage as the 100 Ω resistor. As it is half the resistance, it must produce twice the current, or 151.2 milliamps exiting. The current through the 10 Ω is found via Ohm's law, or −14.27 V/10 Ω, which is 1.427 amps entering.

Entering: 0.8 A + 1.427 A = 2.227 A

Exiting: 2 A + 0.0756 A + 0.1512 A ≈ 2.227 A

KCL is satisfied. To complete the verification we perform the same summation on node b. This is left as an exercise.

## Example 7.3

Write the node equations for the circuit of Figure 7.7.

Figure 7.7

Circuit for Example 7.3.

This circuit has four current summing nodes; ground and nodes a, b, and c. Also, it uses only current sources and no voltage sources. Therefore, we are able to use the inspection method to obtain the system of equations (three equations). 1.5 m

As we have already seen, we will wind up with conductance values in the final equations. We can save some work later by finding the conductance value of each resistor right now. The result is shown in Figure 7.8.

We begin by focusing on node a, our first node of interest. We will build the first expression piece by piece. First we find the current sources feeding this node. That's just the 1.5 A source, entering is positive.

## 1.5A = ...

Next, we find all of the conductances connected to node a and multiply by node voltage a:

$$1 . 5 \text { A } = ( 0 . 2 \text { S } + 0 . 2 5 \text { S } ) V _ a \text { . . . }$$

Figure 7.8

Find all of the conductances that are connected to this node and to the other nodes. Multiply those conductances by the other associated node voltages and subtract those products from the expression built so far. Repeat for all remaining nodes except the ground reference.

Circuit of Figure 7.7 shown with conductances instead of resistances.

|       | V    |     |
|-------|------|-----|
| 1.5 A | 0.25 | 0.5 |
|       | 50 m | 0.1 |

---


# PDF Page 222

$$1 . 5 \, \mathrm { A } = ( 0 . 2 \, \mathrm { S } \, + 0 . 2 5 \, \mathrm { S } ) \, V _ { \, a } - ( 0 . 2 5 \, \mathrm { S } ) \, V _ { \, b } - ( 0 \, ) V _ { \, c }$$

Finally, simplify the constants and coefficients, and the first expression is complete:

$$1 . 5 \text { A } = 0 . 4 5 \text { S } V _ a - 0 . 2 5 \text { S } V _ b - 0 V _ c$$

We leave the zero term in just for alignment. Now we repeat the entire process for the next equation. The node of interest is now node b. Here is the result:

$$0 = - 0 . 2 5 \text { S } V _ a + 0 . 8 \text { S } V _ b - 0 . 5 V _ c$$

And finally for node c we have:

$$1 \text { A } = 0 V _ a - 0 . 5 \text { S } V _ b + 0 . 6 V _ c$$

Our three equations are (with some padding to see the columns better):

$$1 . 5 \, \mathrm { A } = \quad 0 . 4 5 \, \mathrm { S } \, V _ { \, a } \, - 0 . 2 5 \, \mathrm { S } \, V _ { \, b } - 0 \, V _ { \, c }
0 = - 0 . 2 5 \text { S } V _ a + 0 . 8 \text { S } V _ b - 0 . 5 V _ c
1 \text { A } = - 0 V _ a - 0 . 5 \text { S } V _ b + 0 . 6 V _ c$$

Check for diagonal symmetry: we have pairs of −0.25, 0, and −0.5 straddling the diagonal.

Now the system of equations can be solved for the three node voltages and verified using KCL summations at each node. This is left as an exercise.

## Converting Sources and Other Simplifications

Given circuits with voltage sources, it may be easier to convert them to current sources and then apply the inspection technique rather than using the general approach outlined initially. There is one trap to watch out for when using source conversions: the voltage across or current through a converted component will most likely not be the same as the voltage or current in the original circuit. This is because the location of the converted component will have changed. For example, the circuit in Figure 7.9 could be solved using nodal analysis by converting the voltage source and the associated resistance into a current source. That is,  $E / R _ { l }$  would be converted into a source  $I _ { 3 }$  with a parallel resistor  $R _ { l }$ . This is shown in Figure 7.10.

Figure 7.9

Circuit with both current and

voltage sources.

I R1 M R3 R5 R4

---


# PDF Page 223

Here is the trap: in the converted circuit, although  $R _ { l }$  still connects to node  $a ,$  the other end no longer connects to the voltage source. Rather, the right side now connects to node  $c .$  Therefore, the voltage drop across  $R _ { I }$  in the converted circuit is not likely to equal the voltage drop seen across  $R _ { I }$  in the original circuit (the only way they would be equal is if E was 0 volts). In the converted circuit, nodes a and c have not changed from the original, so the original voltage across  $R _ { l }$  can be determined via  $V _ { a } , \, V _ { c }$  and  $E$  in the original circuit.

If a circuit uses voltage sources exclusively, or even a very large proportion of voltage sources, an alternate technique called mesh analysis may be a better choice than using numerous conversions. Mesh analysis will be detailed later in this chapter.

A final item to consider is to simplify resistor networks in order to reduce the number of nodes. Fewer nodes means fewer equations and a quicker solution. For example, a portion of a network might consist of two parallel resistors which are in series with a third resistor. Ordinarily, the common junction of these three resistors would constitute a current summing node and an equation would need to be derived for it. It may be easier to simply replace the trio with a single resistor that equals the series-parallel combination value. This would remove the node and simplify creating the system of equations, but not alter the remainder of the circuit.

## Supernode

On occasion you may come across a circuit like the one shown in Figure 7.11 that has a voltage source without a series resistance associated with it. Without that resistance, it becomes impossible to create an expression for the current passing through the source using the general method, and impossible to convert the voltage source into a current source in order to use the inspection method. One possible way out of this quandary is to simply add a very small resistor in series with it so that a source conversion is possible. The resistor in question would have to be much smaller than any surrounding resistors in order to have minimal impact on the results. A reduction by two orders of magnitude would generally yield a variation smaller than that produced by resistor tolerances in all but high precision circuits. The other way out is to use a supernode.

A supernode is, in effect, the combination of two nodes. It relies on a simple observation. If we examine the circuit of Figure 7.11, the path of the voltage source produces identical currents flowing into and out of nodes a and b. As a consequence, if we treat the two nodes as one big node, then when we write a KCL summation, these two terms will cancel. To see just how this works, refer to Figure 7.12.

Figure 7.10 Circuit converted to current sources only.

R1

R3 R5

Figure 7.11 Circuit for supernode analysis.

a

Ix (

|    | E |       |
|----|---|-------|
| R2 |   |       |
| R1 |   | 1 (4) |

---


# PDF Page 224

In this version we have replaced the voltage source with its ideal internal resistance, a short. We have also labeled the two nodes of interest, a and b, and labeled the currents, drawn with convenient directions.

11

Figure 7.12 Circuit modified for supernode analysis.

Due to the shorted voltage source, nodes a and b are now the same node. Consider the currents entering and exiting this combined or “super” node. On the left side (formerly node  $a )$  we see a constant current  $I _ { x }$  entering while  $I _ { l } , I _ { 2 }$  and  $I _ { 3 }$  are exiting. On the right side (formerly node  $b )$  we see  $I _ { y }$  exiting along with  $I _ { 4 } ,$  and entering we see  $I _ { l }$  and  $I _ { 2 }$ . Now let’s set up the entering currents on the left side of the equals sign with the exiting currents on the right:

I Σ I +I in = Σ I +I out = I +I +I +I +I

This can be simplified to:

$$I _ x - I _ y = I _ 3 + I _ 4$$

Writing this in terms of Ohm's law we have:

I x − I y = R1 1 Va + R3 1 Vb

We also know that  $V _ { a } - V _ { b } = E$  from the original circuit. Assuming all sources and resistors are known, that makes two equations with two unknowns, solvable using simultaneous equation techniques. This is illustrated in the following example.

---


# PDF Page 225

Find  $V _ { a }$  and  $V _ { b }$  for the circuit of Figure 7.13.

Figure 7.13

Circuit for Example 7.4.

As shown in Figure 7.14, we short the 60 volt source and write a current summation at the a b supernode: 1A+I in 1+I 2 = 2.5 A+I out 1+I 2+I 3+I 4

This can be simplified to:

a A 1 60 V M 20 2.5 ( b

$$- 1 . 5 \text { A } = I _ 3 + I _ 4$$

Writing this in terms of Ohm's law we have:

−1.5A = 4Ω 1 V a + 10Ω 1 V b  $- 1 . 5 \mathrm { ~ A ~ } = 0 . 2 5 \text { S } V _ { \text { ~ a ~ } } + 0 . 1 \text { S } V _ { b }$ 

We also know that  $V _ { a } - V _ { b } = 6 0$  volts. Therefore  $V _ { b } = V _ { a } - 6 0$  volts.

Substituting this into the prior equation yields:

Figure 7.14

11

$$- 1 . 5 \mathrm { ~ A ~ } = 0 . 2 5 \mathrm { S } V _ { \, a } + 0 . 1 \mathrm { S } ( V _ { \, a } - 6 0 \, \mathrm { V } )
- 1 . 5 \mathrm { ~ A ~ } = 0 . 2 5 \mathrm { ~ S ~ } V _ { a } + 0 . 1 \text { S } V _ { a } - 6 \text { A }
4 . 5 \mathrm { ~ A ~ } = 0 . 3 5 \, \mathrm { S } \, V _ { \mathrm { ~ a ~ } }
V _ a = 1 2 . 8 5 7 \text { V }$$

Circuit modified for supernode analysis.

We know that  $V _ b$  is 60 volts below  $V _ a$  , so  $V _ b = - 4 7 . 1 4 3$  volts.

To verify, we will perform a KCL summation at each node. For node  $a ,$  assuming  $I _ { l }$  exits as drawn:

I 1 = 1A − 4Ω V a − V a−Vb 20Ω

I 1 = 1 A− 12.857V 4 − 12.857V−(−47.143 V) Ω 20Ω  $I _ { 1 } = - 5 . 2 1 4 3$  A (negative exit means it’s entering)

---


# PDF Page 226

Doing likewise for node  $b ,$  and assuming  $I _ { l }$  enters as drawn:

I 1 = 2.5 A+ 10Ω Vb − Va−V 20Ω b I 1 = 2.5 A+ −47.143 V − 12 .857V −(−47.143V) 20Ω

 $I _ 1 = - 5 . 2 1 4 3$  A (negative enter means it's exiting)

These currents match meaning that the current through the voltage source is verified to be the same at both terminals, as it must be.

An alternative to the basic supernode technique is to simply describe one node voltage in terms of another at the outset. This is illustrated in the example following.

## Example 7.5

Find  $V _ { a } , \, V _ { b }$  and  $V _ { c }$  for the circuit of Figure 7.15.

Figure 7.15

Circuit for Example 7.5.

Once again we have a situation of a voltage source without a series resistance. Without having to short it and thus treating nodes a and c as an explicit supernode, we can instead note by observation that the currents entering and exiting the voltage source must be identical.

The circuit is redrawn in Figure 7.16 with currents labeled and using equivalent conductances in place of the resistances. This time the voltage source is left in.

We start with the observation that  $V _ { c } = V _ { a } - 8$  V. In other words,  $V _ { c }$  is locked to  $V _ { a }$  and if we find one of them, we can determine the other. Therefore, instead of writing equations using three nodes, we shall instead refer to node  $c$  in reference to node  $a ,$  that is we shall write  $V _ { a } - 8$  V wherever we need  $V _ { c }$ . Thus, this three node circuit will only need two equations.

A \*

We begin at node a and apply KCL as usual.

I Σ I +I in = Σ I = I out

This is expanded using Ohm's law and we solve for I1:

I 1 = I 2 −I 3 I 1 = 0.2SVa −0.5S(Vb −Va )  $I _ 1 = 0 . 7 \text { S } V _ a - 0 . 5 \text { S } V _ b$

---


# PDF Page 227

## On to node b:

 $1 \text { A } = I _ 3 + I _ 4$   $1 \text { A } = 0 . 5 \text { S } \left ( V _ b - V _ a \right ) + 0 . 2 5 \text { S } ( V _ b - V _ c )$  1A = 0.5S(Vb −Va )+0.25S(Vb −(V a −8V))  $1 \text { A } = 0 . 5 \text { S } ( V _ b - V _ a ) + 0 . 2 5 \text { S } ( V _ b - V _ a + 8 \text { V } )$   $- 1 \text { A } = - 0 . 7 5 V _ a + 0 . 7 5 V _ b$ 

Figure 7.16

Circuit of Example 7.5 with currents labeled and using conductances. 8 V

## And finally node c:

$$I _ 4 = I _ 1 + I _ 5
I _ 1 = I _ 4 - I _ 5
I _ { 1 } = 0 . 2 5 \, \mathrm { S } \left ( V _ { b } - V _ { c } \right ) - 0 . 1 \, \mathrm { S } V _ { \mathrm { ~ c ~ } }
I _ { 1 } = 0 . 2 5 \, \mathrm { S } ( V _ { b } - ( V _ { a } - 8 \, \mathrm { V } ) ) - 0 . 1 \, \mathrm { S } ( V _ { a } - 8 \, \mathrm { V } )
I _ 1 = 0 . 2 5 \text { S } ( V _ b - V _ a + 8 \text { V } ) - 0 . 1 \text { S } ( V _ a - 8 \text { V } )
I _ 1 = - 0 . 3 5 V _ a + 0 . 2 5 V _ b + 2 . 8 \text { A }$$

The final equations for nodes  $a$  and  $c$  both equal  $I _ { l } ,$  meaning they equal each other. Thus,

$$0 . 7 S V _ a - 0 . 5 S V _ b = - 0 . 3 5 \text { S } V _ a + 0 . 2 5 \text { S } V _ b + 2 . 8 \text { A }
2 . 8 \text { A } = 1 . 0 5 \text { S } V _ a - 0 . 7 5 \text { S } V _ b$$

## The final equations are:

$$2 . 8 \text { A } = - 1 . 0 5 \text { S } V _ a - 0 . 7 5 \text { S } V _ b
- 1 \text { A } = - 0 . 7 5 \text { S } V _ a + 0 . 7 5 \text { S } V _ b$$

The solution is  $V _ { a } = 6$  volts and  $V _ { b } \approx 4 . 6 6 6 7$  volts. As  $V _ { c }$  is  $8$  volts less than  $V _ { a } ,$  then  $V _ { c } = - 2$  volts.

---


# PDF Page 228

## Computer Simulation

In order to verify the result of Example 7.5, the circuit is entered into a simulator as shown in Figure 7.17.

Figure 7.17 Circuit of Example 7.5 in the simulator.

A DC operating point simulation is run. The results are shown in Figure 7.18 and match the calculated values perfectly. Node 1 corresponds to Vb, node 2 corresponds to  $V _ { a }$  and node  $3$  corresponds to  $V _ { c }$ .

|                | Analysis Graphs | - E 8 | Figure 7.18                                        |
|----------------|-----------------|-------|----------------------------------------------------|
| File Edit View | Tools           |       | Simulation results for the circuit of Example 7.5. |

| » DC operating point Operating Point |          |
|--------------------------------------|----------|
| DC Operating Point                   |          |
| \$2                                  | 6.00000  |
| § 3                                  | -2.00000 |
| § 1                                  | 4.66667  |

---


# PDF Page 229

## 7.3 Mesh Analysis

In some respects mesh analysis is a mirror of nodal analysis. While nodal analysis leverages KCL to create a series of node equations that are used to solve for node voltages, mesh analysis uses KVL to create a series of loop equations that can be solved for mesh currents. A mesh current should not be confused with a branch current. While branch currents represent the current flowing through a particular component, mesh currents combine to create branch currents. That is, the current through any particular component may be an individual mesh current or a combination of two mesh currents. Circuits using complex series-parallel arrangement with multiple voltage and/or current sources may be solved using this technique. It is, however, limited to planar circuits. Planar circuits are those that can be drawn on a flat plane without having any of their wires cross. In essence, these circuits can be drawn so that they appear like a series of window panes. Non-planar circuits may be 3D in appearance and in such a circuit it becomes impossible to define the loop equations as any given component might have more than two meshing currents.

## General Method

Consider the circuit of Figure 7.19. We begin by designating a series of loops. These loops should be minimal in size and cover all components at least once. By convention, the loops are drawn clockwise. There is nothing magic about them being clockwise, it is just a matter of consistency. The current path along a loop is referred to as a mesh current. In the circuit of Figure 7.19 we have two loops, and thus, two mesh currents,  $I _ { l }$  and  $I _ { 2 } .$  Note that all components exist in at least one loop (and sometimes in more than one loop, like  $R _ { 3 }$ ). Depending on circuit values, one or more of these loop's directions may in fact be opposite of reality. This is not a problem. If this is the case, the currents will show up as negative values, and thus we know that they're really flowing counter-clockwise.

Figure 7.19

Circuit for mesh analysis.

We begin by writing KVL equations for each loop.

Loop 1:  $E _ { l } =$  voltage across  $R _ { l } +$  voltage across  $R _ { 3 }$  Loop 2:  $- E _ { 2 } =$  voltage across  $R _ { 2 } +$  voltage across  $R _ { 3 }$   $( E _ { 2 }$  is negative as  $I _ { 2 }$  is drawn flowing out of its negative terminal.)

---


# PDF Page 230

Loop 1:  $E _ I = I _ I \cdot R _ I + ( I _ I - I _ 2 ) \, R _ 3$  Loop 2:  $- E _ 2 = I _ 2 \cdot R _ 2 + ( I _ 2 - I _ l ) R _ 3$ 

Expanding and collecting terms yields:

Loop 1:  $E _ l = ( R _ l + R _ 3 ) I _ l - R _ 3 \cdot I _ 2$  Loop 2:  $- E _ 2 = R _ 3 \cdot I _ l + ( R _ 2 + R _ 3 ) I _ 2$ 

Assuming that the resistor values and source voltages are known, we have two equations with two unknowns. These can be solved for  $I _ { l }$  and  $I _ { 2 }$  using simultaneous equation solution techniques such as determinants or Gauss-Jordan elimination.

## Example 7.6

Find  $V _ { b }$  and  $V _ { b c }$  for the circuit of Figure 7.20.

Figure 7.20

Circuit for Example 7.6.

The first step is to define a set of clockwise loops that are of minimum size and which cover all components. These loops are drawn in Figure 7.21. Also, the polarities of the voltage drops produced by these currents are drawn next to the components in the same color for easy identification. Note that some components see only one current, such as the 3 kΩ resistor that sees only I2; and some see two currents in opposing directions, such the  $5 ~ \mathrm { k } \Omega$  resistor that sees both  $I _ { 2 }$  and  $I _ { 3 }$ . With multiple current directions flowing through a single component, obeying the resulting voltage polarities becomes very important.

12 V

We now write KVL summations around each loop. If the current passing through a component sees a polarity of + to − then this is counted as a voltage drop while the reverse counts as a voltage rise. This is true even for voltage sources (i.e., a voltage source may appear negative in one loop and positive in another).

$$\Sigma V _ { \text { r i s e s } } = \Sigma V _ { \text { d r o p s } }$$

Loop 1: 12  $\mathrm { V } = V _ { 1 \text { k } } + V _ { 2 \text { k } }$  Loop 2:  $\mathrm { ~ 0 ~ V ~ } = V _ { \mathrm { ~ 3 k } } + V _ { \mathrm { { s k } } } + V _ { \mathrm { { 1 k } } }$  Loop 3:  $0 \text { V } = V _ { 5 \text { k } } + V _ { 4 \text { k } } + V _ { 2 \text { k } }$ 

These are expanded using Ohm's law. The current for the loop under consideration is deemed positive while any opposing (i.e., meshing) current is deemed negative:

---


# PDF Page 231

Figure 7.21 Circuit of Example 7.6 with current loops and polarities added.

## The terms are expanded:

Loop 1: 12 V = 1k I 1 −1 k I 2+2 k I 1 −2 k I 3 Loop 2:  $0 \text { V } = 3 \text { k } I _ 2 + 5 \text { k } I _ 2 - 5 \text { k } I _ 3 + 1 \text { k } I _ 2 - 1 \text { k } I _ 1$  Loop 3:  $0 \text { V } = 5 \text { k } I _ 3 - 5 \text { k } I _ 2 + 4 \text { k } I _ 3 + 2 \text { k } I _ 3 - 2 \text { k } I _ 1$  12 V b

Like terms are grouped, once again creating aligned columns for the current coefficients:

Loop 1: 12 V = (1 k +2k)  $I _ 1 - 1$  k  $I _ 2 - 2$  k  $I _ 3$  Loop 2:  $0 \text { V } = - 1 \text { k } I _ 1 + ( 3 \text { k } + 5 \text { k } + 1 \text { k } ) I _ 2 - 5 \text { k } I _ 3$  Loop 3: 0V = -2k  $I _ 1 - 5 \text { k } I _ 2 + ( 5 \text { k } + 4 \text { k } + 2 \text { k } ) I _ 3$ 

## Which simplifies to:

Loop 1: 12 V = 3k  $I _ 1 - 1 \text { k } I _ 2 - 2 \text { k } I _ 3$  Loop 2:  $\mathrm { ~ 0 ~ V ~ } = - 1$  k  $I _ { 1 } + 9 \, \mathrm { k } \, I _ { 2 } \, - 5 \, \mathrm { k } \, I _ { 3 }$  Loop 3: 0 V = -2k  $I _ 1 - 5 \text { k } I _ 2 + 1 1 \text { k } I _ 3$ 

Note that we have diagonal symmetry. The solution is  $I _ { l } = 5 . 7 2 9$  mA,  $I _ { 2 } = 1 . 6 2 5 8$  mA and  $I _ { 3 } = 1 . 7 8 0 6$  mA. To find  $V _ { b }$  we need to find the net current through the  $2 ~ \mathrm { k } \Omega$  resistor. That’s  $I _ { l } - I _ { 3 } ,$  or  $5 . 7 2 9$  mA  $- 1 . 7 8 0 6$  mA, which is  $3 . 9 4 8 4$  mA. When multiplied by  $2 ~ \mathrm { k } \Omega$  we find  $V _ { b } = 7 . 8 9 6 8$  volts. Similarly, Vbc = (I3 − I2) 5 kΩ = (1.7806 mA − 1.6258 mA ) 5 kΩ, or 774 mV.

## Computer Simulation

In order to verify the results of the analysis, the circuit is entered into a simulator and a virtual voltmeter is placed across the 5 kΩ resistor. This is shown in Figure 7.22. The results agree nicely with the original analysis.

As nice as this is, in a practical circuit we need to be concerned about the effects of component tolerance. It would be extraordinarily odd if during production each resistor was equal to precisely the nominal value specified. In reality, each resistor will have a stated tolerance. Thus, with all five resistors changing slightly from unit to unit, we should expect the currents and voltages to vary as well. The question is, what would be a typical spread? This can be addressed via a Monte Carlo analysis. This analysis is, in fact, a series of simulations. Each simulation uses randomized component values that fall within the stated tolerance spread. For example, if we specify that the 1 kΩ resistor has a 5% tolerance, then the actual resistor used for a

---


# PDF Page 232

simulation will be a randomly generated value between 950 Ω and 1050 Ω. We then state how many trials we'd like, each one using their own unique randomized values for each component.

•

Figure 7.22 Circuit of Figure 7.20 in a simulator with a virtual voltmeter.

Set..

1kohm V 3kohm

The results of a Monte Carlo analysis using the DC operating point simulation is shown in Figure 7.23. Ten randomized trials were generated for the value of Vb. Each of the five resistors was assigned a tolerance of 5%. As can be seen, voltage values both above and below the nominal simulation can result.

---


# PDF Page 233

Analysis Graphs = E 83

File Edit View Tools 06 B-

y Monte Carlo 5% All R

|              | Bridge       |         |
|--------------|--------------|---------|
|              | DC Operating | Point   |
| \$2, Nominal | Run          | 7.89677 |
| \$2, Run #1  |              | 7.86469 |
| \$2, Run #2  |              | 7.82810 |
| \$2, Run #3  |              | 8.14249 |
| \$2, Run #4  |              | 7.80941 |
| #5           |              | 7.85436 |
|              |              | 88 073  |
|              |              | 75 654  |
| Run #8       |              | 7.83377 |
| Run #9       |              | 7.93939 |
| 2 Run #10    |              | .95523  |

## Inspection Method

Like nodal analysis, there is a method to generate the equations by inspection. Simply focus on one loop, which we'll call the loop under inspection, and ask the following questions: what is the total source voltage in this loop? This yields the voltage constant for the equation. Then sum all of the resistance values in the loop under inspection. This yields the coefficient for that current term. For the remaining current coefficients in this equation, sum the resistances that are in common between the loop under inspection and the other loops, respectively. These values will always be negative. Repeat this process for all loops, with each loop in turn becoming the loop under inspection. As was the case with nodal analysis, the set of equations produced must exhibit diagonal symmetry, that is, if a diagonal is drawn from the upper left to the lower right through the IR pairs, then the coefficients found above the diagonal will have to match those found below the diagonal.

While it is possible to extend this technique to include current sources, it is often easier and less error-prone to convert the current sources into voltage sources and continue with the direct inspection method outlined above. Either way, it is important to remember that the number of loops determines the number of equations to be solved.

---


# PDF Page 234

## Example 7.7

Find  $V _ c$  for the circuit of Figure 7.24.

First, we'll label the loops, as shown in Figure 7.25.

Now, beginning with loop 1, sum all of the voltage sources in this loop. That's +50 volts. Secondly, sum all of the resistors in this loop. That's 100 Ω + 200 Ω, or 300 Ω. This is the coefficient for the  $I _ { l }$  term. The coefficient for the  $I _ { 2 }$  term is the sum of all resistances that are in common between loops 1 and 2. That's just the  $2 0 0 ~ \Omega$  resistor. The coefficient for the  $I _ { 3 }$  term would be the sum of all resistances that are in common between loop 1 and loop 3. In this circuit, there aren't any so the coefficient is zero. The first equation is:

Loop 1: 50 V = 300I1  $- 2 0 0 \text { I } _ 2 - 0 \text { I } _ 3$ 

Repeat the process for loops 2 and 3:

Figure 7.24

Circuit for Example 7.7.

Loop 2:  $0 \text { V } = - 2 0 0 \text { I } _ 1 + 9 0 0 \text { I } _ 2 - 4 0 0 \text { I } _ 3$  Loop 3: 20V = −0I1 −400I2 +900I 3

|      | 100 b | 300 c | 500 d m |
|------|-------|-------|---------|
| 50 V |       |       |         |
|      | 200   | 400 3 | 20 V    |

Note that the 20 volt source shows up positive because of the direction of I3 (into the negative terminal and out of the positive terminal).

Figure 7.25

Circuit of Example 7.7 with

current loops identified.

| 100 | b 300 | c 500 | d    |
|-----|-------|-------|------|
|     | 200   | 400   | 20 V |

As required, we have diagonal symmetry. The solution is  $I _ { l } = 2 1 4 . 4 7$  mA,  $I _ { 2 } = 7 1 . 6 9 8$  mA and  $I _ { 3 } = 5 4 . 0 8 8$  mA.  $V _ { c }$  is the net current through the 400  $\Omega$  resistor times 400  $\Omega$ . The net current is  $I _ { 2 } - I _ { 3 } ,$  or 71.698 mA  $- 5 4 . 0 8 8$  mA, which is  $1 7 . 6 1$  mA. When multiplied by  $4 0 0 ~ \Omega$  we find  $V _ { c } = 7 . 0 4 4$  volts. Note that we use  $I _ { 2 } - I _ { 3 }$  and not  $I _ { 3 } - I _ { 2 } .$  The reason is because we are trying to find the voltage from node  $c$  to ground, and  $I _ { 2 }$  is the current flowing in that direction. In contrast, using  $I _ { 3 } - I _ { 2 }$  would yield the voltage from ground to node c; the same magnitude but opposite sign.

As a crosscheck, KVL states that  $V _ { c } + V _ { 5 0 0 }$  has to equal the  $- 2 0$  volt source. The drop across the 500 Ω is 54.088 mA times 500 Ω, or 27.044 volts from left to right. Starting at node  $c$  of  $7 . 0 4 4$  volts and then dropping  $2 7 . 0 4 4$  volts yields − 20 volts as expected.

---


# PDF Page 235

## Supermesh

Sometimes you may run across a current source which has no associated internal resistance, such as found in the circuit of Figure 7.26. This is similar to the situation seen previously under nodal analysis where a voltage source does not have a specified internal resistance. There are two ways of solving this predicament. The first is add a very large resistance in parallel with the current source and then perform a source conversion on the pair so that the inspection method of mesh can be followed. The larger the value of this resistor, the more accuracy that is obtained. As a general rule it should be, at minimum, at least a couple of orders of magnitude larger than any surrounding resistor, and preferably larger. The second method is to use supermesh. A supermesh is a larger mesh loop that contains other mesh loops inside of it.

Consider the circuit shown in Figure 7.26. In the center we have a current source, Is, which lacks an associated internal resistance. Two traditional mesh loops,  $I _ { l }$  and  $I _ { 2 }$  , are labeled as usual. The problem here is that we cannot use an Ohm's law based IR voltage drop for  $V _ { b }$ . We have no way to express this as the voltage across  $I _ { s }$  is an unknown. On the other hand, what we do know is that Is must equal the combination of the traditional mesh currents  $I _ { l }$  and  $I _ { 2 }$ . That is, from the perspective of the first loop,  $I _ { s } = I _ { l } - I _ { 2 } .$  Remember, one or both of the mesh currents could be negative, and thus rotating counterclockwise.

Figure 7.26

Circuit for supermesh.

At this point we invoke the idea of a supermesh loop. First, we replace the offending current source with its ideal internal resistance (an open). The supermesh loop is drawn which encompasses the original two loops. This is shown in Figure 7.27. The supermesh loop is drawn in red and labeled.

Figure 7.27

Supermesh labeled.

supermesh loop

---


# PDF Page 236

We now perform a KVL summation around the supermesh loop, similar to what we have done previously. The difference this time is that we need to recognize that components each see one of the original mesh currents; namely  $I _ { l }$  or  $I _ { 2 }$  in this case. We do not solve for a supermesh current, we simply use the supermesh to define the loop for the KVL summation. The summation follows:

$$\Sigma V _ { \text { f i s e s } } = \Sigma V _ { \text { d i o p s } }
E _ 1 = V _ { R I } + V _ { R 2 } + E _ 2$$

The voltage drops across the resistors can be expanded using Ohm's law, using the original mesh current associated with each resistor.

$$E _ 1 - E _ 2 = I _ 1 R _ 1 + I _ 2 R _ 2$$

By inspection,

I I s = I = I 1 −I −I 2 or

We now have two equations with two unknowns and can solve for  $I _ { l }$  and  $I _ { 2 }$ . This procedure is illustrated in the following example.

## Example 7.8

Find  $V _ b$  for the circuit of Figure 7.28. First, we'll label the loops, as shown in Figure 7.29. Next, we'll perform a KVL summation around the supermesh loop.

$$\Sigma V _ { \text { T i s e s } } = \Sigma V _ { \text { d r o p s } }
2 0 \text { V } = V _ { R I } + V _ { R 2 } + 1 2 \text { V }$$

Figure 7.28 Circuit for Example 7.8. m

Expand using Ohm's law and rearrange:

$$2 0 \text { V } - 1 2 \text { V } = 5 \Omega I _ 1 + 8 \Omega I _ 2
8 \text { V } = 5 \Omega I _ 1 + 8 \Omega I _ 2$$

---


# PDF Page 237

3A = I I = I 2 −I +3A 1 or

Figure 7.29 Circuit of Figure 7.28 with supermesh labeled.

We can substitute this expression into the prior supermesh expression and solve for I1:

$$8 \text { V } = 5 \Omega I _ 1 + 8 \Omega I _ 2
8 \text { V } = 5 \Omega I _ 1 + 8 \Omega ( I _ 1 + 3 \text { A } )
8 \text { V } = 5 \Omega I _ 1 + 8 \Omega I _ 1 + 2 4 \text { V }
- 1 6 \, \mathrm { V } = 1 3 \, \Omega \, I _ { 1 }$$

supermesh loop

$$I _ 1 \approx - 1 . 2 3 1 \text { A }$$

Thus,  $I _ { 2 } = - 1 . 2 3 1$  A  $+$  3 A, or  $1 . 7 6 9$  A. To determine  $V _ { b }$  we simply subtract the drop across the 5 Ω resistor from the 20 volt source.

Vb = 20 V − I 1 5Ω Vb = 20 V − (−1.231 A)5Ω  $V _ b \approx 2 6 . 1 5 \text { V }$ 

As a crosscheck, we could also add the voltage across the 8 Ω resistor to the 12 volt source:

$$V _ b = 1 2 \text { V } + I _ 2 8 \Omega
V _ b = 1 2 \text { V } + 1 . 7 6 9 \text { A } 8 \Omega
V _ { b } \approx 2 6 . 1 5 \mathrm { ~ V ~ }$$

## Comparison of Nodal and Mesh

Compared to nodal analysis, mesh analysis has the advantage of dealing with resistances rather than conductances when writing the system of equations. Further, the mesh inspection method works with voltage sources which tends to be convenient for many circuits, while the nodal inspection method requires current sources. On the down side, the resulting set of mesh currents requires further processing in order to find either branch currents or node voltages, while nodal analysis produces node voltages directly with no further processing. Mesh also has the disadvantage of being limited to planar circuits while there are no such limits to nodal.

---


# PDF Page 238

## 7.4 Dependent Sources

A dependent source is a current or voltage source whose value is not fixed (i.e., independent) but rather which depends on some other circuit current or voltage. The general form for the value of a dependent source is Y = kX where X and Y are currents and/or voltages and k is the proportionality factor. For example, the value of a dependent voltage source may be a function of a current, so instead of the source being equal to, say, 10 volts, it could be equal to twenty times the current passing through a particular resistor, or V=20I.

There are four possible dependent sources: the voltage-controlled voltage source (VCVS), the current-controlled voltage source (CCVS), the voltage-controlled current source (VCCS), and the current-controlled current source (CCCS). The source and control parameters are the same for both the VCVS and the CCCS so k is unitless (although it may be given as volts/volt and amps/amp, respectively). For the VCCS and CCVS, k has units of amps/volt and volts/amp, respectively. These are referred to as the transconductance and transresistance of the sources with units of siemens and ohms, respectively.

The schematic symbols for dependent or controlled sources are usually drawn using a diamond. Also, there may be a secondary connection for the controlling current or voltage. Examples of a voltage-controlled voltage source, current-controlled voltage source, voltage-controlled current source and a current-controlled current source are shown in Figure 7.30, left-to-right. On each of these symbols, the control element is shown to the left of the source. This portion is not always drawn on a schematic. Instead, the source simply may be labeled as a function, for example,  $V = 0 . 0 2 ~ I _ { X }$  where  $I _ { X }$  is the controlling current.

Figure 7.30

Dependent sources (L to R): VCVS, CCVS, VCCS, CCCS.

Dependent sources are not “off-the-shelf” items in the same way that a battery is. Rather, dependent sources usually are used to model the behavior of more complex devices. For example, a bipolar junction transistor commonly is modeled as a CCCS while a field effect transistor may be modeled as a VCCS18. Similarly, many op amp circuits are modeled as VCVS systems. Solutions for circuits using dependent sources follow along the lines of those established for independent sources (i.e., the application of Ohm's law, KVL, KCL, etc.), however, the sources are now dependent on the remainder of the circuit which tends to complicate the analysis.

<span id="page-237-0"></span>

18 For details, see Fiore, J.M., Semiconductor Devices: Theory and Application, and Operational Amplifiers and Linear Integrated Circuits: Theory and Application, both free OER titles.

---


# PDF Page 239

In general, there are two possible configurations: isolated and coupled. A example of the isolated form is shown in Figure 7.31.

Figure 7.31 Dependent source: isolated configuration.

In this configuration, the dependent source (center) does not interact with the subcircuit on the left driven by the independent source, thus it can be analyzed as two separate circuits. Solutions for this form are relatively straightforward in that the control value for the dependent source can be computed directly. This value is then substituted into the dependent source and the analysis continues as is usual. Sometimes it is convenient if the solution for a particular voltage or current is defined in terms of the control parameter rather than as a specific value (e.g., the voltage across a particular resistor might be expressed as 8 VA instead of 12 volts, where  $V _ { 4 }$  is  $1 . 5$  volts).

The second type of circuit (coupled) is somewhat more complex in that the dependent source can affect the parameter that controls the dependent source. In other words, the dependent source(s) will contribute terms that include the controlling parameter(s), thus partly controlling itself. Some additional effort will be in order to solve these circuits. To illustrate, consider the circuit of Figure 7.32.

Figure 7.32

Dependent source: coupled configuration.

In this example it should be obvious that the current from the dependent source can affect the voltage at node a, and it is this very voltage that in turn sets up the value of the current source. Circuits of this type can be analyzed using mesh or nodal analysis. Nodal analysis works well here and is illustrated following.

---


# PDF Page 240

We begin by defining current directions. Assume that the currents through  $R _ { l }$  and  $R _ { 3 }$  are flowing into node  $a ,$  the current through  $R _ { 2 }$  is flowing out of node  $a ,$  and the current through  $R _ { t }$  is flowing out of node  $b .$  We shall number the branch currents to reflect the associated resistor. The resulting KCL equations are:

$$\Sigma I _ { \text { i n } } = \Sigma I _ { \text { o u t } }$$

Nodeb: k V = I oe a: 1 3 2 +I

The currents are then described by their Ohm's law equivalents:

Node a: E−Va R + Vb−V a R = R V a Nodeb:  $k V _ a = \frac { V _ b - V _ a } { R } + \frac { V _ b } { R _ b }$  R3

Expanding terms yields:

Node  $\alpha : \frac { E _ 1 } { R _ 1 } - \frac { U _ 2 } { R _ 1 } + \frac { F _ 2 } { R _ 3 } - \frac { V _ 2 } { R _ 3 } = \frac { V _ 2 } { R _ 2 }$  Node  $b V _ a = \frac { V _ b } { R _ 3 } - \frac { V _ a } { R _ 3 } + \frac { V _ b } { R _ 3 } + \frac { V _ b } { R _ 4 }$ 

Collecting terms and simplifying yields:

Node  $\alpha : \frac { E } { R _ 1 } = \left ( \frac { 1 } { R _ 1 } + \frac { 1 } { R _ 2 } + \frac { 1 } { R _ 2 } + \frac { 1 } { R _ 2 } \right ) V _ { o a } - \frac { 1 } { R _ 2 } V _ b$  Nodeb:  $0 = - \left ( k + \frac { 1 } { R _ n } \right ) V _ a + \left ( \frac { 1 } { R _ 2 } + \frac { 1 } { R _ 2 } + \frac { 1 } { R _ 2 } \right ) V _ b$ 

Values for the resistors, k, and E normally are known, so the analysis proceeds directly.

Also, it is worth remembering that it is possible to perform source conversions on dependent sources, within limits. The same procedure is followed as for independent sources. The new source will remain a dependent source (e.g., converting VCVS to VCCS). This process is not applicable if the control parameter directly involves the internal impedance (i.e., is its voltage or current).

Time for an example, this one utilizing a simplified model of a transistor amplifier.

---


# PDF Page 241

Find  $V _ { b }$  and  $V _ { c }$  for the circuit of Figure 7.33.

Figure 7.33

Circuit for Example 7.9.

This CCCS would be typical of a simple model of a bipolar junction transistor (nodes a, b, and c). Ideally, the output voltage, Vc, would be equal to the input voltage (1 V) times the resistor ratio of 15 kΩ / 2 kΩ and inverted, or approximately −7.5 volts. In reality, it usually comes up a little short of this. Let's see how well this works out.

This circuit is a good candidate for nodal analysis using the general method. Note that the points labeled a and b are the same node so we can write just two KCL summations. Using the current directions as draw on the schematic, for node b we have:

100 lx

$$\Sigma I _ { \text { i n } } = \Sigma I _ { \text { o u t } }$$

I x+100 I x = 2 kΩ V b 1011V−Vb 10 k Ω = 2 kΩ Vb

$$1 0 . 1 \text { m A } = \left ( \frac { 1 } { 2 \text { k } \Omega } + \frac { 1 0 1 } { 1 0 \text { k } \Omega } \right ) V _ 0
1 0 . 1 \mathrm { ~ m A } = 1 0 . 6 \, \mathrm { m S } \, V _ { b }
V _ b = 0 . 9 5 2 8 3 \text { V }$$

For node c we have:

 $\Sigma I _ { \text { i n } } = \Sigma I _ { \text { o u t } }$  15 kΩ V c = 100 I x − 15 kΩ V c = 100 1V−Vb 10 k Ω

$$V _ c = - 7 . 0 7 5 5 \text { V }$$

Alternately, instead of writing the second KCL summation we could have used  $V _ { b }$  to determine  $I _ { x } ,$  i.e.,  $( 1 - V _ { b } ) / 1 0 ~ \mathrm { k } \Omega .$  As the current through the 15 k Ω resistor is 100Ix, we could then use Ohm's law to find Vc. In any case, we do see that  $V _ { c }$  is inverted and just shy of the  $7 . 5$  volt estimate.

---


# PDF Page 242

## Computer Simulation

For verification, the dependent source circuit of Example 7.9 is entered into a simulator as shown in Figure 7.34. A DC operating point analysis is run, the results of which are shown in Figure 7.35. The output voltage shows roughly −7.08 volts and a  $V _ { b }$  of just under 1 volt, thus achieving excellent agreement with the manual calculation.

Figure 7.34 Circuit of Figure 7.33 in a simulator.

hm >15kOhm 0

Analysis Graphs File Edit View Tools » DC operating point റക്ച ക്യ ക് = 0 8

Figure 7.35

Simulation results for the circuit of Figure 7.33.

## Operating Point

DC Operating Point

952.83018m -7.07547

While this simulation is effective in this case, just using a dependent source to stand in for a transistor is rather limited. There are many other, perhaps more subtle, elements to a proper transistor model that will ensure both greater accuracy and proper results under a wide range of operating conditions. Any quality simulator will include a parts library using simulation models that are fine-tuned to particular manufacturer part numbers.

---


# PDF Page 243

## 7.5 Summary

Nodal analysis can be used to solve virtually any complex multi-source DC electrical circuit. It is based on KCL, writing expressions involving each node in the circuit. A system of equations results, there being as many equations as there are nodes in the circuit, minus the reference node (which usually is taken as ground). The set of equations will exhibit diagonal symmetry, which can be used as a crosscheck before setting out to solve them. The solution will be a complete set of node voltages. From these, any branch current may be determined as needed.

There are two different methods of creating the system of equations. The first method is deemed the general method and will work for a mix of current sources and voltage sources. Individual currents are defined based on the node voltages and any known current sources. KCL is then applied at each node, followed by simplification and combination of terms to arrive at the end equations. The second approach uses the inspection method. If the circuit contains only current sources (or if the voltage sources are converted), this method allows direct generation of the system of equations without the need for simplification and thus is less prone to error.

Mesh analysis can be used to solve any planar complex multi-source DC electrical circuit. It is based on KVL, writing expressions involving each closed loop in the circuit. The loops are minimally sized and the set of loops must cover every component in the circuit. A system of equations results, there being as many equations as there are loops. As with nodal analysis, the set of equations will exhibit diagonal symmetry. The solution will be a complete set of mesh currents. From these, any node voltage may be determined.

Like nodal, mesh offers two different methods of creating the system of equations. The general method will work for a mix of current sources and voltage sources. Individual loops are defined based on the meshing currents passing through each component. KVL is then applied around each loop, followed by simplification and combination of terms to arrive at the end equations. In contrast, if the circuit contains only voltage sources (or if the current sources are converted), then the inspection method may be used. This method allows direct generation of the system of equations and is faster and less error prone.

Dependent sources are current or voltage sources whose value depends on the current or voltage developed in some other part of the circuit. There are four types: current controlled current source, current controlled voltage source, voltage controlled current source and voltage controlled voltage source. These sources are used commonly to model the characteristics of active devices such bipolar and field effect transistors. Techniques for solution tend to be a bit more involved than when using constant sources, however, nodal analysis in particular tends to work well.

---


# PDF Page 244

## Review Questions

1. Describe the practical differences between nodal analysis and mesh analysis.  
2. What is diagonal symmetry? Of what use is it?  
3. What are the differences between the general method and the inspection method of nodal analysis?  
4. What are the differences between the general method and the inspection method of mesh analysis?  
5. What is a supernode?  
6. What is a supermesh?  
7. Describe the concept of dependent sources and how they differ from independent or constant sources.

## 7.6 Exercises

## Analysis

1. Given the circuit in Figure 7.36, write the mesh loop equations.

Figure 7.36

2.  $^ { \circ }$  Using mesh analysis, determine the value of  $V _ { b }$  for the circuit shown in Figure 7.36.  
3. For the circuit shown in Figure 7.36, use mesh analysis to determine the current through the 1 kΩ resistor.  
4. Given the circuit in Figure 7.37, write the mesh loop equations and the associated determinants.

00

Figure 7.37

---


# PDF Page 245

5. Using mesh analysis, determine the value of  $V _ { b }$  for the circuit shown in Figure 7.37.  
6. For the circuit shown in Figure 7.37, use mesh analysis to determine the current through the 500 Ω resistor.  
7. Given the circuit in Figure 7.38, write the mesh loop equations.

## Figure 7.38

8. Using mesh analysis, determine the value of  $V _ { b }$  for the circuit shown in Figure 7.38.  
9. For the circuit shown in Figure 7.38, use mesh analysis to determine the current through the 75 Ω resistor.  
10. Given the circuit in Figure 7.39, write the mesh loop equations and the associated determinants.

Figure 7.39

11. Using mesh analysis, determine the value of  $V _ { b c }$  for the circuit shown in Figure 7.39.  
12. For the circuit shown in Figure 7.39, use mesh analysis to determine the current through the 10 kΩ resistor.

---


# PDF Page 246

13. Given the circuit in Figure 7.40, write the mesh loop equations.

2 k

Figure 7.40

14. Using mesh analysis, determine the value of  $V _ { a c }$  for the circuit shown in Figure 7.40.  
15. For the circuit shown in Figure 7.40, use mesh analysis to determine the current through the 4 kΩ resistor.  
16. Given the circuit in Figure 7.41, write the mesh loop equations and the associated determinants.

Figure 7.41

17. Using mesh analysis, determine the value of Vc for the circuit shown in Figure 7.41.  
18. For the circuit shown in Figure 7.41, use mesh analysis to determine the current through the 10 kΩ resistor.  
19. Given the circuit in Figure 7.42, write the mesh loop equations.

|      |       |     | 00  | d 700 |       | Figure 7.42 |
|------|-------|-----|-----|-------|-------|-------------|
| 60 V | 200 3 | 400 | 600 |       | 150 v |             |

---


# PDF Page 247

20. Using mesh analysis, determine the value of  $V _ { b d }$  for the circuit shown in Figure 7.42.  
21. For the circuit shown in Figure 7.42, use mesh analysis to determine the current through the 500 Ω resistor.  
22. Given the circuit in Figure 7.43, write the mesh loop equations.

25 k d Figure 7.43

23. Using mesh analysis, determine the value of  $V _ { a d }$  for the circuit shown in Figure 7.43.  
24. For the circuit shown in Figure 7.43, use mesh analysis to determine the current through the 3 kΩ resistor.  
25. Given the circuit in Figure 7.44, write the mesh loop equations.

| 30 V | 15 k |   |      |     | Figure 7.44 |
|------|------|---|------|-----|-------------|
|      |      |   | 10 k | d   |             |
|      |      | k |      | 7 k |             |
| 10 V |      |   |      |     |             |

---


# PDF Page 248

26. Using mesh analysis, determine the value of  $V _ { e }$  for the circuit shown in Figure 7.44.  
27. For the circuit shown in Figure 7.44, use mesh analysis to determine the current through the 9 kΩ resistor.  
28. Given the circuit in Figure 7.45, write the mesh loop equations and the associated determinants.

## Figure 7.45

29. Using mesh analysis, determine the value of  $V _ { b c }$  for the circuit shown in Figure 7.45.  
30. Given the circuit shown in Figure 7.45, use mesh analysis to determine the current through the 600 Ω resistor.  
31. Given the circuit in Figure 7.46, write the mesh loop equations.

## Figure 7.46

24

32. Using mesh analysis, determine the value of  $V _ { b c }$  for the circuit shown in Figure 7.46.  
33. Given the circuit shown in Figure 7.46, use mesh analysis to determine the current through the 800 Ω resistor.

---


# PDF Page 249

34. For the circuit in Figure 7.47, write the mesh loop equations.

3 k Figure 7.47

35. Using mesh analysis, determine the value of  $V _ { a }$  for the circuit shown in Figure 7.47.  
36. For the circuit shown in Figure 7.47, use mesh analysis to determine the current through the 3 kΩ resistor.  
37. Given the circuit in Figure 7.48, write the mesh loop equations.

Figure 7.48

o k

38. Using mesh analysis, determine the value of  $V _ { c }$  for the circuit shown in Figure 7.48.  
39. For the circuit shown in Figure 7.48, use mesh analysis to determine the current passing through the 8.5 kΩ resistor.  
40. Given the circuit in Figure 7.49, write the mesh loop equations (consider using source conversion).

|      |        | 30 k b |      | Figure 7.49 |
|------|--------|--------|------|-------------|
| 4 ma | § 36 k | 36 k   | 12 V |             |

---


# PDF Page 250

41. Using mesh analysis, determine the value of  $V _ a$  for the circuit shown in Figure 7.49.  
42. For the circuit shown in Figure 7.49, use mesh analysis to determine the current passing through the 30 kΩ resistor.  
43. Given the circuit in Figure 7.50, write the mesh loop equations (consider using source conversion).

## Figure 7.50

44. Using mesh analysis, determine the value of  $V _ { b }$  for the circuit shown in Figure 7.50.  
45. For the circuit shown in Figure 7.50, use mesh analysis to determine the current through the 5 kΩ resistor.  
46. Given the circuit in Figure 7.51, write the node equations.

## Figure 7.51

## 5 ma

47. Using nodal analysis, determine the value of Vb for the circuit shown in Figure 7.51.  
48. For the circuit shown in Figure 7.51, use nodal analysis to determine the current through the 3 kΩ resistor.

---


# PDF Page 251

49. Given the circuit in Figure 7.52, write the node equations.

Figure 7.52

## 6 ma § 24

50. Using nodal analysis, determine the value of Vb for the circuit shown in Figure 7.52.  
51. For the circuit shown in Figure 7.52, use nodal analysis to determine the current passing through the 12 kΩ resistor.  
52. Given the circuit in Figure 7.53, write the node equations.

200 b Figure 7.53

12 mA

53. Using nodal analysis, determine the value of Vba for the circuit shown in Figure 7.53.  
54. For the circuit shown in Figure 7.53, use nodal analysis to determine the current passing through the 100 Ω resistor.  
55. Given the circuit in Figure 7.54, write the node equations.

Figure 7.54

2 ma Ok 25 k 3k C ma

---


# PDF Page 252

56. Using nodal analysis, determine the value of  $V _ { a c }$  for the circuit shown in Figure 7.54.  
57. For the circuit shown in Figure 7.54, use nodal analysis to determine the current passing through the 20 kΩ resistor.  
58. Given the circuit in Figure 7.55, write the node equations.

25

Figure 7.55

15

59. Using nodal analysis, determine the value of  $V _ { b }$  for the circuit shown in Figure 7.55.  
60. For the circuit shown in Figure 7.55, use nodal analysis to determine the current through the 100 Ω resistor.  
61. Given the circuit in Figure 7.56, write the node equations.

40

Figure 7.56

20

62. Using nodal analysis, determine the value of Vb for the circuit shown in Figure 7.56.  
63. For the circuit shown in Figure 7.56, use nodal analysis to determine the current through the 40 Ω resistor.

---


# PDF Page 253

64. Given the circuit in Figure 7.48, write the node equations.  
65. Using nodal analysis, determine the value of  $V _ { d }$  for the circuit shown in Figure 7.48.  
66. For the circuit shown in Figure 7.48, use nodal analysis to determine the current passing through the 20 kΩ resistor.  
67. Given the circuit in Figure 7.49, write the node equations using the general approach. Do not use source conversions.  
68. Using nodal analysis, determine the value of Vab for the circuit shown in Figure 7.49.  
69. For the circuit shown in Figure 7.49, use nodal analysis to determine the current passing through the 30 kΩ resistor.  
70. Given the circuit in Figure 7.50, write the node equations.  
71. Using nodal analysis, determine the value of Vb for the circuit shown in Figure 7.50.  
72. For the circuit shown in Figure 7.50, use nodal analysis to determine the current through the 4 kΩ resistor.  
73. For the circuit of Figure 7.57, determine  $V _ { b }$ .

Figure 7.57

74. For the circuit of Figure 7.58, determine Vc.

2 k Figure 7.58 8 k 0 k

---


# PDF Page 254

75. Given the circuit of Figure 7.59, determine Vb.

Figure 7.59

76. Find the current through the 10 kΩ resistor given the circuit of Figure 7.60.

| 00 | 1500 | Figure 7.60 |
|----|------|-------------|
|----|------|-------------|

## 40 ma

77. Given the circuit of Figure 7.61, determine Vc.

Figure 7.61

78. In the circuit of Figure 7.62, determine Va.

2 k 6 k

Figure 7.62

---


# PDF Page 255

79. For the circuit of Figure 7.63, determine Va.

1 k 3k

Figure 7.63

80. For the circuit of Figure 7.64, determine Va.

8 k

Figure 7.64

## Challenge

81. Given the circuit in Figure 7.43, write the node equations.  
82. Using nodal analysis, determine the value of  $V _ { b }$  for the circuit shown in Figure 7.43.  
83. For the circuit shown in Figure 7.43, use nodal analysis to determine the current through the 3 kΩ resistor.  
84. Given the circuit in Figure 7.41, write the node equations.  
85. Using nodal analysis, determine the value of  $V _ { c }$  for the circuit shown in Figure 7.41.  
86. For the circuit shown in Figure 7.41, use nodal analysis to determine the current through the 8 kΩ resistor.  
87. Given the circuit in Figure 7.45, write the node equations and the associated determinants.  
88. Using nodal analysis, determine the value of  $V _ { b c }$  for the circuit shown in Figure 7.45.

---


# PDF Page 256

89. For the circuit shown in Figure 7.45, use nodal analysis to determine the current through the 2 kΩ resistor.  
90. Given the circuit of Figure 7.65, determine Vc.

Figure 7.65

91. Find the current through the 10 kΩ resistor in the circuit of Figure 7.66.

10 k Figure 7.66

92. Given the circuit of Figure 7.67, determine Vc.

Figure 7.67

---


# PDF Page 257

93. Given the circuit of Figure 7.68, determine the current through the 5 kΩ resistor.

2 k

Figure 7.68

94. For the circuit of Figure 7.69, determine Vb.

100

Figure 7.69

25 O V

95. For the circuit of Figure 7.70, determine Vc.

18 k Figure 7.70

9 12 k \$ 25 k 3 k 4 V

---


# PDF Page 258

96. For the circuit of Figure 7.71, determine Va.

Figure 7.71

35 V

15 mA

97. For the circuit of Figure 7.72, determine Vb.

Figure 7.72

| 390 V |     |   |
|-------|-----|---|
|       | 200 | 3 |

50 mA

## Simulation

98. Perform a DC bias simulation on the circuit depicted in Figure 7.42 to verify the component currents.  
99. Perform a DC bias simulation on the circuit depicted in Figure 7.44 to verify the component currents.  
100. Perform a DC bias simulation on the circuit depicted in Figure 7.42 to verify the loop currents and node voltages.  
101. Perform a DC bias simulation on the circuit depicted in Figure 7.51 to verify the node voltages.  
102. Perform a DC bias simulation on the circuit depicted in Figure 7.54 to verify the node voltages.  
103. Perform a DC bias simulation on the circuit depicted in Figure 7.55 to verify the node voltages.

---


# PDF Page 259

## Notes

♫♫

---


# PDF Page 260

## 8 Capacitors

## 8.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Describe the theoretical and practical aspects of capacitor construction.  
• Describe the current-voltage characteristic behavior of capacitors.  
• Utilize component data sheets to determine operating characteristics of capacitors.  
• Determine the initial and steady-state equivalents of resistor-capacitor networks.  
• Determine the transient response of basic RC networks.

## 81 Introduction

This chapter introduces another passive device, the capacitor. Capacitors are fundamentally different from resistors in terms of both their construction and their operation. For starters, when placed in DC circuits, capacitors are not ohmic, unlike resistors. Their current-voltage characteristic does not respond to Ohm's law. Instead, their current-voltage characteristic is dynamic in nature. Further, in the ideal case, capacitors do not dissipate power. Indeed, capacitors are energy storage devices. In a way, you could imagine them to be a little like rechargeable batteries, but unlike batteries these devices could be charged or discharged in tiny fractions of a second and last for billions upon billions of cycles.

Capacitors are an integral part of modern electronic systems. They are used in AC-to-DC power supplies to help smooth and stabilize the output voltage. In audio and communications systems they are used in filters, for example to control the high and low frequency response of amplifiers and similar equipment, or for tuning purposes. Essentially, in any application that needs to smooth out a varying voltage, store electric charge or filter a signal; a capacitor is likely to be used.

Much of the original work on capacitors was done in the 18th century. One of the earliest examples of a capacitor was the Leyden jar, which consists of a glass bottle or jar lined with metal foil on the inside and the outside. Benjamin Franklin's famous kite experiment made use of a Leyden jar. In the early days, capacitors were known as condensers (not to be confused with the condensers used in air conditioning systems).

---


# PDF Page 261

## 8.2 Capacitance and Capacitors

A capacitor is a device that stores energy. Capacitors store energy in the form of an electric field. At its most simple, a capacitor can be little more than a pair of metal plates separated by air. As this constitutes an open circuit, DC current will not flow through a capacitor. If this simple device is connected to a DC voltage source, as shown in Figure 8.1, negative charge will build up on the bottom plate while positive charge builds up on the top plate. This process will continue until the voltage across the capacitor is equal to that of the voltage source. In the process, a certain amount of electric charge will have accumulated on the plates.

Figure 8.1

Basic capacitor with voltage source.

electron flow

The ability of this device to store charge with regard to the voltage appearing across it is called capacitance. Its symbol is C and it has units of farads (F), in honor of Michael Faraday, a 19th century English scientist who did early work in electromagnetism. By definition, if a total charge of 1 coulomb is associated with a potential of 1 volt across the plates, then the capacitance is 1 farad.

1 farad ≡ 1 coulomb / 1 volt - - (8.1)

or more generally,

$$C = \frac { Q } { P }$$

(8.2)

Where

C is the capacitance in farads, Q is the charge in coulombs,

V is the voltage in volts.

From Equation 8.2 we can see that, for any given voltage, the greater the capacitance, the greater the amount of charge that can be stored. We can also see that, given a certain size capacitor, the greater the voltage, the greater the charge that is stored. These observations relate directly to the amount of energy that can be stored in a capacitor.

---


# PDF Page 262

Unsurprisingly, the energy stored in capacitor is proportional to the capacitance. It is also proportional to the square of the voltage across the capacitor.

$$W = \frac { 1 } { 2 } C V ^ 2$$

(8.3)

Where W is the energy in joules, C is the capacitance in farads, V is the voltage in volts.

The basic capacitor consists of two conducting plates separated by an insulator, or dielectric. This material can be air or made from a variety of different materials such as plastics and ceramics. This is depicted in Figure 8.2.

Figure 8.2

Components of a generic capacitor.

For practical capacitors, the plates may be stacked alternately or even made of foil and formed into a rolled tube. However it is constructed, the characteristics of the dielectric will play a major role in the performance of the device, as we shall see.

In general, capacitance increases directly with plate area, A, and inversely with plate separation distance, d. Further, it is also proportional to a physical characteristic of the dielectric; the permittivity, ε. Thus, capacitance is equal to:

$$C = c \frac { d } { d }$$

(8.4)

Where

C is the capacitance in farads, A is the plate area in square meters, d is the plate separation distance in meters, ε is permittivity of the dielectric between the plates.

It should be noted that the effective plate area is somewhat larger than the precise physical area of the plates. This is due to a phenomenon called fringing. Essentially, the electric field lines bulge outward at the plate edges rather than maintain uniform parallel orientation. This is illustrated in Figure 8.3

---


# PDF Page 263

From Equation 8.4 it is obvious that the permittivity of the dielectric plays a major role in determining the volumetric efficiency of the capacitor, in other words, the amount of capacitance that can be packed into a given sized component. Some dielectrics are notably more efficient than others. To make comparisons easier, relative permittivity is often used, that is, the ratio of the dielectric's permittivity to that of a vacuum,  $\varepsilon _ 0$ .

Figure 8.3 Capacitor electric field with fringing.

A table of relative permittivity for a variety of dielectrics is shown in Figure 8.4. A number of common dielectrics, such as various poly plastic films and mica, exhibit permittivities two to six times that of air, but there are also ceramic dielectrics whose dielectrics are hundreds to thousands of times that of air.

| Material                | Relative permittivity, ε r = ε/ε0 | Figure 8.4                                                  |
|-------------------------|-----------------------------------|-------------------------------------------------------------|
| Vacuum                  | 1 (ε 0 =8.85E−12 farads/meter)    | Relative permittivity of various                            |
| Air                     | 1.00058986 (at STP)               | dielectrics. Data derived from Wikipedia and other sources. |
| PTFE/Teflon             | 2.1                               |                                                             |
| Polyethylene/XLPE       | 2.25                              |                                                             |
| Polyimide               | 3.4                               |                                                             |
| Polypropylene           | 2.2–2.36                          |                                                             |
| Polystyrene             | 2.4–2.7                           |                                                             |
| Polyester (Mylar)       | 3.1                               |                                                             |
| Paper                   | 1.4                               |                                                             |
| Mica                    | 3–6                               |                                                             |
| Silicon dioxide         | 3.9                               |                                                             |
| Rubber                  | 7                                 |                                                             |
| Diamond                 | 5.5–10                            |                                                             |
| Silicon                 | 11.68                             |                                                             |
| Titanium dioxide        | 86–173                            |                                                             |
| Strontium titanate      | 310                               |                                                             |
| Calcium copper titanate | >250,000                          |                                                             |

At quick glance, it might seem that choosing the dielectric with the highest permittivity would be the best choice but this is not necessarily the case. There are several other factors that go into this decision including temperature stability, leakage resistance (effective parallel resistance), ESR (equivalent series resistance) and breakdown strength. For an ideal capacitor, leakage resistance would be infinite and ESR would be zero.

Unlike resistors, capacitors do not have maximum power dissipation ratings. Instead, they have maximum voltage ratings. The breakdown strength of the dielectric will

---


# PDF Page 264

set an upper limit on how large of a voltage may be placed across a capacitor before it is damaged. Breakdown strength is measured in volts per unit distance, thus, the closer the plates, the less voltage the capacitor can withstand. For example, halving the plate distance doubles the capacitance but also halves its voltage rating. Figure 8.5 lists the breakdown strengths of a variety of different dielectrics. Comparing the tables of Figures 8.4 and 8.5 hints at the complexity of the situation. For instance, consider polystyrene versus polypropylene. Polystyrene offers modestly increased permittivity yet polypropylene has a considerable advantage in terms of breakdown strength. As a consequence, the plates can be placed much closer together when using polypropylene while achieving the same voltage rating as a capacitor using polystyrene. Therefore, the polypropylene capacitor will require less volume for the same capacitance. As an added benefit, polypropylene exhibits high temperature stability and low moisture absorption, among other characteristics. Comparing polypropylene to polyester, we find that polyester's improved permittivity along with a similar breakdown strength yields improved volumetric efficiency over polypropylene. Unfortunately, polyester suffers from greater temperature dependence.

| Substance                      | Breakdown Strength (kV/mm) | Figure 8.5 Dielectric strength of various dielectrics. Data derived from Wikipedia and other sources.c |
|--------------------------------|----------------------------|--------------------------------------------------------------------------------------------------------|
| Air                            | 3.0                        |                                                                                                        |
| Borosilicate glass             | 20–40                      |                                                                                                        |
| PTFE (Teflon, insulating film) | 60–173                     |                                                                                                        |
| Polyethylene                   | 19–160                     |                                                                                                        |
| Polypropylene                  | 650                        |                                                                                                        |
| Polystyrene                    | 19.7                       |                                                                                                        |
| PEEK (Polyether ether ketone)  | 23                         |                                                                                                        |
| Polyester (Mylar)              | 580                        |                                                                                                        |
| Neoprene rubber                | 15.7–26.7                  |                                                                                                        |
| Distilled water                | 65–70                      |                                                                                                        |
| Waxed paper                    | 40–60                      |                                                                                                        |
| Mica                           | 118                        |                                                                                                        |
| Diamond                        | 2,000                      |                                                                                                        |
| PZT (ceramic)                  | 10–25                      |                                                                                                        |

## Capacitor Styles and Packaging

Capacitors are available in a wide range of capacitance values, from just a few picofarads to well in excess of a farad, a range of over 1012. Unlike resistors, whose physical size relates to their power rating and not their resistance value, the physical size of a capacitor is related to both its capacitance and its voltage rating (a

---


# PDF Page 265

consequence of Equation 8.4. Modest surface mount capacitors can be quite small while the power supply filter capacitors commonly used in consumer electronics devices such as an audio amplifier can be considerably larger than a D cell battery. A sampling of capacitors is shown in Figure 8.6.

Figure 8.6 A variety of capacitor styles and packages.

Toward the front and left side of the photo are a variety of plastic film capacitors. The disk-shaped capacitor uses a ceramic dielectric. The small square device toward the front is a surface mount capacitor, and to its right is a teardrop-shaped tantalum capacitor, commonly used for power supply bypass applications in electronic circuits. The medium sized capacitor to the right with folded leads is a paper capacitor, at one time very popular in audio circuitry. A number of capacitors have a crimp ring at one side, including the large device with screw terminals. These are aluminum electrolytic capacitors. These devices tend to exhibit high volumetric efficiency but generally do not offer top performance in other areas such as absolute accuracy and leakage current. They usually are polarized, meaning that the leads must match the polarity of the applied voltage. Inserting them into a circuit backwards can result in catastrophic failure. The polarity is usually identified by a series of minus signs and/or a stripe that indicates the negative lead. Tantalum capacitors are also polarized but are typically denoted with a plus sign next to the positive lead. A variable capacitor used for tuning radios is shown in Figure 8.7. One set of plates is fixed to the frame while an intersecting set of plates is affixed to a shaft. Rotating the shaft changes the amount of plate area that overlaps, and thus changes the capacitance.

For large capacitors, the capacitance value and voltage rating are usually printed directly on the case. Some capacitors use “MFD” which stands for “microfarads”. While a capacitor color code exists, rather like the resistor color code, it has generally fallen out of favor. For smaller capacitors a numeric code is used that echoes the color code. Typically it consists of a three digit number such as “152”.

Figure 8.7

A variable capacitor.

Figure 8.8

Capacitor schematic symbols (top-bottom): non-polarized, polarized, variable.

---


# PDF Page 266

The first two digits are the precision portion and the third digit is the power of ten multiplier. The result is in picofarads. Thus, 152 is 1500 pf.

The schematic symbols for capacitors are shown in Figure 8.8. There are three symbols in wide use. The first symbol, using two parallel lines to echo the two plates, is for standard non-polarized capacitors. The second symbol represents polarized capacitors. In this variant, the positive lead is drawn with a straight line for that plate and often denoted with a plus sign. The negative terminal is drawn with a curved line. The third symbol is used for variable capacitors and is drawn with an arrow through it, rather like a rheostat.

In order to obtain accurate measurements of capacitors, an LCR meter, such as the one shown in Figure 8.9, may be used. These devices are designed to measure the three common passive electrical components: resistors, capacitors and inductors19 . Unlike a simple digital multimeter, an LCR meter can also measure the values at various AC frequencies instead of just DC, and also determine secondary characteristics such as equivalent series resistance and effective parallel leakage resistance.

## Capacitor Data Sheet

A portion of a typical capacitor data sheet is shown in Figure 8.10. This is for a series of through-hole style metallized film capacitors using polypropylene for the dielectric. First we see a listing of general features. For starters, we find that the capacitors use a flame retardant epoxy coating and are also RoHS compliant. We then move to a set of electrical performance specifications. For example, we see that this series is available in two variants, one rated at 800 volts DC and the other rated at 1600 volts DC. Further, tolerance is available as either ±3% or ±5%. Dissipation factor (tan δ) is a measure of particular importance for AC operation and is proportional to the ESR (equivalent series resistance, ideally 0), smaller being better. The insulation resistance indicates the value of an effective parallel leakage resistance (higher is better), here, some 30,000 MΩ. Finally, we see physical size data, essential for printed circuit board layouts.

## Capacitors in Series and in Parallel

Multiple capacitors placed in series and/or parallel do not behave in the same manner as resistors. Placing capacitors in parallel increases overall plate area, and thus increases capacitance, as indicated by Equation 8.4. Therefore capacitors in parallel add in value, behaving like resistors in series. In contrast, when capacitors are placed in series, it is as if the plate distance has increased, thus decreasing capacitance. Therefore capacitors in series behave like resistors in parallel. Their value is found via the reciprocal of summed reciprocals or the product-sum rule.

Figure 8.9

An LCR meter, designed to read capacitance, resistance and inductance.

ECISION" () () • • • •

<span id="page-265-0"></span>

19 Inductors are the subject of the next chapter.

---


# PDF Page 267

## Panasonic

## Plastic Film Capacitors

## Metallized Polypropylene

## Film Capacitor

Figure 8.10

## Series : ECWH(A)

Capacitor data sheet.

Courtesy of Panasonic

Non-inductive construction using metallized polypropylene film

with flame retardant epoxy resin coating

## Features

• Small size  
• Excellent electrical characteristics  
• Low loss  
• Low Hum Sound Noise  
• Flame retardant epoxy resin coating  
• RoHS directive compliant

## Recommended applications

• General resonance circuit

## Specifications

| Category temp. range                         | – 40 °C to +105 °C                                  |                       |
|----------------------------------------------|-----------------------------------------------------|-----------------------|
| (Including temperature-rise on unit surface) |                                                     |                       |
| Rated voltage                                | 800 V.DC                                            | 1600 V.DC             |
| Capacitance range                            | 0.010 μF to 0.047 μF                                | 0.0010 μF to 0.047 μF |
| Capacitance tolerance                        | ±3 %(H)                                             | ±3 %(H), ±5 %(J)      |
| Dissipation factor (tan \delta)              | tan \delta \leq0.1 % ( 20 °C, 1 kHz )               |                       |
| Withstand voltage                            | Between terminals : Rated volt. (V.DC)× 150 %, 60 s |                       |
| Insulation resistance (IR)                   | IR \geq 30000 M\Omega (20 °C, 500                   | V.DC, 60 s)           |

\* In case of applying voltage in alternating current (50 Hz or 60 Hz sine wave) to a capacitor with DC rated voltage,

please refer to the page of "Permissible voltage (R.M.S) in alternating current corresponding to DC rated voltage".

## Dimensions

| Straight | rimped lead | Crimped lead | Cut lead   |
|----------|-------------|--------------|------------|
| ma       | (Suffix B)  | (Suffix Q)   | (Suffix C) |
| L max    |             |              |            |
| Marking  |             |              |            |

steel-wire Unit : mm

## Example 8.1

Figure 8.11

Find the equivalent capacitance of the network shown in Figure 8.11.

Circuit for Example 8.1.

These capacitors are all in parallel, and thus, the equivalent value is the sum of the three capacitances:

| \$C _ { T o t a l } = C _ 1 + C _ 2 + C _ 3\$                                        | 1 uF | 100 nF | 560 nF |
|--------------------------------------------------------------------------------------|------|--------|--------|
| CTotal = 1μ F+100 nF+560 nF \$C _ { T o t a l } = 1 . 6 6 \, \mu \mathrm { ~ F ~ }\$ |      |        |        |

---


# PDF Page 268

## Example 8.2

Find the equivalent capacitance of the network shown in Figure 8.12.

In this circuit, we find that the left and middle capacitors are in parallel.

This combination is in series with the capacitor to the right:

Cleft = C1+C2 4 Cleft = 3.3μF+.7μF  $C _ { \text { l e n } } = 8 \mu \text { F }$ 

Figure 8.12 Circuit for Example 8.2.

CTotal = C+C CleftC3 CTotal = 8F+16F 8μ F16μ F  $C _ { T o t a l } \approx 5 . 3 3 \, \mu \mathrm { ~ F ~ }$ 

16 uF II .7 uF

If a circuit contains nothing but a voltage source in parallel with a group of capacitors, the voltage will be the same across all of the capacitors, just as it is in a resistive parallel circuit. If the circuit instead consists of multiple capacitors that are in series with a voltage source, as shown in Figure 8.13, the voltage will divide between them in inverse proportion. In other words, the larger the capacitance, the smaller its share of the applied voltage. The voltages can also be found by first determining the series equivalent capacitance. The total charge may then be determined using the applied voltage. Finally, the individual voltages are computed from Equation 8.2, V = Q/C, where Q is the total charge and C is the capacitance of interest. This is illustrated in the following example.

Figure 8.13 A simple capacitors-only series circuit. C1

## Example 8.3

Find the voltages across the capacitors in Figure 8.14.

The first step is to determine the total capacitance. As these are in series, we can use the reciprocal rule:

CTotal = 1 1 1 1 C1 + C2 + C CTotal = 1 1 1 2μ F + 4μ F + 8μ F -

$$C _ { T o t a l } \approx 1 . 1 4 3 \, \mu \mathrm { ~ F ~ }$$

Figure 8.14 Circuit for Example 8.3. 2 uF

---


# PDF Page 269

From here we determine the total charge:

Q = V C Q = 12 V1.143μ F Q = 13.71μC

Charge is constant across all of the series capacitors, therefore:

$$V _ { 2 A C } = \frac { Q } { C }$$

V2uF = 13.71μC 2F  $V _ { 2 u F } = 6 . 8 5 5 \text { V }$ 

V4uF = Q C V4uF = 13.71μC 4μ F  $V _ { \text { A u F } } = 3 . 4 2 7 \text { V }$ 

V8uF = Q C V8uF = 13.71μC 8μ F  $V _ { \text { g a F } } = 1 . 7 1 4 \text { V }$ 

The sum of the three voltages is 12 volts (within rounding error) and verifies KVL as expected.

## A Practical Tip

While it may be tempting to try, do not attempt to verify the operation of Example 8.3 in the laboratory using a standard DMM. The reason is because the internal resistance of a typical digital voltmeter is many orders of magnitude lower than the leakage resistance of the capacitors. As a result, charge will be transferred to the meter, ruining the measurement. It would be akin to trying to measure the voltages across a string of resistors, each in excess of 100 MΩ, with a meter whose internal resistance is 1 MΩ. The meter's resistance dominates the parallel combination and causes excessive loading which ruins the measurement. A special sort of voltmeter, an electrostatic voltmeter or electrometer, is needed for these types of measurements. These are sometimes referred to as non-charge transfer meters.

---


# PDF Page 270

## Current-Voltage Relationship

The fundamental current-voltage relationship of a capacitor is not the same as that of resistors. Capacitors do not so much resist current; it is more productive to think in terms of them reacting to it. The current through a capacitor is equal to the capacitance times the rate of change of the capacitor voltage with respect to time (i.e., its slope). That is, the value of the voltage is not important, but rather how quickly the voltage is changing. Given a fixed voltage, the capacitor current is zero and thus the capacitor behaves like an open. If the voltage is changing rapidly, the current will be high and the capacitor behaves more like a short. Expressed as a formula:

$$i = C \frac { d v } { d t }$$

(8.5)

Where i is the current flowing through the capacitor, C is the capacitance, dv/dt is the rate of change of capacitor voltage with respect to time.

A particularly useful form of Equation 8.5 is:

$$\frac { d v } { d t } = \frac { i } { C }$$

(8.6) -

An alternate way of looking at Equation 8.5 indicates that if a capacitor is fed by a constant current source, the voltage will rise at a constant rate (dv/dt). It is continuously depositing charge on the plates of the capacitor at a rate of I, which is equivalent to Q/t. As long as the current is present, feeding the capacitor, the voltage across the capacitor will continue to rise. A good analogy is if we had a pipe pouring water into a tank, with the tank's level continuing to rise. This process of depositing charge on the plates is referred to as charging the capacitor. For example, considering the circuit in Figure 8.15, we see a current source feeding a single capacitor. If we were to plot the capacitor's voltage over time, we would see something like the graph of Figure 8.16.

Figure 8.15

Capacitor with current source.

c

Figure 8.16

Capacitor voltage versus time.

---


# PDF Page 271

As time progresses, the voltage across the capacitor increases with a positive polarity from top to bottom. With a theoretically perfect capacitor and source, this would continue forever, or until the current source was turned off. In reality, this line would either begin to deflect horizontally as the source reached its limits, or the capacitor would fail once its breakdown voltage was reached. The slope of this line is dictated by the size of the current source and the capacitance.

Example 8.4

Determine the rate of change of voltage across the capacitor in the circuit of Figure 8.17. Also determine the capacitor's voltage 10 milliseconds after power is switched on.

Figure 8.17 Circuit for Example 8.4.

First, note the direction of the current source. This will produce a negative voltage across the capacitor from top to bottom. The rate of change is:

5 A ( ) 30 nF

dv = i dv = −5μ A dt 30 nF  $\frac { d \nu } { r } \approx - 1 6 6 . 7$  volts per second dt

Thus, for every second, the voltage rises another −166.7 volts. Assuming it is completely uncharged when power is applied, after 10 milliseconds it will have risen to −166.7 V/s times 10 ms, or −1.667 volts.

Equation 8.6 provides considerable insight into the behavior of capacitors. As just noted, if a capacitor is driven by a fixed current source, the voltage across it rises at the constant rate of i/C. There is a limit to how quickly the voltage across the capacitor can change. An instantaneous change means that dv/dt is infinite, and thus, the current driving the capacitor would also have to be infinite (an impossibility). This is not an issue with resistors, which obey Ohm's law, but it is a limitation of capacitors. Therefore we can state a particularly important characteristic of capacitors:

The voltage across a capacitor cannot change instantaneously. (8.7)

This observation will be key to understanding the operation of capacitors in DC circuits.

---


# PDF Page 272

## 8.3 Initial and Steady-State Analysis of RC Circuits

When analyzing resistor-capacitor circuits, always remember that capacitor voltage cannot change instantaneously. If we assume that a capacitor in a circuit is not initially charged, then its voltage must be zero. The instant the circuit is energized, the capacitor voltage must still be zero. If there is no voltage across the device, then it is behaving like a short circuit. We call this the initial state. Thus, we have our first rule regarding RC circuits:

For DC analysis, initially capacitors appear as shorts.

(8.8)

Consider the circuit of Figure 8.18. Assume that  $C _ { l }$  and  $C _ { 2 }$  are initially uncharged and there is no voltage across them.

Figure 8.18

A basic resistor-capacitor (RC) circuit.

The instant power is applied, the two capacitors appear as short circuits. If we redraw the circuit for this instant in time, we arrive at the equivalent circuit shown in Figure 8.19.

Figure 8.19

A basic RC circuit, initial state.

Given this equivalent, we can see that shorting  $C _ { 2 }$  places  $R _ { 2 }$  and  $R _ { 3 }$  in parallel, however, they are both shorted out by  $C _ { I }$ . This leaves only  $R _ { l }$  left in the circuit along with the source, E. At this point, currents will begin to flow, and thus begin charging up the capacitors. As the capacitor voltages rise, the current will begin to decrease, and eventually the capacitors will stop charging. At that point no further current will be flowing, and thus the capacitor will behave like an open. We call this the steadystate condition and we can state our second rule:

At steady-state, capacitors appear as opens.

(8.9)

---


# PDF Page 273

Continuing with the example, at steady-state both capacitors behave as opens. This is shown in Figure 8.20. This leaves  $E$  to drop across  $R _ { I }$  and  $R _ { 2 }$ . This will create a simple voltage divider. The steady-state voltage across  $C _ { l }$  will equal that of  $R _ { 2 }$ . As  $C _ { 2 }$  is also open, the voltage across  $R _ { 3 }$  will be zero while the voltage across  $C _ { 2 }$  will be the same as that across R2.

Figure 8.20 A basic RC circuit, steady-state.

In reality, practical capacitors can be thought of as an ideal capacitance in parallel with a very large (leakage) resistance, so there will be a limit to this performance.

Example 8.5

Given the circuit of Figure 8.21, find the voltage across the 6 kΩ resistor for both the initial and steady-state conditions assuming the capacitor is initially uncharged.

For the initial state the capacitor is treated as a short. The initial state equivalent circuit is drawn below in Figure 8.22. Immediately apparent is the parallel connection between the 6 kΩ and 3 kΩ resistors. This combination is equivalent to 2 kΩ. Therefore, we can perform a voltage divider to find the potential across the 6 kΩ (i.e., the 2 kΩ combo).

Circuit for Example 8.4. Figure 8.21 1 k 10 uF

24 6

Figure 8.22

Circuit of Figure 8.20, initial state.

V6k = E R+R Rx

V6k = 24 V 2 kΩ+1 kΩ 2 kΩ

$$V _ { 6 k } = 1 6 \text { V }$$

For the steady-state condition the capacitor will be fully charged, its current will be zero, and we treat it as an open. The steady-state equivalent circuit is

---


# PDF Page 274

drawn below in Figure 8.23.

Figure 8.23

Circuit of Figure 8.20, steadystate.

The 3 kΩ resistor is now out of the picture, leaving us with the 6 kΩ in series with the 1 kΩ resistor. Once again, a voltage divider may be used to determine the voltage across the 6 kΩ.

V6k = E Rx+Ry Rx V6k = 24 V 6k Ω+1 kΩ 6k Ω V6k = 20.57V

## 8.4 Transient Response of RC Circuits

The question remains, “What happens between the time the circuit is powered up and when it reaches steady-state?” This is known as the transient response. Consider the circuit shown in Figure 8.24. Note the use of a voltage source rather than a fixed current source, as examined earlier.

The key to the analysis is to remember that capacitor voltage cannot change instantaneously. Assuming the capacitor is uncharged, the instant power is applied, the capacitor voltage must be zero. Therefore all of the source voltage drops across the resistor. This creates the initial current, and this current starts to charge the capacitor (the initial rate being equal to i/C as dictated by Equation 8.6). According to Kirchhoff's voltage law, as the capacitor voltage begins to increase, the resistor voltage must decrease because the sum of the two must equal the fixed source voltage. This means that the circulating current must also decrease. This, in turn, means that the rate of capacitor voltage increase begins to slow. As the capacitor voltage continues to increase, less voltage is available for the resistor, causing further reductions in current, and a further slowing of the rate of capacitor voltage change. Eventually, the capacitor voltage will be nearly equal to the source voltage. This will result in a very small potential across the resistor and an equally small current, slowing subsequent capacitor voltage increases to a near standstill. Theoretically, the capacitor voltage approaches the source voltage but never quite equals it. Similarly, the current drops to near zero, but never completely turns off. This is illustrated in Figure 8.25.

Figure 8.24

A simple RC circuit.

---


# PDF Page 275

## Normalized Charge/Discharge Curves

100

Percent of Maximum

|                | 4 | 5 |
|----------------|---|---|
| Time Constants |   |   |

The dashed red line represents the initial rate of change of capacitor voltage. This trajectory is what would be expected if an ideal current source drove the capacitor, as in Example 8.4. As noted previously, the rate of voltage change versus times is equal to i/C, and therefore in this case, E/RC. If the initial rate of change were to continue unabated, the source voltage, E, would be reached in RC seconds. Consequently, RC is referred to as the charge time constant and is denoted by τ (Greek letter tau). Thus,

Time constant,  $\tau = R C$ 

(8.10)

As noted, once the capacitor begins to charge, the current begins to decrease and the capacitor voltage curve begins to fall away from the initial trajectory. The solid red curve represents the capacitor voltage. Notice that after five time constants the capacitor is nearly fully charged and the circuit is considered to be in steady-state (i.e., the capacitor behaves as an open).

Steady-state is reached in approximately five time constants. (8.11)

---


# PDF Page 276

This sort of recursively dependent operation is characteristic of exponential functions. The equation for the capacitor's voltage charging curve is:

$$V _ C ( t ) = E \left ( 1 - \epsilon ^ { - \frac { t } { t } } \right ) \quad ( 8 . 1 2 )$$

Where  $V _ { C } ( t )$  is the capacitor voltage at time  $t ,$  E is the source voltage, t is the time of interest, τ is the time constant,  $\varepsilon$  (also written  $e )$  is the base of natural logarithms, approximately 2.718.

The dashed blue line shows the initial slope of current change. The solid blue curve shows the circulating current (and by extension of Ohm's law, the resistor voltage). The equation for this curve, which follows the general shape  $\varepsilon ^ { - t }$  , is:

and  $I ( t ) = \frac { E } { R } \epsilon ^ { - \frac { t } { 2 } } \quad ( 8 . 1 3 )$ 

8.1  $V _ R ( t ) = E \epsilon ^ { - \frac { t } { t } } \quad ( 8 . 1 4 )$ 

Once power is removed or bypassed, the stored charge on the capacitor will dissipate through any associated resistor(s) creating a discharge current which will end with the capacitor voltage drained back to zero. During the discharge phase, both the capacitor's voltage and current will follow the solid blue curve; Equations 8.13 and 8.14 being appropriate. The discharge time constant may be different from the charge times constant, depending on the associated resistances.

A precise derivation of the exponential charge/discharge equations is given in Appendix C.

## Example 8.6

| Given the circuit of Figure 8.26, assume the switch is closed at time t = 0.                                                                                                                                                                        | Figure 8.26 Circuit for Example 8.6. |        |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|--------|
| Determine the charging time constant, the amount of time after the switch is closed before the circuit reaches steady-state, and the capacitor voltage at t = 0, t = 50 milliseconds and t = 1 second. Assume the capacitor is initially uncharged. |                                      | 50 k m |
|                                                                                                                                                                                                                                                     | 100                                  | 2 uF   |

First, the time constant:

$$\tau = R C
\tau = 5 0 \, \mathrm { k } \, \Omega 2 \, \mu \mathrm { F }
\tau = 1 0 0 \, \mathrm { m s }$$

---


# PDF Page 277

Steady-state will be reached in five time constants, or 500 milliseconds. Therefore we know that  $V _ { C } ( 0 ) = 0$  volts and  $V _ { C } ( 1 ) = 1 0 0$  volts. To find  $V _ { C } ( 5 0$  ms) we simply solve Equation 8.12.

$$V _ C ( t ) = E \left ( 1 - \epsilon ^ { - \frac { t } { \tau } } \right )
V _ C ( 5 0 \text { m s } ) = 1 0 0 \text { V } \left [ 1 - \epsilon ^ { - 1 0 0 \text { m s } } \right ]
V _ { c } ( 5 0 \, \mathrm { m s } ) \approx 3 9 . 3 5 \, \mathrm { V }$$

This value can also be determined graphically from Figure 8.25. The time of 50 milliseconds represents one-half time constant. Find this value on the horizontal axis and then track straight up to the solid red curve that represents the charging capacitor voltage. The point of intersection is at approximately 40% of the maximum value on the vertical axis. The maximum value here is the source voltage of 100 volts. Therefore the capacitor will have reached approximately 40% of 100 volts, or just about 40 volts.

## Computer Simulation

The circuit of Figure 8.26 is entered into a simulator, as shown in Figure 8.27. In order to reflect the notion of a time-varying circuit with a switch, the 100 volt DC voltage source has been replaced with a rectangular pulse voltage source. This source starts at 0 volts and then immediately steps up to 100 volts. It stays at this level for 500 milliseconds before dropping back to 0 volts.

Figure 8.27

Circuit of Figure 8.26 in a simulator.

500

A transient (i.e., time domain) simulation is run, plotting the capacitor voltage over time for the first 500 milliseconds. This is seen in Figure 8.28. There are several items to note here. First, we see that the overall shape perfectly echoes the generic curve presented in Figure 8.25. Second, we see that after the predicted five time constants, or 500 milliseconds, the capacitor voltage has plateaued, indicating

---


# PDF Page 278

steady-state. Third, at steady-state the capacitor voltage has virtually reached the maximum value set be the source, or 100 volts. Finally, at 50 milliseconds, we see that the capacitor voltage has reached roughly 40 volts, just as predicted.

File Edit View Tools Analysis Graphs • 3 | | || | u||| | | | | இ Transient Analysis RC Network Capacitor Voltage Figure 8.28 Simulation results for the circuit of Figure 8.25. \$2 200m 300m Time (S) 400m 500m 1.

As mentioned previously, it is possible for a circuit to have different charge and discharge time constants. This could occur if a switch introduces or removes component(s) between the charge versus discharge phases. Further, because the capacitor is discharging, its current direction will be opposite to that of the charging current. KVL still must be satisfied, but because the capacitor is now behaving as a source, the magnitude of the discharge resistance's voltage must equal the capacitor voltage magnitude. Therefore, its curve will take the same shape (the solid blue curve of Figure 8.25). These issues will be illustrated in the following example.

Example 8.7

| For the circuit of Figure 8.29, assume the capacitor is initially uncharged.                                  | Figure 8.29 Circuit for Example 8.7. |
|---------------------------------------------------------------------------------------------------------------|--------------------------------------|
| At time t = 0 the switch contacts position 1. The switch is thrown to position 2 at time t = 50 milliseconds. | 20 k                                 |

Determine the charging time constant, the amount of time after the switch is closed before the circuit reaches steady-state, the maximum charging and discharging currents, and the capacitor voltage at t = 0, t = 50 milliseconds, t = 90 milliseconds, and t = 1 second. 12 V 20 k 20 n

---


# PDF Page 279

We begin with the charge time constant:

τch= RC τcharge = 20 kΩ220 nF arge τcharge = 4.4 ms

Steady-state will be reached in 5 times 4.4 milliseconds, or 22 milliseconds. The capacitor is initially uncharged, so VC(0) = 0 volts. As the capacitor will have reached steady-state in 22 milliseconds,  $V _ { C } ( 5 0 ~ \mathrm { m s } ) = 1 2$  volts. The maximum charging current will occur at t = 0 when all of the 12 volt source drops across the 20 kΩ resistor, or 600 μamps, flowing left to right.

At 50 milliseconds the switch is thrown to position 2. The 12 volt source and 20 kΩ resistor are no longer engaged. At this point the capacitor has 12 volts across it, positive to negative, top to bottom. As the capacitor voltage cannot change instantaneously, the capacitor now acts as a voltage source and discharges through the 120 kΩ resistor. Note that the discharge current is flowing counterclockwise, the opposite of the charging current. The discharge time constant is:

 $\tau _ { d i s c h a r g e } = R C$  τdischarge = 120 kΩ 220 nF  $\tau _ { d i s c h a r g e } = 2 6 . 4 \text { m s }$ 

The capacitor will fully discharge down to 0 volts in 5 time constants, or some 132 milliseconds after the switch is thrown to position 2. Thus steadystate occurs at t = 182 milliseconds. The maximum discharge current occurs the instant the switch is thrown to position 2 when all of the capacitor's 12 volts drops across the 120 kΩ resistor, yielding 100 μamps, flowing top to bottom.

Clearly, at t = 90 milliseconds the capacitor is in the discharge phase. The capacitor's voltage and current during the discharge phase follow the solid blue curve of Figure 8.25. The elapsed time for discharge is 90 milliseconds minus 50 milliseconds, or 40 milliseconds net. We can use a slight variation on Equation 8.14 to find the capacitor voltage at this time.

V C (t) = E ϵ − t τ 40ms  $V _ C ( 4 0 \text { m s } ) = 1 2 \text { V } - \epsilon ^ { - 2 6 4 \text { m s } }$   $V _ C ( 4 0 \text { m s } ) \approx 2 . 6 3 7 \text { V }$ 

The shape of the capacitor's voltage will appear somewhat like a rounded pulse, rising with a curve and then falling back to zero with a complementary curve (the red and then blue curves of Figure 8.25).

---


# PDF Page 280

Basic single resistor-capacitor circuits prove to be fairly easy to solve given a little practice, but what if a more complex circuit is used? In this situation the section feeding the capacitor may be simplified using Thévenin's theorem to determine the effective source voltage and charging resistance. The circuit then reverts back to a simple RC network which may be solved directly.

If power is interrupted before the capacitor is fully charged, the equations presented previously may be used to determine the precise voltage(s) and current(s) reached. The capacitor will then behave as a voltage source and begin to discharge, its voltage curve following the blue plot line of Figure 8.25, with its maximum voltage being what the capacitor charged to, not the associated driving voltage. The following example and simulations address these issues.

## Example 8.8

For this example we shall revisit the circuit of Example 8.5. The circuit is redrawn in Figure 8.30 for convenience. Assume the capacitor is initially uncharged.

Determine the charging time constant, the amount of time after the switch is closed before the circuit reaches steady-state, and the capacitor voltage at t = 0, 100 milliseconds, and 200 milliseconds. At 200 milliseconds, the switch is opened. Determine how long it takes for the capacitor to fully discharge and the voltage across the 6 kΩ resistor at t = 275 milliseconds (i.e., 75 milliseconds after the switch is opened).

Figure 8.30 Circuit for Example 8.8. 1 k M 10 uF

The first step is to determine the Thévenin equivalent driving the capacitor. If we remove the capacitor and determine the open circuit voltage at those points, we see that it is just a voltage divider between the 24 volt source, the 6 kΩ resistor and the 1 kΩ resistor (the 3 kΩ resistor has no current through it and thus produces no voltage drop). This works out to 20.57 volts. The Thévenin resistance will be 3 kΩ in series with 1 kΩ || 6 kΩ, or roughly 3.857 kΩ. The equivalent charging circuit is drawn in Figure 8.31.

| Figure 8.31 Thévenin equivalent for the circuit of Figure 8.30 driving                                                     |                |           |
|----------------------------------------------------------------------------------------------------------------------------|----------------|-----------|
| τcharge = RC τcharge = 3.857 kΩ10μ F τcharge = 38.57 ms                                                                    | the capacitor. |           |
|                                                                                                                            |                | 3.857 k V |
| Steady-state will be reached in 5 time constants, or 192.8 ms. Thus, we                                                    | 20.57          | uF        |
| know that \$V _ { C } ( 0 ) = 0\$ volts and \$V _ { C } ( 2 0 0 ~ \mathrm { m s } ) = 2 0 . 5 7\$ volts. For the capacitor |                |           |
| voltage at 100 milliseconds, we simply use the charge equation.                                                            |                |           |

---


# PDF Page 281

$$V _ C ( t ) = E \left ( 1 - \epsilon ^ { - \frac { t } { t } } \right )$$

00 ms

$$V _ { c } ( 1 0 0 \, \mathrm { m s } ) \approx 1 9 . 0 3 \, \mathrm { V }$$

For the discharge phase, we need to determine the time constant. With the voltage source removed, the capacitor will discharge through the now series combination of the 3 kΩ resistor and 6 kΩ resistor.

τdischare = 9k Ω10μ F discharge τdischarge = 90 ms

Steady-state will be reached 450 milliseconds later at t = 650 milliseconds. To find  $V _ { 6 k }$  at  $t = 2 7 5$  milliseconds, we can find the voltage across the capacitor and then perform a voltage divider between the 6 kΩ and 3 kΩ resistors. Remembering that t = 275 milliseconds is 75 milliseconds into the discharge phase, we have:

$$V _ C ( t ) = E \epsilon ^ { - \frac { t } { \tau } }
V _ C ( 7 5 \text { m s } ) = 2 0 . 5 7 \text { V } \left ( 1 - \epsilon ^ { - \frac { 5 5 \text { m m } } { 9 0 \text { m m } } } \right )
V _ C ( 7 5 \text { m s } ) \approx 8 . 9 4 \text { V }$$

Finally, this voltage splits between the 6 kΩ and 3 kΩ resistors. Using the voltage divider rule, we find:

V 6k = V C Rx+Ry Rx V6k = 8.94 V 6 kΩ+3kΩ 6 kΩ  $V _ { \text { 6 k } } = 5 . 9 6 \text { V }$ 

## Computer Simulation

In order to verify the analysis of Example 8.8, the circuit of Figure 8.30 is entered into a simulator, as shown in Figure 8.32. In place of a DC source, a pulse generator is used to mimic the on-off nature of the switch. This starts starts at zero volts and then immediately jumps up to 24 volts. It stays at this level for 200 milliseconds before returning back to zero. This is sufficient time to check whether or not the capacitor voltage has reached steady-state (predicted to take 192.8 milliseconds).

---


# PDF Page 282

hm 2 10uF 3 3kOhm

Figure 8.32 Circuit of Figure 8.30 in a simulator.

A transient analysis is run on this circuit, plotting the capacitor voltage (i.e., the difference between the node 2 and node 3 voltages). The result is shown in Figure 8.33. This plot confirms nicely the charge phase of the capacitor. After approximately 200 milliseconds, the voltage has leveled out at just over 20 volts, precisely as predicted.

|                                   | Analysis Graphs |   | - E | 8 |
|-----------------------------------|-----------------|---|-----|---|
| File Edit View Tools              |                 |   |     |   |
| D                                 | - -             | B |     |   |
| Transient Analysis Post Processor |                 |   |     |   |
| Capacitor Voltage (V2-V3)         |                 |   |     |   |

Figure 8.33 Simulation results for the charge phase of the circuit of Figure 8.30.

v(\$2)-v(S3) Som 100m Time (S) 150m 200m

What about the discharge phase? In order to investigate that portion, the simulation circuit is modified. The pulse voltage source is disconnected from the remainder of the circuit, just as it would be if the switch in Figure 8.30 had been opened again. Also, the capacitor is modified to have an initial voltage of 20.57 volts, the precise value at had reached after it attained steady-state. A second transient analysis is run,

---


# PDF Page 283

again plotting the capacitor voltage. The results of this simulation are shown in Figure 8.34. It is worth noting that the time axis is relative to the switch being opened, not the original timing. That is, the horizontal origin of 0 milliseconds corresponds to t = 200 milliseconds.

• File Edit View Tools Analysis Graphs • • 8 이터도허이 지터리의 비티리시디 비이취지 허 회뢰 » Transient Analysis Post Processor Capacitor Voltage (V2-V3)

Figure 8.34

Simulation results for the discharge phase of the circuit of Figure 8.30.

Tim e (S) 400m 500m

Note that the time required to reach the new steady-state value of zero volts has stretched out to some 450 milliseconds after the switch is opened, precisely as predicted.

At this point, a fair question to ask is, “Couldn't we leave the pulse source in place in order to investigate the discharge phase?” Although the pulse source does go back down to zero volts at t = 200 milliseconds, that's not the same as opening the switch back in Figure 8.30. If the source is still connected but producing zero volts, it becomes part of the Thévenin equivalent. As such, the 1 kΩ resistor is back in the circuit, producing a discharge time constant identical to the charge time constant.

To prove the point, the simulation is run again. The pulse remains at 24 volts for 200 milliseconds and then jumps down to zero, as before. The simulation time is extended out to 400 milliseconds total, enough to see both the charge and discharge phases. Further, instead of just plotting the capacitor voltage; the voltages of the source (blue trace, node 1), the 6 kΩ resistor (green trace, node 2) and the 3 kΩ resistor (red trace, node 5) are plotted. The results are shown in Figure 8.35.

---


# PDF Page 284

Analysis Graphs

File Edit View Tools ചികവ| || ചല||| Transient Analysis

= 0 8

|| | இ

Figure 8.35 Simulation results using pulse voltage source for discharge phase.

RC Transient Analysis

RC Transient A...

20 §3 \$ 1 §2

50m 100m 150m 200m Time (S) 250m 300m 350m 400m

The first item to note is that steady-state appears to be reached in just under 200 milliseconds for both the charge and discharge phases, as expected. Second, note that the node 2 voltage (green) minus the node 3 voltage (red) starts at zero and winds up at a little over 20 volts at 200 milliseconds. This is, of course, the capacitor voltage, but what is interesting here is that this plot shows how the voltage across the 3 kΩ resistor shrinks as the capacitor voltage grows, the sum equaling the node 2 voltage. This makes perfect sense because, as the capacitor voltage increases, the current through it must be decreasing, and as this same current is flowing through the 3 kΩ resistor, the resistor's voltage must also be decreasing due to Ohm's law.

The other interesting part of this plot is what happens at 200 milliseconds when the source goes back to zero. Note that the node 3 voltage immediately jumps to a negative value. This is because the voltage across the capacitor cannot change instantaneously. It must still have 20.57 volts across it the instant the source goes back to zero. In this situation, because the source is essentially a short, the capacitor winds up in series with the 3 kΩ resistor and the parallel combination of the 1 kΩ and 6 kΩ resistors, or about 857 Ω. Calculating the voltage divider between the 3 kΩ and 857 Ω resistors with 20.57 volt source shows the 3 kΩ resistor receiving approximately 16 volts. Further, the discharge current will be flowing out of the capacitor in a counterclockwise direction, meaning it flows from ground up through the 3 kΩ resistor. Thus, we expect node 3 to be at approximately −16 volts, which is precisely what the plot indicates. How cool is that?

What if we didn't wait for steady-state? How would these plots change? Essentially, the trajectories of the curves would not change. After all, how would the circuit “know” that the switch would open early or the pulse would flip prematurely?

---


# PDF Page 285

What happens is that the curves are followed to the point in time where the circuit is interrupted. From there, the next phase occurs with the present voltages as the starting points. To test this, the simulation is run yet again, but this time the source pulse width is shortened to just 50 milliseconds, well short of steady-state. The results of the simulation are shown in Figure 8.36.

File Edit View Tools 이이도ᄋ이 지리리이 (ᄐ터리시미 이빅회서 이

Transient Analysis Transient Analysis

Analysis Graphs E | 83 Figure 8.36 Simulation results for interrupted discharge phase using pulse voltage source.

RC Transient Analysis (50 ms pulse)

RC Transient A... \$3 \$1 \$2

50m 100m 150m Time (S) 200m 250m 300m

Comparing the plot of Figure 8.36 to that of Figure 8.35 shows that the two are identical up to 50 milliseconds. At that point, the input pulse returns to zero and the capacitor begins to discharge. The shapes and timings of the node 2 and node 3 voltages are the same as they were in Figure 8.35, however, the amplitudes are reduced. This is because the capacitor did not have time to reach the steady-state voltage of 20.57 volts. In fact, it only reaches about 14.94 volts using Equation 8.12. Applying the voltage divider on this potential as before shows that the 3 kΩ resistor should jump to approximately −11.6 volts, which is confirmed by the simulation.

## 8.5 Summary

The capacitor is a device that is used to store electric charge. Capacitance, C, is measured in farads, F. The idealized device consists of two conductive plates separated by some distance, that space being filled by an insulating dielectric. Capacitance is directly proportional to the plate area and the dielectric's permittivity, and inversely proportional to the plate distance. Another important characteristic of the dielectric is its breakdown strength. Along with the plate spacing, this will

---


# PDF Page 286

establish the capacitor's voltage rating. The permittivity will also help to determine the capacitor's volumetric efficiency, a measure of how much capacitance can be achieved within a given volume. Non-ideal parameters include the ESR, or equivalent series resistance, which is ideally zero; and the effective parallel leakage resistance, ideally infinity. Absolute accuracy, temperature stability and similar parameters round out the distinguishing features of one kind of capacitor against another. When placed in parallel, capacitors add in the same manner as resistors in series. When placed in series, capacitors behave like resistors in parallel.

Perhaps the most important operational characteristic regarding capacitors is that voltage across a capacitor cannot change instantaneously. It will take some finite amount of time before the charge on the capacitor builds, leading to a predictable rise in voltage across it. Because of this, for DC circuits capacitors initially behave like shorts, but after sufficient time has passed, they behave like opens. The amount of time required to reach steady-state is five time constants, where one time constant is defined as the product of the circuit's effective resistance and its capacitance. The current charge curve is of the shape ε −t . The current starts at a maximum and eventually approaches zero as time passes. The corresponding voltage shape is of the form 1−ε −t . Here, the capacitor's voltage starts at zero and rises to some maximum value. The capacitor's voltage discharge curve effectively is swapped compared to the charge curve (e.g. voltage follows ε −t ).

## Review Questions

1. What are the physical characteristics of capacitors and how do they affect capacitance?  
2. Define the voltage-current characteristic for capacitors.  
3. What is meant by a capacitor's volumetric efficiency?  
4. How do the permittivity and breakdown strength of the dielectric affect the overall capacitance and voltage rating?  
5. How do capacitors combine when placed in series and how do they combine when placed in parallel?  
6. Define the initial and steady-state behavior of capacitors.  
7. Define time constant for an RC circuit.  
8. Describe the charge and discharge characteristics of RC circuits.

---


# PDF Page 287

## 8.6 Exercises

## Analysis

1. For the circuit shown in Figure 8.37, determine the effective capacitance.

Figure 8.37

2. Determine the effective capacitance of the configuration shown in Figure 8.38.

1 u 50 00 nF 2 uF Figure 8.38

3. Given the capacitor network shown in Figure 8.39, determine the effective value.

3 uF 6 uF Figure 8.39

4. Determine the effective capacitance of network shown in Figure 8.40.

10 uF 30 uF 50 uF Figure 8.40

---


# PDF Page 288

5. Determine the voltage across each capacitor for the circuit shown in Figure 8.41.

10 uf

Figure 8.41

6. Determine the voltage across each capacitor for the circuit shown in Figure 8.42.

10 uF

Figure 8.42

7. Determine the initial voltage across each component for the circuit shown in Figure 8.43.

Figure 8.43

8. Given the network shown in Figure 8.43, determine the steady-state voltage across each component.

---


# PDF Page 289

9. For the circuit shown in Figure 8.44, determine the capacitor voltage 3 microseconds after the power is switched on.

nF

Figure 8.44

10. For the circuit shown in Figure 8.45, determine the capacitor voltage 5 seconds after the power is switched on.

100 uF Figure 8.45

11. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 8.46.

Figure 8.46

00 nF

12. For the circuit shown in Figure 8.46, determine the capacitor voltage and circulating current 20 microseconds and 100 milliseconds after the switch is thrown.  
13. Given the circuit shown in Figure 8.47, determine the capacitor voltage and circulating current 200 milliseconds and 10 seconds after the switch is thrown.

Figure 8.47

0 uF

---


# PDF Page 290

14. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 8.47.  
15. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 8.48, switch position 1.

Figure 8.48

16. Determine the charge and discharge time constants for the circuit shown in Figure 8.49.

Figure 8.49

17. Given the circuit shown in Figure 8.48, determine the capacitor voltage 10 milliseconds after the power is turned on. At this point, the switch is thrown to position 2. Determine how long it will take the capacitor to discharge to nearly zero volts.  
18. For the circuit shown in Figure 8.49, determine the capacitor voltage 400 microseconds after the power is turned on. At this point, the switch is thrown to position 2. Determine how long it will take the capacitor to discharge to nearly zero volts.  
19. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 8.50, switch position 1.

Figure 8.50

uF

---


# PDF Page 291

20. Given the circuit shown in Figure 8.50, determine the capacitor voltage 12 milliseconds after the power is turned on. At this point, the switch is thrown to position 2. Determine how long it will take the capacitor to discharge to nearly zero volts.

## Design

21. Given the circuit of Figure 8.46, determine a new resistor value such that steady-state is reached in 2 milliseconds.  
22. Given the circuit of Figure 8.47, determine a new resistor value such that steady-state is reached in 5 seconds.  
23. When an audio amplifier is turned on, the power surge can cause an audible pop from the loudspeaker. To prevent this, amplifiers often connect to the loudspeaker via a relay. The relay is energized to connect the loudspeaker once the output has settled, typically a few seconds after power is applied This delay may be created via an RC network. Suppose the driving circuit is 5 volts and the relay trips at 4 volts. Further, the associated charging resistance is 10 kΩ. Determine the capacitance required to achieve a 2 second delay time.

## Challenge

24. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 8.51.

## Figure 8.51

25. For the circuit shown in Figure 8.51, determine the capacitor voltage 1 second after the power is turned on. At this point, the switch is thrown to position 2. Determine how long it will take the capacitor to discharge to nearly zero volts.

---


# PDF Page 292

## Simulation

26. Perform a transient analysis to verify the time to steady-state of Figure 8.46 (problem 11).  
27. Perform a transient analysis to verify the time to steady-state of Figure 8.47 (problem 14).  
28. Use a transient analysis to verify the design of problem 21.  
29. Use a transient analysis to verify the design of problem 22.  
30. Use a transient analysis to verify the operation of the circuit shown in Figure 8.51 as specified in problem 25. You may wish to do this as two separate simulations, one for each switch position, with the second position using a pre-charged capacitor.

---


# PDF Page 293

## Notes

♫♫

---


# PDF Page 294

## 9 Inductors

## 9.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Describe the theoretical and practical aspects of inductor construction.  
• Describe the current-voltage characteristic behavior of inductors.  
• Utilize component data sheets to determine operating characteristics of inductors.  
• Determine the initial and steady-state equivalents of resistor-inductor networks.  
• Determine the initial and steady-state equivalents of resistor-capacitor-inductor networks.  
• Determine the transient response of basic RL networks.

## 9.1 Introduction

This chapter introduces our third passive device, the inductor. Inductors are fundamentally different from both resistors and capacitors in terms of their construction and their operation. Inductors do, however, share certain broad traits with capacitors. First, they are energy storage devices. In the case of the inductor, energy is stored in a magnetic field, similar to the case of the capacitor which utilizes an electric field. Further, in the ideal case, inductors do not dissipate power. Also like capacitors, when inductors are placed in DC circuits they are not ohmic, meaning that their current-voltage characteristic does not respond to Ohm's law. Instead, their currentvoltage characteristic is dynamic in nature. In some respects, though, their current-voltage behavior is opposite to the way in which capacitors behave, and thus they offer their own unique performance characteristics.

Inductors have a long history of use in electronic systems. In fact, one of the most common uses in the home is as an integral part of a typical loudspeaker system. They are used in modern switch-mode DC power supplies in products such as personal computers and televisions. In audio and communications systems they are used in filters and tuning circuits alongside capacitors. Like a capacitor, for any application that needs to smooth out a varying voltage, store energy or filter a signal; an inductor is a likely candidate.

Unfortunately, real-world inductors generally do not behave as close to their desired ideal operation as do realworld capacitors. The secondary effects of inductor construction limit their performance; perhaps the most notable factor being their potentially large equivalent series resistance. They are also susceptible to external magnetic fields which can introduce noise and interference, degrading signal quality. For these reasons, there are areas where, given a choice, capacitors would be preferred over inductors. But this is by no means a broad condemnation and there are areas where the use of inductors is essential. Beyond this, the very concept of inductance is important in that informs designers of the practical limits of performance of their circuits.

---


# PDF Page 295

The concept of electromagnetic induction was first discovered by English scientist Michael Faraday in the early 19th century. He noticed that if he wrapped two wires around an iron ring and introduced a current in one of them, then a transient (shortlived) current would appear in the second coil of wire. He noticed a similar effect when he slid a bar magnet through a wire coil. Around the same time, American Joseph Henry discovered much the same independently of Faraday and performed considerable research in this area. In his honor, the unit of inductance, the henry (abbreviated H), is named after him. The symbol for inductance is L, named after physicist Heinrich Emil Lenz. Inductors are commonly referred to as coils or chokes, for reasons that will be apparent shortly.

## 9.2 Inductance and Inductors

To begin, we need to examine the interrelation between electric current and magnetic fields in a conductor. When a current passes through a conductor, such as a wire, a magnetic field is created around the conductor that is proportional to the strength of the current. This is illustrated in Figure 9.1.

The magnetic field can be thought of as sets of concentric rings around the conductor, although for clarity only single loops are drawn in the Figure. The number of magnetic lines in a given area is known as the magnetic flux and is given the symbol Φ (the Greek letter phi). The unit of magnetic flux is the weber, Wb, named after Wilhelm Weber, a 19th century German physicist.

Figure 9.1 Magnetic field around a conductor.

Magnetic flux ≡ the number of magnetic lines enclosed in a given area. - (9.1)

Note that the magnetic field runs the length of the conductor. The direction of the field lines follows the right hand rule: if you grasp the wire with your right hand such that your thumb is pointing in the direction of conventional current flow, then your fingers wrap in the direction of the magnetic field. This rule is illustrated in Figure 9.2.

If we form the conductor into a loop, the field lines are corralled into the center of the loop. This is illustrated in Figure 9.3. In this diagram it can be seen that the lines effectively collect in the center, going into the page.

Figure 9.2 Right hand rule. Image source (modified)

---


# PDF Page 296

The enhancement effect can be magnified by adding more loops in tandem. This is known as a solenoid and is shown in Figure 9.4. It is the most basic form of an inductor.

The concentrating effect of the magnetic field is shown in Figure 9.5. In this figure, the coil is shown from the side, as a cross-section of the individual loops. The dots inside the conductors indicate that the current is flowing toward you, out of the page; while the the crosses indicate that the current is flowing into the page. The lines of flux exit out the right, loop around, and reenter from the left. Due to limited space, the entire loop for each line is not drawn, and it is important to remember that magnetic flux lines do not end, but always create a loop. Further, although it is shown as a plane here, this field is three dimensional, with lines looping back into the page as well as in front of it.

Figure 9.4

Solenoid.

Figure 9.5

Magnetic field in a solenoid. Image source.

<span id="page-295-0"></span>This is how electromagnets can be created20. The north pole is the exiting end (right side) of Figure 9.5 while the south pole is the entering end (left side).

---


# PDF Page 297

If the current changes, there will be a commensurate change in the magnetic field. Further, this change in the field will induce a current in the conductor that creates a magnetic field that opposes the original change in the field. This is known as Lenz's law. Alternately, it can be stated that the induced current caused by a changing magnetic field will oppose the change in the original current that created that change in the original magnetic field.

At this point we can offer a proper definition of the weber:

1 weber ≡ the magnetic flux that, acting on a single loop of a conductor, produces a potential of 1 volt if the flux is reduced to zero at an even rate over 1 second. (9.2)

In magnetic circuits we are also interested in the magnetic flux density which is the magnetic flux per unit area. The symbol for flux density is B and has units of teslas (T), named after Nicola Tesla, the Serbo-Croatian-American engineer and inventor. One tesla is defined as one weber per square meter.

1 tesla ≡ 1 weber / meter2 - (9.3)

To provide a reference, the magnetic flux density of the Earth near the equator is approximately 31 μT, while the value of the voice coil gap in a loudspeaker is around 1 to 2 T, with medical MRI scanners being a little higher still.

Finally, we come to the definition of inductance and its unit, the henry:

Inductance is a measure of the tendency of a conductor to oppose a change in the current flowing through it. (9.4) 1 henry ≡ 1 weber / 1 amp (9.5)

Unsurprisingly, the energy stored in the magnetic field of an inductor is proportional to the inductance. It is also proportional to the square of the current through the inductor.

 $W = \frac { 1 } { 2 } L I ^ 2$  (9.6)

Where W is the energy in joules, L is the inductance in henries, I is the current in amps.

---


# PDF Page 298

An inductor in its simplest form consists of a series of wire loops. These might be wound around an iron core, although a non-ferrous core might also be used. For a simple single layer inductor, such as the one drawn in Figure 9.6, the inductance is described by the following formula:

Figure 9.6 Simple air-core inductor dimensions.

(9.7) L=μ A N l 2 Where L is the inductance in henries, μ is the permeability of the core material, A is the cross sectional area of the coil, N is the number of coils or turns, l is the length of the coil.

Inductors may also be wound using multiple layers or around a toroidal core, and these designs utilize alternate formulas.

## Inductor Styles and Packaging

Equation 9.7 indicates that, in order to achieve high inductance, we would like a core with high permeability, permeability being a measure of how easy it is to establish magnetic flux in said material. Substances such as iron or ferrite have a much greater permeability than air and are used commonly for cores. They do have a disadvantage in that they will saturate sooner than an air core, and this can lead to distortion.

Another approach is to pack as many turns as is possible within a given length. One way to do this is to minimize the thickness of the insulation around the wire21. This can be achieved by using a thin enamel coating instead of the typical plastic insulation. A second method is to use a very fine wire. This leads to two problems, namely an undesirable increase in equivalent series resistance (known colloquially as coil resistance or Rcoil), and limited current carrying capacity. All of these effects have to be balanced in order to achieve the best performance for a given application.

Commercial inductors range in value from a fraction of a nanohenry for small surface mount “chip” inductors up to several henries. Some devices exhibit large internal inductances even though they are not specifically used as inductors. One common example is a transformer. Another example is an electric guitar or bass pickup, such as the one shown in Figure 9.7 with its cover removed. Units such as this may be constructed of several thousand turns of very fine wire (typically AWG 41 to 44) and achieve inductances in excess of one henry.

Figure 9.7

Electric bass guitar pickup.

<span id="page-297-0"></span>

21 The wound wire must be insulated otherwise each loop will short to the loops next to it and we'd be left with a tube instead of a series of loops.

---


# PDF Page 299

A variety of inductors is shown in Figure 9.9, all of which are of the through-hole type (surface mount inductors do not appear considerably different from their surface mount resistor and capacitor cousins).

Figure 9.9 A collection of inductors.

The two units toward the left are molded inductors and use a standard color code, similar to the ones used for resistors and capacitors. The unit at the top (yellow) is a high current inductor that features low  $R _ { o i l }$ . The three inductors in the center use obvious ferrite cores, two wound on straight cores and the third wound on a toroidal core. The unit to the right uses a high permeability material at the very top and is wrapped in a plastic sheath for protection. Variable inductors are also a possibility and can be made by using a ferrite core that can be slid within the coils, effectively changing the permeability of the core (part ferrite, part air).

The schematic symbols for inductors are shown in Figure 9.10. The standard symbol is at the top. The variable inductor symbol is in the middle and is a twolead device, somewhat reminiscent of the symbol for a rheostat. At the bottom is the symbol for an inductor with an iron, ferrite, or similar high permeability core. In general, like resistors, single inductors are not polarized and cannot be inserted into a circuit backwards. There are, however, special applications where multiple coils can be wound on a common core, and for these, the polarity of their interconnection can make a difference.

## Inductor Data Sheet

A portion of an inductor data sheet is shown in Figure 9.12. This page lists the available sizes of this particular model, each with corresponding quantities. We can see this model is available in inductance values ranging from 1 μH up to 100 mH. Tolerance of the smaller values is ±10% while values at and above 33 μH are at ±5%. Q is the quality factor and is particularly important in AC circuits (higher being better), along with its associated frequency, fQ. Continuing across we find IR. This is the maximum rated current. For the smaller values, we find they can withstand in excess of 2 amps while the larger units can withstand only tens of milliamps.

Figure 9.10

Inductor schematic symbols (top-bottom): standard, variable, iron/ferrite core.

---


# PDF Page 300

## ©TDK

RF chokes LBC series, 5.2 x 12 (mm)

B82144A Figure 9.12 Inductor data sheet. Courtesy of TDK

| Technical data and measuring conditions |                                                                                                                                                                                                                                                                                                                                                                  |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Rated inductance La                     | Measured with LCR meter Agilent 4284A or impedance analyzer Agilent 4294A Measuring frequency: \$L _ { \text { B } } \leq 1 0 \text { \mu H }\$ = 1 MHz \$1 0 \ \mu \mathrm { H } < \mathsf { L } _ { \mathrm { R } } \leq 4 7 0 0 \ \mu \mathrm { H } = 1 0 0 \ \mathrm { k H z }\$ L1 > 4700 H = 10 kHz < 1 m Measuring current: Measuring temperature: +20 °C |
| Q factor Qmin                           | Measured with precision impedance analyzer Agilent 4294A, +20 °C                                                                                                                                                                                                                                                                                                 |
| Rated temperature T_D                   | +40 °C                                                                                                                                                                                                                                                                                                                                                           |
| Rated current ID                        | Maximum permissible DC current at rated temperature                                                                                                                                                                                                                                                                                                              |
| Inductance decrease AL/L0               | \leq 10% (referred to initial value) at l_2, +20 °C                                                                                                                                                                                                                                                                                                              |
| DC resistance Rmax                      | Measured at +20 °C                                                                                                                                                                                                                                                                                                                                               |
| Resonance frequency fr0a min            | Measured with Agilent 4294A or 8753ES, +20 °C                                                                                                                                                                                                                                                                                                                    |
| Solderability (lead-free)               | Sn95.5Ag3.8Cu0.7: +(245 ±5) °C, (3 ±0.3) s Wetting of soldering area \geq 90% (to IEC 60068-2-20, test Ta)                                                                                                                                                                                                                                                       |
| Resistance to soldering heat            | +(260 ±5) °C, 10 s (to IEC 60068-2-20, test Tb)                                                                                                                                                                                                                                                                                                                  |
| Tensile strength of leads               | \geq 20 N (to IEC 60068-2-21, test Ua)                                                                                                                                                                                                                                                                                                                           |
| Climatic category                       | 55/125/56 (to IEC 60068-1)                                                                                                                                                                                                                                                                                                                                       |
| Storage conditions                      | Mounted: -55 °C ... +125 °C Packaged: –25 °C ... +40 °C, < 75% RH                                                                                                                                                                                                                                                                                                |
| Weight                                  | Approx. 1.1 g                                                                                                                                                                                                                                                                                                                                                    |

## Mounting information

When bending the leads, take care that the start-of-winding areas at the face ends (protected by glue and lacquer) are not subjected to any mechanical stress.

| dovu   | ov | ۷0۷.ט  | ov | סu.u | 0.4  | I do 144000JUVU |
|--------|----|--------|----|------|------|-----------------|
| 10000  | 50 | 0.0796 | 60 | 42.0 | 0.35 | B82144A2106J000 |
| 15000  | 50 | 0.0796 | 50 | 68.0 | 0.30 | B82144A2156J000 |
| 22000  | 50 | 0.0796 | 40 | 120  | 0.26 | B82144A2226J000 |
| 33000  | 50 | 0.0796 | 35 | 150  | 0.22 | B82144A2336J000 |
| 47000  | 40 | 0.0796 | 30 | 230  | 0.18 | B82144A2476J000 |
| 68000  | 40 | 0.0796 | 25 | 290  | 0.15 | B82144A2686J000 |
| 100000 | 30 | 0.0796 | 20 | 420  | 0.12 | B82144A2107J000 |

Finally, we come to  $R _ { m a x }$ . This is also known as  $R _ { c o i l }$ . It represents the equivalent series resistance of the inductor. In general, smaller is better. For this model, it ranges from a fraction of an ohm to a few hundred ohms. This trend is typical of inductors; all else being equal, the larger the inductance, the larger the value of the associated series resistance. In many circuits, the value of  $R _ { c o i l }$  cannot be ignored.

---


# PDF Page 301

## Inductors in Series and in Parallel

Suppose we take two identical inductors and place them in series. This effectively doubles both the length and the number of loops. From Equation 9.7 we can see that doubling both the number of loops and the length would double the inductance. This is because  $N ^ { 2 }$  goes up by a factor of four which is then halved be the increased length. Consequently, inductors in series add values just like resistors in series. By extension, inductors in parallel behave like resistors in parallel. The equivalent of parallel inductors can be found by using either the product-sum rule or by taking the reciprocal of the sum of their reciprocals.

## Example 9.1

Find the equivalent inductance of the network shown in Figure 9.11.

Figure 9.11 Circuit for Example 9.1.

The 6 mH and 12 mH inductors are in parallel. The equivalent value of the pair is: 5 mH 3 Lparallel = L+L L2 L3 Lparallel = 6 mH12 mH 12  $L _ { \text { p a r a l l e l } } = 4 \text { m H }$ 

6mH 3 12mH

This combination is in series with the 5 mH inductor. Therefore the total equivalent inductance is 4 mH + 5 mH, or 9 mH.

## Current-Voltage Relationship

The fundamental current-voltage relationship of the inductor is the mirror image of that of the capacitor:

 $v = L \frac { d t } { d t }$  (9.8)

This states that the voltage across the inductor is a function of how quickly the current is changing. If the current is not changing (i.e., in steady-state), then the voltage across the inductor is zero. In this case, the inductor behaves like a short, or more accurately, like its  $R _ { c o l l }$  value. In contrast, during a rapid initial current change, the inductor voltage can be large, and thus the inductor behaves like an open.

---


# PDF Page 302

If we rearrange Equation 9.8 and solve for the rate of change of current, we find that:

$$\frac { d i } { d t } = \frac { v } { L }$$

## (9.9)

Thus if an inductor is fed by a constant voltage source, the current will rise at a constant rate equal to v/L. For example, considering the circuit in Figure 9.11, we see a voltage source feeding a single inductor. If we were to plot the inductor's current over time, we would see something like the graph of Figure 9.12.

Figure 9.12 Inductor current versus time.

As time progresses, the current through the inductor increases, flowing from top to bottom. With a theoretically perfect inductor and source, this would continue as long as the circuit was energized. In reality, this line would either begin to deflect horizontally as the source reached its limits, or the inductor would fail once its maximum current or power handling was reached. The slope of this line is dictated by the size of the applied voltage source and the inductance.

## Example 9.2

Determine the rate of change of current through the inductor in the circuit of Figure 9.13. Also determine the inductor's current 10 microseconds after power is switched on.

From Equation 9.9, the rate of change of current is:

 $\frac { d i } { d t } = \frac { v } { v }$  dt L di 10V dt 50 mH  $\frac { d i } { d t } = 2 0 0$  A per second dt

In other words, for every second, the current rises another 200 amps. Thus, after just 10 microseconds it will have risen to 200 A/s times 10 μs, or 2 mA.

Figure 9.13

Circuit for Example 9.2.

10 v 50 m

---


# PDF Page 303

Equation 9.8 is key to understanding the behavior of inductors. As noted previously, if an inductor is driven by a fixed voltage source and ignoring Rcoil, the current through it rises at the constant rate of v/L. This change in current through the inductor is not limitless. An instantaneous change requires that di/dt is infinite, and thus, the voltage driving the inductor would also have to be infinite, which is a clear impossibility. Therefore we can state a particularly important characteristic of capacitors:

The current through an inductor cannot change instantaneously. (9.10) This observation will be central to analyzing the operation of inductors in DC circuits.

## 9.3 Initial and Steady-State Analysis of RL Circuits

When analyzing resistor-inductor circuits, remember that current through an inductor cannot change instantaneously as this would require an infinite voltage source. When a circuit is first energized, the current through the inductor will still be zero, which is characteristic of opens. Once at steady-state, the current has leveled out and therefore the voltage across the inductor will approach zero, which is characteristic of shorts. Thus, we can state the general behavior of inductors at the beginning and ending of the charge cycle:

For DC analysis, initially inductors appear as opens. At steady-state, inductors appear as shorts.

| - | (9.11) |
|---|--------|
|   | (9.12) |

This is the opposite of what was seen with capacitors. For example, in the circuit of Figure 9.14, initially  $L$  is open, leaving us with  $R _ { l }$  and  $R _ { 2 }$  in series with the source,  $E .$  At steady-state,  $L$  shorts out, leaving  $R _ { I }$  in series with the parallel combination of  $R _ { 2 }$  and R3. All practical inductors will exhibit some internal resistance, so it is often best to think of an inductor as an ideal inductance with a small resistance (Rcoil) in series with it.

Figure 9.14

Basic RL circuit.

---


# PDF Page 304

## Example 9.3

Assuming the initial current through the inductor is zero in the circuit of Figure 9.15, determine the voltage across the 2 kΩ resistor when power is applied and after the circuit has reached steady-state. Draw each of the equivalent circuits.

First, we'll redraw the circuit for the initial-state equivalent. To do so, open the inductor. The new equivalent is shown in Figure 9.16. By opening the inductor, the 6 kΩ resistor has been removed from the circuit and sees no voltage. What we are left with is a voltage divider between the source and the 1 kΩ and 2 kΩ resistors.

Figure 9.15

| Circuit for Example 9.3. |       |      |     |
|--------------------------|-------|------|-----|
| 1 k                      |       | 1 mH |     |
|                          |       | ۷۷۷  |     |
| 5 V                      | > 2 k |      | 6 k |

Figure 9.16

Initial-state equivalent of the circuit of Figure 9.15.

## Using the voltage divider rule,

$$V _ { 2 k } = E \frac { R _ 2 } { R _ x + R _ y }$$

$$V _ { 2 k } = 2 5 \text { V } \frac { 2 \text { K C } } { 2 \text { k } \Omega + 1 \text { k } \Omega }$$

$$V _ { 2 k } \approx 1 6 . 6 7 \text { V }$$

For steady-state, we redraw using a short in place of the inductor, as shown in Figure 9.17. Here we have another voltage divider, this time between the 1 kΩ resistor and the parallel combination of 2 kΩ and 6 kΩ, or 1.5 kΩ.

Figure 9.17

Steady-state equivalent of the circuit of Figure 9.15.

V 2k = E Rx+R Rx

V2k = 25 V 1.5kΩ+1kΩ 1.5kΩ

$$V _ { 2 \mathrm { k } } = 1 5 \text { V }$$

---


# PDF Page 305

## Computer Simulation

To verify the results of Example 9.3, the circuit is entered into a simulator as shown in Figure 9.18. A DC operating point analysis is run and the results are shown in Figure 9.19.

Figure 9.18 Circuit of Figure 9.15 in a simulator.

The steady-state potential at node 2 corresponds to the voltage across the 2 kΩ resistor and agrees with the theoretical calculation of 15 volts. Note that node 3 is also 15 volts, indicating that the steady-state voltage across the inductor is zero, meaning it is behaving as a short, exactly as expected.

Analysis Graphs File Edit View Tools 02 DC Operating Point = e 8 N

Figure 9.19 Simulation results for the circuit of Figure 9.15.

DC Steady State DC Operating Point \$3 § 2 15.00000 15.00000

---


# PDF Page 306

## 9.4 Initial and Steady-State Analysis of RLC Circuits

When analyzing resistor-inductor-capacitor circuits, remember that capacitor voltage cannot change instantaneously, thus, initially, capacitors behave as a short circuit. Once the capacitor has been charged and is in a steady-state condition, it behaves like an open. This is opposite of the inductor. As we have seen, initially an inductor behaves like an open, but once steady-state is reached, it behaves like a short. For example, in the circuit of Figure 9.20, initially L is open and C is a short, leaving us with  $R _ { l }$  and  $R _ { 2 }$  in series with the source,  $E .$  At steady-state,  $L$  shorts out both  $C$  and  $R _ { 2 } ,$  leaving all of  $E$  to drop across  $R _ { I } .$  For improved accuracy, replace the inductor with an ideal inductance in series with the corresponding  $R _ { c o i l }$  value. Similarly, practical capacitors can be thought of as an ideal capacitance in parallel with a very large (leakage) resistance.

Figure 9.20 Basic RLC circuit.

## Example 9.4

Assuming the initial current through the inductor is zero and the capacitor is uncharged in the circuit of Figure 9.21, determine the current through the 2 kΩ resistor when power is applied and after the circuit has reached steady-state. Draw each of the equivalent circuits. For the initial-state equivalent we open the inductor and short the capacitor. The new equivalent is shown in Figure 9.22. The shorted capacitor removes everything to its right from the circuit. All that's left is the source and the 2 kΩ resistor.

## 2 k

| Figure 9.21              |       |    |         |
|--------------------------|-------|----|---------|
| Circuit for Example 9.4. |       |    |         |
| 2 k                      |       |    | 56 uH m |
| 4                        | 10 nF | 1k |         |

Figure 9.22 Initial-state equivalent of the circuit of Figure 9.21.

We can find the current through the 2 kΩ resistor using Ohm's law.

---


# PDF Page 307

$$I _ { 2 k } = \frac { E } { R }$$

I 2k = 2k Ω 14 V

## I 2k = 7 mA

Steady-state is redrawn in Figure 9.23, using a short in place of the inductor, and an open for the capacitor. We are left with a resistance of 2 kΩ in series with the parallel combination of 1 kΩ and 4 kΩ, or 2.8 kΩ in total.

$$I _ { 2 k } = \frac { E } { R }$$

I 2k = 28k Ω 14 V

$$I _ { 2 \mathrm { k } } = 5 \, \mathrm { m A }$$

Figure 9.23

Steady-state equivalent of the circuit of Figure 9.21.

## 9.5 Transient Response of RL Circuits

The transient response of RL circuits is nearly the mirror image of that for RC circuits. To appreciate this, consider the circuit of Figure 9.24.

Figure 9.24

RL circuit for transient response analysis.

Again, the key to this analysis is to remember that inductor current cannot change instantaneously. When power is first applied, the circulating current must remain at zero. Therefore no voltage drop is produced across the resistor, and by KVL, the voltage across the inductor must equal the source, E. This establishes the initial rate of change of current via Equation 9.9 (di/dt = E/L) and is represented by the dashed red line in the graph of Figure 9.25. As the current starts to increase, the voltage drop across the resistor begins to increase. This reduces the voltage available for the inductor, thus slowing the rate of change of current. This is depicted by the solid red

---


# PDF Page 308

curve on the graph. Meanwhile, the solid blue curve represents the decreasing inductor voltage. Thus, in the RL circuit, the inductor's voltage curve echoes the RC circuit's current curve (or resistor voltage curve), and the RL current curve echoes the RC circuit's capacitor voltage curve.

The curves presented in Figure 9.25 are identical to those presented in Chapter 8 when we discussed capacitors. They are reproduced here for your convenience.

Figure 9.25 Normalized charge and discharge curves.

Normalized Charge/Discharge Curves 100

Percent of Maximum

## Time Constants

As noted before, the rate of current change versus time is equal to v/L, and therefore in this case, E/L. If the initial rate of change were to continue unabated, the maximum (steady-state) current, E/R, would be reached in L/R seconds22. Therefore the time constant for an RL circuit is:

| τ = R L | (9.13) |
|---------|--------|
|---------|--------|

Once again, five constants will achieve steady-state.

<span id="page-307-0"></span>

22 Which is to say, E/L amps per second times L/R seconds yields E/R amps.

---


# PDF Page 309

Following the prior work on capacitors, the relevant equations for the RL circuit can be shown to be23:

$$V _ L ( t ) = E \epsilon ^ { - \frac { t } { \tau } }$$

## (9.14)

$$V _ R ( t ) = E \left ( 1 - \epsilon ^ { - \frac { t } { t } } \right ) \quad ( 9 . 1 5 )$$

$$I ( t ) = \frac { E } { R } \left ( 1 - \epsilon ^ { - \frac { 1 } { 2 } } \right ) \quad ( 9 . 1 6 )$$

Where

 $V _ { L } ( t )$  is the inductor voltage at time  $t ,$   $V _ { R } ( t )$  is the resistor voltage at time  $t ,$  I(t) is the current at time t, E is the source voltage, R is the series resistance, t is the time of interest, τ is the time constant,  $\varepsilon$  (also written  $e )$  is the base of natural logarithms, approximately 2.718.

Time for an example.

## Example 9.5

Given the circuit of Figure 9.26, assume the switch is closed at time t = 0. Determine the charging time constant, the amount of time after the switch is closed before the circuit reaches steady-state, and the inductor voltage and current at t = 0, t = 2 microseconds and t = 1 millisecond. Assume the inductor is initially uncharged.

Figure 9.26 Circuit for Example 9.5. 150 m 400 uH

First, the time constant:

t = L τ = 400μ H 150Ω  $\tau \approx 2 . 6 6 7 \mu \text { s }$ 

<span id="page-308-0"></span>Steady-state will be reached in five time constants, or approximately 13.33 microseconds. Thus we know that  $V _ { L } ( 0 ) = 9$  volts and  $V _ { L } ( 1 \mathrm { \ m s } ) = 0$  volts. Because the inductor is an open initially,  $I _ { L } ( 0 ) = 0$  amps. At  $I _ { L } ( 1$  ms), the circuit is in steady-state and the inductor acts like a short. Therefore, all of the 9 volt source drops across the 150 Ω resistor, for 60 mA.

---


# PDF Page 310

V L (t)= E ϵ − t τ

2μ

$$V _ L ( 2 \mu \text { s } ) = 9 \text { V } \epsilon ^ { - 2 6 6 7 \text { k s } }$$

V L (2μ s) ≈4.251 V

This value can also be determined graphically from Figure 9.25. The time of 2 microseconds represents 75% of a time constant. Find this value on the horizontal axis and then track straight up to the solid blue curve that represents the charging inductor voltage. The point of intersection is right around 47% of the maximum value on the vertical axis. The maximum value here is the source voltage of 9 volts. Therefore the inductor will have reached approximately 47% of 9 volts, or just over 4.2 volts.

The current can be found in a similar manner using Equation 9.16.

$$I _ L ( t ) = \frac { E } { R } \left ( 1 - \epsilon ^ { - \frac { t } { \tau } } \right )$$

I L (2μs)= 150 Ω 9V (1 − ϵ − 2.667μ s) 2μs

$$I _ L ( 2 \mu \text { s } ) = 6 0 \text { m A } \left ( 1 - \epsilon ^ { - 0 . 7 5 } \right )
I _ { L } ( 2 \, \mathrm { { u s } } ) = 3 1 . 6 6 \, \mathrm { { m A } }$$

## Computer Simulation

To verify our analysis, the circuit of Figure 9.26 is entered into a simulator, as shown in Figure 9.27. In order to reflect the notion of a time-varying circuit with a switch, the 9 volt DC voltage source has been replaced with a rectangular pulse voltage source. This source starts at 0 volts and then immediately steps up to 9 volts. It stays at this level for 20 microseconds before dropping back to 0 volts.

Figure 9.27

The circuit of Figure 9.26 in a simulator.

---


# PDF Page 311

The results of a transient analysis are shown in Figure 9.28. The waveform shown tracks the inductor's voltage at node 2 with respect to ground.

Analysis Graphs

3

File Edit View Tools 이이미허리 지터리의 비이희시디 비이회지 허 회뢰 ) Transient Analysis 10 RL Transient Analysis

Figure 9.28

Simulation results for the circuit of Figure 9.26.

10μ 20μ Time (S) 304 40μ

We can see that the voltage starts at 9 volts as expected. It then falls back to zero and is at steady-state in less than 15 microseconds, just as predicted. At 20 microseconds, the pulse source returns to zero volts. At this instant, the current through the inductor must still be the steady-state current of 60 milliamps. This current will still be flowing in a clockwise direction, thus it will produce a 9 volt drop across the  $1 5 0 ~ \Omega$  resistor with a  $+$  to  $-$  polarity from left to right. This effectively places node 2 negative with respect to ground. The result is that the polarity of the inductor's voltage flips, with the inductor now acting as a short-lived source. We see this on the transient analysis as a negative 9 volt spike. The discharge time constant is identical to the charge constant, and thus we see the inductor's voltage fall back to zero in the same amount of time.

Example 9.6

Given the circuit of Figure 9.29, find  $V _ { L }$  at  $t = 1$  microsecond after the circuit is energized. Assume the inductor is initially uncharged.

First, the time constant:

| τ =                                 | L R |       |    |
|-------------------------------------|-----|-------|----|
| τ                                   | 6   | 15 kΩ | mH |
| \$\tau = 4 0 0 \, \mathrm { n s }\$ |     |       |    |

Figure 9.29

Circuit for Example 9.6.

2mA) 15 kടై 6mH

3

---


# PDF Page 312

Steady-state will be reached in five time constants, or 2 microseconds, at which point the inductor voltage will be zero as it will be behaving as a short. In contrast, as the inductor is initially an open (IL(0) = 0), all of the current from the source will flow into the 15 kΩ resistor, producing 30 volts across this parallel network. Therefore, we can state that VL(0) = 30 volts and VL(2 μs) = 0 volts, defining the extremes. In order to find VL(1 μs), we can use Equation 9.14.

$$V _ L ( t ) = E \epsilon ^ { - \frac { t } { t } }$$

V L (1μs) = 30 V ϵ − 0.4μ s

$$V _ L ( 1 \text { \mu s } ) \approx 2 . 4 6 3 \text { V }$$

There are a few different ways to crosscheck this value. For starters, we can determine the inductor current using a slight modification of Equation 9.16 (the current source value is used in place of E/R as the equation effectively requires the maximum or steady-state current).

$$I _ L ( t ) = I \left ( 1 - \epsilon ^ { - t } \right )$$

I L (1μs) = 2mA(1 − ϵ − 0.4μ s I L (1μs) = 1.836mA

The inductor voltage of 2.463 volts would also have to appear across the parallel 15 kΩ resistor. This produces 2.463 V / 15 kΩ, or 0.164 mA of resistor current. By KCL, the remainder of the 2 mA source current must be flowing down through the inductor. This yields a net inductor current of 2 mA − 0.164 mA, or 1.836 mA, verifying our prior result.

Example 9.6 also reinforces the concept of the time constant being inversely proportional to the resistance, rather than directly proportional as in the RC case. In the circuit of Figure 9.29, it should be obvious that the larger the resistance value, the larger the resulting initial-state voltage. From Equation 9.9 it can be seen that if the voltage across the inductor is increased, then the initial rate of change of current with respect to time will increase, and that implies a shorter time constant.

For more complex circuits, Thévenin's theorem may be used in order to determine the effective source voltage and charging resistance. As we saw with RC circuits, it's also possible that the discharge resistance may be considerably different from the charging resistance. In such a case, the charge and discharge curves can be highly asymmetric in both time and amplitude. Generally, the larger the discharge resistance is when compared to the charge resistance, the larger in voltage and the shorter in time the discharge spike will be (think in terms of the area under the curve staying constant).

---


# PDF Page 313

Assume the initial current through the inductor is zero in Figure 9.30. Determine the time constant. Also, determine the inductor voltage and the voltage across the 6 kΩ resistor 200 nanoseconds after the switch is closed.

This circuit is based on the circuit presented in Figure 9.15 as used in Example 9.3. In that analysis it was discovered that the steadystate voltage for the 6 kΩ and 2 kΩ resistors was 15 volts, the pair being in parallel. Further, the initial voltage across the 2 kΩ resistor and the inductor was 16.67 volts and for the 6 kΩ resistor, 0 volts.

For the Thévenin circuit, the open circuit voltage at the inductor would be the potential across the 2 kΩ resistor, which is obtained from a voltage divider between it and the 1 kΩ resistor, or 16.67 volts. The equivalent resistance is obtained by shorting the voltage source which leaves the 1 kΩ and 2 kΩ resistors in parallel, which is then in series with the 6 kΩ resistor, yielding approximately 6.667 kΩ. The equivalent is shown in Figure 9.31.

Figure 9.30

Circuit for Example 9.7.

1 k 1 mH M 2 k

Figure 9.31 Thévenin equivalent of the circuit of Figure 9.30 driving the inductor.

Immediately, we can see that the initial-state voltage across the inductor is confirmed in the equivalent circuit. We can now determine the time constant.

τ = R L τ = 1mH 6.667 k Ω

$$\tau = 1 5 0 \, \mathrm { n s }$$

Steady-state will be reached in 750 nanoseconds. To find the inductor voltage we can use Equation 9.14.

 $V _ L ( t ) = E \, \epsilon ^ { - \frac { t } { \tau } }$  00 ns

$$V _ L ( 2 0 0 \, \mathrm { n s } ) = 1 6 . 6 7 \, \mathrm { V } \in ^ { - 1 5 0 \text { n s } }$$

$$V _ { L } ( 2 0 0 \, \mathrm { n s } ) \approx 4 . 3 9 \, \mathrm { V }$$

---


# PDF Page 314

Referring back to the original circuit, in order to determine the voltage across the 6 k\Omega resistor we can find the current through it and use Ohm's law. The current would be the same as the inductor's current as the two are in series. Thus, Equation 9.16 would do the trick.

$$I _ L ( t ) = \frac { E } { R } \left ( 1 - \epsilon ^ { - \frac { t } { t } } \right )
I _ L ( 2 0 0 \text { n s } ) = \frac { 1 6 . 6 7 \text { V } } { 6 . 6 6 7 \text { K } \Omega } \left ( 1 - \epsilon ^ { - \frac { 1 0 0 \text { m } } { 1 0 0 \text { m } } \right ) }
I _ L ( 2 0 0 \text { n s } ) = 2 . 5 \text { m A } \left ( 1 - \epsilon ^ { - 1 . 3 3 3 } \right )
I _ { L } ( 2 0 0 \, \mathrm { n s } ) \approx 1 . 8 4 1 \, \mathrm { m A }$$

And finally,

V\_{(200 ns) = I R

$$V _ { \text { 6 k } } ( 2 0 0 \text { n s } ) = 1 . 8 4 1 \text { m A } 6 \text { k } \Omega
V _ { 6 k } ( 2 0 0 \text { n s } ) \approx 1 1 . 0 5 \text { V }$$

Further, the voltage across the 2 k\Omega resistor must be the sum, or approximately 15.44 volts.

## Computer Simulation

The results of Example 9.7 are crosschecked in a simulator. Once again the circuit is built using a pulse generator, as shown in Figure 9.32.

3

Figure 9.32 Circuit of Figure 9.30 in a simulator.

A transient analysis is run out to 1 microsecond which is modestly into steady-state. Node voltages 2 and 3 are plotted, as shown in Figure 9.33. The initial voltage across the 2 k\Omega resistor (node 2) is as predicted, approximately 16.7 volts, and falls to 15 volts at steady-state, approximately 750 nanoseconds later. The voltage across the 6 k resistor (node 2) starts at zero volts and also winds up at 15 volts in steadystate, just as predicted. Further, note that the predicted voltages across the 2 k\Omega and 6 kQ resistors at 200 nanoseconds are verified.

---


# PDF Page 315

| File Edit View Tools 이이미허의 지터리의 비리이시리 되기서지 허 회뢰 Transient Analysis | Analysis Graphs         |                           | < @ 3 | Figure 9.33 Transient analysis simulation of the circuit of Figure 9.30. |
|--------------------------------------------------------------------|-------------------------|---------------------------|-------|--------------------------------------------------------------------------|
| » Transient Analysis  Post Processor                               |                         |                           |       |                                                                          |
| 18.0                                                               |                         |                           |       |                                                                          |
| 1.0                                                                |                         |                           |       |                                                                          |
| 12.0                                                               |                         |                           |       |                                                                          |
| 10.0                                                               |                         |                           |       |                                                                          |
| 8.0                                                                |                         |                           |       |                                                                          |
| 6.0                                                                |                         | Transient Anal... \$3 \$2 |       |                                                                          |
| 4.0                                                                |                         |                           |       |                                                                          |
| 0 200n                                                             | 400n 600n 800n Time (S) |                           | 14    |                                                                          |

The voltage across the inductor is node 2 minus node 3. This differential is plotted separately in Figure 9.34. The expected initial, steady-state and 200 nanosecond voltages are as predicted.

| File Edit View Tools 이이미허의 지터리의 트리이시디 토이화시 허 회뢰 » Transient Analysis Post Processor Inductor Voltage | Analysis Graphs         | < @ 8 |     | Figure 9.34 Simulation of the inductor voltage versus time for the circuit of Figure 9.30. |
|------------------------------------------------------------------------------------------------------|-------------------------|-------|-----|--------------------------------------------------------------------------------------------|
| 18.0 16.0 14.0                                                                                       |                         |       |     |                                                                                            |
| 12.0 10.0                                                                                            |                         |       |     |                                                                                            |
| 0 200n                                                                                               | 400n 600n 800n Time (S) | 1     |     |                                                                                            |
| v(\$2)-v(\$3)                                                                                        |                         |       | 11. |                                                                                            |

---


# PDF Page 316

One very important observation is that if an RL circuit is abruptly altered or opened, very large voltage spikes may occur. This is due to the fact that inductor current cannot change instantaneously. If the circuit is opened, the open represents a very large resistance. Ohm's law indicates that the inductor current times this very large resistance may produce a very large voltage across the new open. In fact, the potential may be sufficient to cause a spark or arc. Note that because the current cannot change instantaneously (both magnitude and direction), the inductor now behaves as a voltage source of very high magnitude and with reverse polarity. This phenomenon is used to create the ignition spark in internal combustion engines. In short, the ignition coil is charged, creating some current flow. The circuit is then interrupted leaving just the coil in series with the spark plug, the spark plug being little more than a precisely sized gap between two electrodes. This results in a large voltage being developed across the spark plug gap, typically in the neighborhood of 20,000 volts, which is sufficient to create a small arc (i.e., the spark) that then ignites the air-fuel mixture in the piston.

An example of producing a discharge voltage spike that is considerably larger than the source voltage can be illustrated with the circuit of Figure 9.35. We shall assume that the inductor is initially uncharged when power is applied, and that the switch is in position 1. In this case, the circuit consists of just the 12 volt source, the 2.2 kΩ resistor, and the inductor. The circuit reaches steady-state in roughly 227 nanoseconds. At that point the inductor behaves as a short, leaving the full 12 volt source to drop across the 2.2 kΩ resistor. This produces a clockwise current of approximately 5.455 mA.

Figure 9.35

Circuit illustrating large discharge voltage spike.

If we now move the switch to position 2, this current must be maintained because the current through the inductor cannot change instantaneously. The new discharge resistance is now the series combination of the two resistors, or 49.2 kΩ. Ohm's law and KVL dictate that the resulting inductor voltage must be 49.2 kΩ times 5.455 mA, or just beyond −268 volts. This potential is negative because the clockwise current is flowing up through the 47  $\mathrm { k \Omega }$  resistor, producing a drop  $+$  to  $-$  from ground up. The increased resistance also shortens the time constant and now steady-state will be reached in only 10.1 nanoseconds. Thus, we see a much larger magnitude spike (over twenty times that of the source voltage) with a much shorter time duration (less than one-twentieth of the charge time).

---


# PDF Page 317

Depending on the kind of switch that is used, things can be even more extreme than what has been just described. Switches come in two basic varieties: make-beforebreak and break-before-make. The former makes contact with the second position before it breaks contact with the first position, while the latter does the opposite. The behavior just described assumes that a make-before-break switch is being used. In contrast, if a break-before-make switch is used, we'd see a drastically different result.

Let us pick up back at steady-state with 5.455 mA flowing through the inductor. We now throw the switch to position 2. This new switch breaks contact with the wire leading back to voltage source prior to it making contact with the 47 kΩ resistor. For a short instant of time the switch is not making contact with anything and the resulting resistance in the loop is determined by the air gap between the switch contacts. Even if this was a mere 10 MΩ, the resulting potential would be over 50,000 volts. This will almost certainly create a spark and we will have inadvertently recreated the spark plug scenario. Hopefully, there are no combustible gases nearby.

## 9.6 Summary

The inductor is a device that stores energy in the form of a magnetic field. Inductance, L, is measured in henries, H. The idealized device consists of several loops or coils of wire. These may or may not be wrapped around a magnetic core material. Inductance is directly proportional to the permeability of the core material and the cross sectional area of the loops, and inversely proportional to the length of the coil. It is also proportional to the square of the number of loops. The most important non-ideal parameter is Rcoil, or equivalent coil resistance. Ideally, this value is zero. Absolute accuracy, temperature stability and similar parameters round out the distinguishing features of one kind of inductor against another. When placed in series, inductors add in the same manner as resistors in series. When placed in parallel, inductors combine like resistors in parallel.

Perhaps the most important operational characteristic regarding inductors is that current through an inductor cannot change instantaneously. It will take some finite amount of time before the magnetic field reacts, leading to a predictable rise in current through it. Because of this, for DC circuits inductors initially behave like opens, but after sufficient time has passed, they behave like shorts. The amount of time required to reach steady-state is five time constants, where one time constant is defined as the inductance divided by the circuit's effective resistance. The current charge curve is of the shape 1−ε −t . The inductor's current starts at zero and rises to some maximum value. The corresponding voltage shape is of the form ε −t . Here, the voltage starts at a maximum and eventually approaches zero as time passes.

---


# PDF Page 318

## Review Questions

1. What are the physical characteristics of inductors and how do they affect inductance?  
2. Define the voltage-current characteristic for inductors.  
3. What is  $R _ { c o i l } ?$   
4. How do inductors combine when placed in series? How do they combine when placed in parallel?  
5. Define the initial and steady-state behavior of inductors.  
6. Define time constant for an RL circuit.  
7. How do the charge and discharge characteristics of RL circuits compare to those of RC circuits?

## 9.7 Exercises

## Analysis

1. For the circuit shown in Figure 9.36, determine the effective inductance.

1 mH - 5 mH Figure 9.36

2. Determine the effective inductance of the network shown in Figure 9.37.

2 mH VYY 600 uH 1 mH Figure 9.37

3. Given the inductor network shown in Figure 9.38, determine the effective value.

3 m H Figure 9.38

---


# PDF Page 319

4. Determine the effective inductance of network shown in Figure 9.39.

2 mH

4 mH 3 1 m

Figure 9.39

5. Determine the initial voltage across each component for the circuit shown in Figure 9.40.

uF Figure 9.40

6. Given the network shown in Figure 9.40, determine the steady-state voltage across each component.  
7. Given the network shown in Figure 9.41, determine the steady-state voltage across each component.

2 k 3 mH Figure 9.41

8. Determine the initial voltage across each component for the circuit shown in Figure 9.41.  
9. Given the network shown in Figure 9.42, determine the steady-state voltage across each component.

2 k 5 mH Figure 9.42

---


# PDF Page 320

10. Determine the initial voltage across each component for the circuit shown in Figure 9.42.  
11. Determine the initial voltage across each component for the circuit shown in Figure 9.43.

2 k Figure 9.43

12. Given the network shown in Figure 9.43, determine the steady-state voltage across each component.  
13. Given the network shown in Figure 9.44, determine the steady-state voltage across each component.

|      | 33 k     | 10 uF | 6.8 k      | Figure 9.44 |
|------|----------|-------|------------|-------------|
| 15 V | 200 uH 3 |       | 2.7 k 2 mH |             |

14. Determine the initial voltage across each component for the circuit shown in Figure 9.44.  
15. For the circuit shown in Figure 9.45, determine the inductor current 20 microseconds after the power is switched on. Assume this is an ideal inductor with no internal resistance.

Figure 9.45

---


# PDF Page 321

16. For the circuit shown in Figure 9.46, determine the inductor current 100 milliseconds after the power is switched on. Assume this is an ideal inductor with no internal resistance.

Figure 9.46

17. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 9.47.

Figure 9.47

18. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 9.48.

Figure 9.48

19. Given the circuit shown in Figure 9.37, determine the inductor voltage and circulating current 200 milliseconds and 2 seconds after the switch is thrown. How does this change if we include 5 Ω of internal resistance to the inductor?  
20. For the circuit shown in Figure 9.48, determine the inductor voltage and circulating current 50 nanoseconds and 100 milliseconds after the switch is thrown.

---


# PDF Page 322

21. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 9.49, switch position 1.

10 k

Figure 9.49

22. Determine the charge and discharge time constants for the circuit shown in Figure 9.50.

Figure 9.50

23. Given the circuit shown in Figure 9.49, determine the inductor current 1 millisecond after the power is turned on. At this point, the switch is thrown to position 2. Determine the inductor voltage the instant of switch contact (assume ideal switch).  
24. For the circuit shown in Figure 9.50, determine the inductor current 400 microseconds after the power is turned on. At this point, the switch is thrown to position 2. Determine the inductor voltage the instant of switch contact (assume ideal switch).  
25. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 9.51, switch position 1.

Figure 9.51

---


# PDF Page 323

26. Given the circuit shown in Figure 9.51, determine both the inductor current and voltage 10 milliseconds after the power is turned on. At this point, the switch is thrown to position 2. Determine how long it will take the inductor to discharge to nearly zero amps. Assume ideal switch.

## Design

27. For Figure 9.47, determine a new resistor value such that steady-state is reached in 2 milliseconds.  
28. For Figure 9.48, determine a new inductor value such that steady-state is reached in 5 microseconds.

## Challenge

29. Determine the time constant and the time required to reach steady-state for the circuit shown in Figure 9.52. 3 k Figure 9.52

30. For the circuit shown in Figure 9.52, determine the inductor voltage 400 microseconds after the power is turned on. At this point, the switch is thrown to position 2. Determine how long it will take the inductor to discharge to nearly zero amps. Assume ideal switch.

## Simulation

31. Use a transient analysis to verify the time constant and time to steady-state of Figure 9.48 (problem 18).  
32. Use a transient analysis to verify the inductor voltage waveform of Figure 9.47 as specified in problem 19.

---


# PDF Page 324

## 10 Magnetic Circuits and Transformers

## 10.0 Chapter Learning Objectives

After completing this chapter, you should be able to:

• Describe the basic quantities of a magnetic circuit including magnetic flux, flux density and magnetizing force.  
• Outline a BH curve and define aspects including hysteresis, coercivity and retentivity.  
• Analyze basic magnetic circuits using BH curves.  
• Describe the uses and operation of transformers.  
• Analyze basic transformer circuits.

## 10.1 Introduction

This chapter extends the material presented in the chapter on inductors and introduces the concept of magnetic circuits. Basic applications are also illustrated. Here we shall take a closer look at the parameters of magnetic circuits such as permeability and flux density, and introduce new parameters including reluctance and magnetizing force. We shall also examine a key graphic that helps define the magnetic properties of materials, namely the BH curve. In the process we shall define new terms including coercivity and retentivity, and introduce the concept of hysteresis.

As we shall see, there are certain parallels between magnetic circuits and electrical circuits. For example, there is an “Ohm's law for magnetic circuits”, sometimes referred to as Hopkinson's law. There is also a version of Kirchhoff's voltage law dealing with the magnetic equivalents of voltage rises and drops.

Perhaps the two most common applications of magnetic circuits for the new student involve the use of transformers and relays, both of which will be examined in this chapter. Other common applications include dynamic loudspeakers and microphones, magnetic resonance imaging (i.e., medical MRI), pick-up cartridges for vinyl phonographs and the various applications made available by magnetic Hall effect sensors such as advanced anti-lock braking systems, timing control systems for internal combustion engines, and other instances requiring position and motion sensing. These magnetic devices tend to be much more reliable and capable than simple devices such as mechanical switches. This does not mean that magnetic systems are in some way “taking over”, indeed, there are some applications where they have become obsolete. One example is the use of output transformers to couple a home audio power amplifier to a loudspeaker. At one time, these were an integral part of every design, however, today they generally are not used. With this in mind, it is perhaps best to think of magnetic circuits as another item in the engineer's or technician's toolkit to help solve practical problems.

---


# PDF Page 325

## 10.2 Electromagnetic Induction

Perhaps the most important observation regarding magnetic systems is Faraday's law of electromagnetic induction. Briefly, it states:

If a conductor is cut by changing magnetic lines of force, a voltage will be induced in the conductor. - (10.1)

More specifically,

 $e = - \frac { d \Phi } { d t }$  (10.2)

Where e is the induced voltage, dΦ/dt is the rate of change of magnetic flux with respect to time.

Therefore, the larger the flux and the more quickly it fluctuates, the greater the induced voltage. What is important here is a relative change with respect to the conductor and field. This can be accomplished in two basic ways: by a magnetic field that is itself fluctuating around a fixed conductor, or by a conductor moving through a magnetic field.

The concept of electromagnetic induction is a key element of a variety of transducers. Simply put,

A transducer is a device that transforms energy from one type to another. (10.3)

Although many people don't think of them as such, electric motors and generators are perfect examples of transducers. An electric motor transforms electrical energy into mechanical energy and a generator does the precise opposite, transforming mechanical energy into electrical energy. More commonly, the word transducer is associated with devices such as loudspeakers and microphones. A loudspeaker transforms its electrical input into an acoustic pressure wave (sound) whereas the microphone performs the complementary function of transforming an acoustic pressure wave into an electrical signal. While there are different ways of constructing these devices, the most common designs are the dynamic loudspeaker and dynamic microphone, both of which rely on the principle of electromagnetic induction. The designs of the two devices are strikingly similar, mostly varying in size and parts optimization. Let's take a closer look at how they operate.

---


# PDF Page 326

## Dynamic Loudspeakers and Microphones

Regardless of their output capabilities and frequency range, all dynamic loudspeakers share a common set of elements. Corresponding elements can be found in dynamic microphones. Indeed, the devices are so similar that in some applications, small loudspeakers might pull double duty and switch over to a microphone mode of operation. A cutaway view of a loudspeaker designed to reproduce low frequencies is shown in Figure 10.1.

Figure 10.1 Cutaway view of a dynamic loudspeaker.

The heart of the system is a voice coil (H) which is a coil of tightly wound magnet wire. This sits inside of a magnetic field that is created by a powerful permanent magnet (E). The voice coil is connected to a diaphragm (F) that is is usually made of paper or plastic. This assembly is connected to the frame by the spider (D) at the top of the voice coil, and a suspension at the end of the diaphragm (B). The voice coil and diaphragm can move back and forth relative to the frame, like a piston.

A. Frame B. Suspension C. Lead wire D. Spider E. Magnet F. Diaphragm G. Voice coil former H. Voice coil I. Dust cap Image courtesy of Audio Technology.

To understand the operation, recall that passing a current through a coil of wire creates a magnetic field around the coil, as illustrated in Figure 10.2. This magnetic field is the same as is created by a normal magnet. In this case the north pole is on the left side (i.e., lines of force exiting). Consequently, this coil will interact with a permanent magnet just like any other magnet would. In the case of the loudspeaker, the voice coil is fed a current from the amplifier that echoes the music or voice signal. This current creates a magnetic field around the voice coil which interacts with the field of the permanent magnet. As the direction of the current changes, the poles of the voice coil's field reverse. Thus, sometimes the voice coil is pushed outward and sometimes it is pulled inward. Further, the larger the current, the greater the field it creates, and the greater the push or pull.

Figure 10.2

Magnetic field around a coil.

Image ©, courtesy of HyperPhysics

---


# PDF Page 327

This results in a back-and-forth motion of the diaphragm that echoes the shape of the waveform being fed from the amplifier. As the diaphragm pushes against the air, it sets up a pressure wave, and we have sound.

A dynamic microphone runs the sequence in reverse. First, the diaphragm will move back and forth in accordance to an applied sound wave. This causes the voice coil to move back and forth within the field of the permanent magnet. We now have a coil of wire being cut by magnetic lines of force, and by Faraday's law of induction, this means that a voltage will be induced in the coil. As long as the diaphragm can respond to the subtle changes in the acoustic pressure wave, then the resulting induced voltage should be of high fidelity. Clearly, to do this with great accuracy, the diaphragm/voice coil/suspension assembly will need to very light and nimble, meaning that the components of the microphone will tend to be much smaller than those of a loudspeaker.

## Electric Guitar Pickup

A set of pickups for an electric guitar is shown in Figure 10.3. Although it might be tempting to think that the pickups are just microphones, they are not. If you have any doubt of this statement, just try screaming into a guitar pickup and listen to what comes out24. The operation of the guitar pickup does, however, rely on Faraday's law.

As discussed in the prior chapter covering inductance, an electric guitar pickup consists of thousands of turns of very fine wire around a permanent magnet. The pickup is placed immediately below the guitar strings. In this position, the metal guitar strings (generally various combinations of steel, nickel and/or cobalt), are within the field generated by the magnet. When a string is plucked, it vibrates in a complex pattern that depends on the note it is tuned to and the overtones that are present. This pattern distorts the magnetic field because the strings have a much higher permeability than the air around them. We now have a changing magnetic field, in the middle of which is large coil of wire. Faraday's law states that a voltage must be induced in this coil, and that it will follow the motions of the strings. This induced voltage is then fed to an amplifier, hopefully, set to 11.

The astute observer might ask, “Why are there multiple pickups?” Perhaps surprisingly, it is not to get a larger, and thus louder, signal. It has to do with the timbre, or tone quality, of the sound. When a guitar string vibrates, its motion can be thought of as containing the myriad motions of the fundamental pitch and all of the overtones that go with it. Towards the bridge, where the strings are attached, the lowest pitched elements produce little motion, and thus their strength in the overall signal is reduced. The result is that a pickup placed closer to the bridge sounds “thin” or “cutting” while one placed further up sounds “full” or “thick”.

Figure 10.3

Pickups on an electric guitar.

<span id="page-326-0"></span>

24 A little string resonance if you're lucky, and some irritated band-mates if you're not.

---


# PDF Page 328

## Bicycle Computer

Our third and final illustrative example is that of a bicycle computer. These handy little devices consist of a small sensor system on the front wheel which is connected to a display unit mounted on the handlebars. Typically, these units will display current speed, average speed, elapsed time, distance covered, and other attributes of interest.

The sensing apparatus of a typical bicycle computer is shown in Figure 10.4. This apparatus consists of two parts: a permanent magnet mounted to one of the wheel spokes, and a weatherproof sensing unit mounted to the front fork. The principle of operation is fairly straightforward: each time the while rotates, the magnet attached to the spoke swings by the sensor. The moving magnetic field creates a short-lived voltage spike in the sensor, an example shown in Figure 10.5. The computer records these spikes over time. Knowing the circumference of the wheel, a simple multiplication yields the accumulated distance traversed. Given internal clocking circuitry, the time recorded between the pulses can be turned into a velocity. Given these data, other attributes such as average or maximum speed are easily obtained with further computation.

4200m

200ms|

5.00kS/s

10k points

Figure 10.4

Bicycle computer sensor and magnet.

Figure 10.5

1.07 V

Sensor signal feeding bicycle computer.

Using the oscilloscope trace shown in Figure 10.5 as an example, we can see that the time between the pulses is about 3.5 divisions, with each division being 200 milliseconds in length. This gives one rotation every 0.7 seconds, or roughly 5140 revolutions per hour. The sensor was mounted on a bike with 700 by 25 mm tires which yields a circumference of about 2.1 meters. Thus, the velocity would be 5140 revolutions per hour at 2.1 meters per revolution, or about 10.8 km/h (≈ 6.73 MPH). 25

<span id="page-327-0"></span>

25 In reality, the bike was mounted on a maintenance stand so its velocity was, in fact, zero. Running alongside a bike with an oscilloscope and probes is no easy feat, especially when the scope needs AC power.

---


# PDF Page 329

## 10.3 Magnetic Circuits

Magnetic circuits include applications such as transformers and relays. A very simple magnetic circuit is shown in Figure 10.6. First, it consists of a magnetic core. The core may be comprised of a single material such as sheet steel but can also use multiple sections and air gap(s). Around the core is at least one set of turns of wire, i.e., a coil formed around the core. Multiple sets of turns are used for transformers (in the simplest case, one for the primary and another for the secondary). As we have seen already, passing current through the windings generates a magnetic flux, Φ, in the core. As this flux is constrained within the cross sectional area of the core, A, we can derive a flux density, B.

Figure 10.6 Simple magnetic circuit.

| B = A Φ | - | (10.4) |
|---------|---|--------|
|---------|---|--------|

Where B is the magnetic flux density in teslas, Φ is the magnetic flux in webers, A is the area in square meters.

Recall from Chapter 9 that one tesla is defined as one weber per square meter. An alternate unit that is sometimes used is gauss (cgs system of units), named after Carl Friedrich Gauss, the German mathematician and scientist.

1 tesla = 10,000 gauss

(10.5)

Example 10.1

A magnetic flux of 6E−5 webers exists in a core whose cross section has dimensions of 1 centimeter by 2 centimeters. Determine the flux density in teslas.

First, convert the dimensions to meters to find the area. There are 100 centimeters to the meter.

 $A = w i d t h \times h e i g h t$   $A = 0 . 0 1 \text { m } \times 0 . 0 2 \text { m }$  A = 2E-4 m 2

B = A Φ B = 6E-5Wb 24 2

$$B = 0 . 3 \, \mathrm { T }$$

---


# PDF Page 330

## Ohm's Law for Magnetic Circuits (Hopkinson's or Rowland's Law)

There is a common parallel drawn between magnetic circuits and electrical circuits, namely Hopkinson's law (Rowland's law). For electrical circuits, Ohm's law states:

V = I R

In like manner, for magnetic circuits, we have:

| F = Φ R | - | (10.6) |
|---------|---|--------|
|---------|---|--------|

Where

F is the magnetomotive force (or MMF) in amp-turns, Φ is the magnetic flux in webers, R is the reluctance of the material in amp-turns/weber.

The magnetomotive force compares to a source voltage or electromotive force (EMF), the magnetic flux is likened to the flow of current, and the reluctance stands in for resistance (i.e., on the one hand we have a material that resists the flow of current, and on the other, a material in which there is “reluctance” to establish magnetic flux). Further, magnetomotive force is the product of the current flowing through a coil and the number of loops or turns in the coil:

| F = N I | (10.7) |
|---------|--------|
|---------|--------|

## Where

F is the magnetomotive force in amp-turns, N is the number of loops or turns in the coil, I is the current in the coil in amps.

The equation for reluctance has a nice parallel with the equation for resistance (Equation 2.11 from Chapter 2):

| R = ρ A l |   |        |
|-----------|---|--------|
| R = μ l A | - | (10.8) |

## Where

R is the reluctance in amp-turns/weber, l is the length of the material in meters, A is the cross sectional area of the material in square meters, μ is the permeability of the material in henries/meter.

---


# PDF Page 331

Given the characteristics of the coil and the path length of the magnetic circuit, the magnetic flux gives rise to a magnetizing force, H.

$$H = \frac { N I } { I }$$

(10.9)

Where

H is the magnetizing force in amp-turns/meter, N is the number of turns or loops in the coil, I is the coil current in amps, l is the length of the magnetic path in meters.

Equation 10.8 reveals that ferromagnetic materials (i.e., materials that have high permeability, such as steel) produce a low reluctance. The practical problem here is that μ, unlike the resistivity ρ of resistors, is not a constant for these sorts of materials. It can vary considerably, as seen in the general diagram presented in Figure 10.7. As a result, it is impractical to find reluctance in same manner that we find resistance. All is not lost, though. μ

The flux density and corresponding magnetizing force for any given material are related by the following equation:

|       | B = μ H | - | (10.10) |
|-------|---------|---|---------|
| Where |         |   |         |

B is the flux density in teslas, μ is the permeability of the material in henries/meter, H is the magnetizing force in amp-turns/meter.

Once again, the tricky bit here is the permeability of the core material. For air, we can use the permeability of free space, μ0.

Figure 10.7

$$\mu _ 0 = 4 \pi \times 1 0 ^ { - 7 } \text { H / m } \approx 1 . 2 5 7 \times 1 0 ^ { - 6 } \text { H / m } \quad ( 1 0 . 1 1 )$$

For other materials, such as sheet steel or cast steel, we shall take another path; namely an empirically derived curve that plots flux density B against magnetizing force H. Such graphs generically are referred to as “BH curves”. An example is shown in Figure 10.8. Clearly, this curve is not a nice straight line, or even an obvious, predictable function. The immediately apparent attributes are the initial steep rise which is followed by a flattening of the curve. This flattening corresponds to saturation of the magnetic material. In contrast, a plot for air would reveal a straight line with a very shallow slope. As we shall see, being able to achieve a high flux density for a given magnetizing force will result in an effective and efficient magnetic circuit. So while air has the positive attribute of not saturating, the resulting flux density is low, usually leading to lower performance. B

Typical permeability curve for a high permeability material.

H

Figure 10.8

Generic BH curve.

H

---


# PDF Page 332

## The BH Curve

The process of generating a BH curve is as follows. First, we create a core of the material to be investigated. A coil of wire is then wrapped around this core. An example is shown in Figure 10.9. Here we have a basic toroid with a coil of N turns.

We begin with the system at rest and not energized. A small current, I, is applied to the coil. This produces a magnetizing force via Equation 10.9. There will be a corresponding flux density, as per Equation 10.10.

Figure 10.9 Toroidal core with coil.

The current is then increased. This produces an increase in magnetizing force and a corresponding change in flux density. The current is increased further, until the curve flattens, indicating that saturation has been reached. This trajectory is shown as the dashed line in Figure 10.10, starting at point a with point b indicating saturation. The current is then reduced. This causes a reduction in magnetizing force, but while the flux density decreases, it does not trace back perfectly along the original trajectory. Instead, the curve is displaced above the original.

Rete (resi vity magn

N turn

Figure 10.10

H

Generation of BH curve.

rcivity oercive force)

Eventually, the current will be reduced to zero. This corresponds to point c on the graph of Figure 10.10. At this point, even though there is no current in the coil, there is still flux in the core. The resulting flux density is referred to as retentivity and is a measure of residual magnetism. This phenomenon is what makes it possible to magnetize materials.

If we now reverse the direction of the coil current and begin to increase its magnitude, the flux density will continue to drop. At point d, it will have reached

---


# PDF Page 333

zero. As we have effectively coerced the flux back to zero, we call the magnetizing force required to do this the coercivity or coercive force.

As the current magnitude increases, the flux density also increases but with opposite sign. Eventually, saturation is reached again at point e. Once again, if the current's magnitude is decreased, the magnitude of the flux density will also decrease but will not perfectly trace back along the original trajectory. This time it will follow a lower path. When the current is reduced to zero at point f, a mirror retentivity is evident. Further positive increases in current show a mirror coercivity at point g. Finally, as current is increased to maximum, we again reach saturation at point b.

If the current is cycled in this manner again, the process is repeated, and the outer path indicated by the arrows is taken again. Thus, a specific value of magnetizing force can give rise to different values of flux density: it depends on the recent history of the material. This effect is known as hysteresis and is found in other areas as well.

Effectively, published BH curves follow the middle of the hysteresis loop. An example of BH curves for three different core materials is shown in Figure 10.1126 . Curve A is for sheet steel (which is common in transformers), curve B is for cast steel, and curve C is for cast iron. We shall make use of these in upcoming examples. Curves for other materials are also available.

Figure 10.11 BH curves for:

| B (T) |
|-------|
| 1.5   |
| 1.0   |
| 0.5   |

A. Sheet steel B. Cast steel C. Cast iron

C

| 100 | 200 | 300 | 400 | 500 | 600 | 700 | H (At/m) |
|-----|-----|-----|-----|-----|-----|-----|----------|
|-----|-----|-----|-----|-----|-----|-----|----------|

<span id="page-332-0"></span>

26 Curves based on https://en.wikipedia.org/wiki/Saturation\_(magnetic); Steinmetz (1917), Theory and Calculation of Electric Circuits; and Boylestad (2010), Introductory Circuit Analysis.

---


# PDF Page 334

Assume the toroid of Figure 10.9 is made of cast steel, has a 500 turn coil, a cross section of 2 cm by 2 cm, and an average path length of 50 cm. Determine the flux in webers if a current of 0.3 amps feeds the coil.

We shall use Equation 10.9 to find the magnetizing force and from the BH curve, find the flux density.

 $H = \frac { N I } { I }$   $H = 5 0 0 \text { t u m s } \times 0 . 3 \text { A }$  0.5 m

H = 300At/m (amp-turns per meter)

Cast steel corresponds to curve B (green) in Figure 10.10. A decent estimate for the flux density is 0.52 teslas. This is the corresponding flux density. In order to find the flux, we need to find the area of the core.

 $A = w i d t h \times h e i g h t$   $A = 0 . 0 2 \, \mathrm { m } \times 0 . 0 2 \, \mathrm { m }$  A = 4E-4m 2  $\Phi = B \times A$   $\Phi = 0 . 5 2 \, \mathrm { T \times 4 E - 4 \, m ^ 2 }$  Φ = 2.08E-4Wb

## KVL for Magnetic Circuits

A cursory examination of Equations 10.7 and 10.9 shows that:

| F = H l = N I | (10.12) |
|---------------|---------|
|---------------|---------|

Continuing the Ohm's law analogy, the amp-turns product of the coil, NI, is analogous to a voltage rise. Further, the Hl product is analogous to a voltage drop. If we then extend the analogy to include the concept of Kirchhoff's voltage law, it should come as no surprise that the sum of NI “rises” must equal the sum of the Hl “drops”. In the circuit of Figure 10.9, there is a single “rise” and a single “drop”.

Figure 10.12 Electrical circuit analogy for the magnetic system of Figure 10.9.

Thus, the magnetic circuit is analogous to the minimal electric circuit shown in Figure 10.12.  $\boldsymbol { F }$  is the magnetomotive force,  $N I ,$  while  $\boldsymbol { R }$  is the reluctance of the toroidal core. This reluctance will experience a “drop” of Hl.

The core could consist of two or more different materials, creating the equivalent of a series circuit. In this case, a table such as the one found in Figure 10.13 can be

---


# PDF Page 335

used to aid in computation. In this table, each section of the core gets its own row. The table is divided into two sides (note the thick separating line in the center). In general, we will be working through problems where we know the data on the left side and need to find something on the right side, or vice versa. The bridge between the two sides (i.e., traversing the thick line) is a BH curve for the material of that particular section. The exception to this rule is if the section is an air gap. In that case we can use Definition  $1 0 . 1 1$  which shows that for air,  $H \approx 7 . 9 5 8 \mathrm { E } 5$   $B$  or alternately, B ≈ 1.257E−6 H.

Figure 10.13

Table format used for magnetic circuit analysis.

| Section | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|---------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| 1       |             |              |                    |                            |              |                |
| 2       |             |              |                    |                            |              |                |

Time for a few illustrative examples. We shall consider a simple system like that of Figure 10.9, a two section core, a core with an air gap, and a core with two coils.

## Example 10.3

Assume the core of Figure 10.14 is made of sheet steel, has a 200 turn coil, a cross section of 1 cm by 1 cm, and an average path length of 12 cm. Determine the coil current required to achieve a flux of 1E−4 webers.

Figure 10.14

Magnetic system for Example 10.3.

The analogous circuit consists of a single source and reluctance, like that of Figure 10.12. Thus,

$$N I = H _ { s h e e t } l _ { s h e e t }$$

N turns

We shall begin by filling in the portions of the table that can be addressed directly, such as the path length, area and flux. Don't forget to convert the centimeter values into meters.

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1E−4        | 1E−4         |                    |                            | 0.12         |                |

Now we determine the flux density to complete the left side of the table.

 $B = \frac { \Phi } { 4 }$  B = 1E-4 Wb 1E-4 m 2  $B = 1 \, \mathrm { T }$

---


# PDF Page 336

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1E−4        | 1E−4         |                    |                            | 0.12         |                |

We use the BH curve of Figure 10.11 to find H from this flux density. From

the blue curve (A) the value is about 190 amp-turns per meter.

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1E−4        | 1E−4         |                    | 190                        | 0.12         |                |

At this point we find the Hl “drop” with a simple multiplication.

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1E−4        | 1E−4         |                    | 190                        | 0.12         | 22.8           |

This “drop” is 22.8 amp-turns and the coil has 200 turns. Therefore the required current is:

 $I = \frac { H I } { M }$  I = 22.8At 200 t  $I = 1 1 4 \, \mathrm { m A }$ 

Next, let's consider a core with two sections.

## Example 10.4

|                                                                          | Figure 10.15                |
|--------------------------------------------------------------------------|-----------------------------|
| Given the magnetic system shown in Figure 10.15, assume section A is     | Magnetic system for Example |
| made of sheet steel and section B is made of cast steel. Each part has a | 10.4.                       |
| cross section of 2 cm by 2 cm. The path length of A is 12 cm and the     |                             |
| path length of B is 4 cm. If the coil has 50 turns, determine the coil   |                             |
| current required to achieve a flux of 2E−4 webers.                       | A                           |

The analogous circuit consists of a single source and two reluctances.

This is shown in Figure 10.16.

N turns

---


# PDF Page 337

## Therefore:

$$N I = H _ { s h e e t } l _ { s h e e t } + H _ { c a s t } l _ { c a s t }$$

For our table there will be two rows, one for sheet steel and the second for cast steel. The first row will require using curve A (sheet steel) from Figure 10.11 while the second row will require using curve B (cast steel).

Ra Figure 10.16 Analogous electrical circuit for the system of Figure 10.15.

The flux, like the current in a series loop, will be the same in both sections.

From here we can fill out a series of other values in the table to arrive at:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 2E−4        | 4E−4         | 0.5                |                            | 0.12         |                |
| Cast Steel  | 2E−4        | 4E−4         | 0.5                |                            | 0.04         |                |

The BH curves are used to transition to the right side, and we arrive at:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 2E−4        | 4E−4         | 0.5                | 70                         | 0.12         |                |
| Cast Steel  | 2E−4        | 4E−4         | 0.5                | 290                        | 0.04         |                |

## And now we fill in the Hl “drops”:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 2E−4        | 4E−4         | 0.5                | 70                         | 0.12         | 8.4            |
| Cast Steel  | 2E−4        | 4E−4         | 0.5                | 290                        | 0.04         | 11.6           |

---


# PDF Page 338

Using our KVL analogy, the total “drop” is 8.4 At + 11.6 At, or 20 ampturns. The coil was specified as having 50 turns. Therefore:

$$I = \frac { H I } { N }$$

I = 20 At 50 t

$$I = 4 0 0 \, \mathrm { m A }$$

Notice that even though the cast steel section is shorter than the sheet steel section, it produces a larger “drop”; just like a larger resistor in an electrical circuit. This requires a larger current in the coil than if the entire core had been made of sheet steel.

Finally, it should be apparent that the current demand can be reduced if the coil has more turns. There is a practical limit here because all of the turns have to fit within the opening of the core. Once that space is full, the only way to increase the number of turns is to use finer gauge wire but doing so increases wire resistance and power loss, and also lowers maximum current capacity.

## Dealing With Air Gaps

Some systems include an air gap in the core. If there is only a single material for the remainder, this will create a system like that depicted in Figure 10.17. The main observation here is that the permeability of air is far below that of ferromagnetic materials and thus the gap will exhibit a relatively large reluctance compared to its path length. The obvious question then is, why would we use a gap? One possibility is an electro-magnetic relay, the internals of which are illustrated in Figure 10.18.

Restoring spring

e

Switch

contact

Figure 10.17

Analogous electrical circuit for a system with an air gap.

R V

Figure 10.18

Internals of an electrical relay.

---


# PDF Page 339

To create a relay, we place one portion of the core on a hinge which can be held open with a small spring. This creates the air gap (to the immediate left of the core in the Figure). If we apply a sufficiently large current, the resulting magnetic flux will be enough to overcome the spring tension and close the second piece onto the first (i.e., magnetic attraction). Once this happens, the gap disappears, reducing the reluctance around the loop. The system will stay closed until the coil current is turned off and the restoring spring pulls apart the two sections again. We add insulated metal contacts to the moving section and what we end up with is a heavy duty switch that is “thrown” by a controlling current rather than a mechanical lever moved by a human.

It is worth repeating that for air gaps, instead of a BH curve we can use Definition  $1 0 . 1 1$  which shows that for air,  $H \approx 7 . 9 5 8 \mathrm { E } 5 ~ B$  or alternately, B ≈ 1.257E−6 H.

## Example 10.5

Given the magnetic system shown in Figure 10.19, assume the core is made of sheet steel. The cross section throughout is 3E−4 m2 . The path length of the main core is 8 cm and the path length of the gap is 1 mm. How many turns will the coil need in order for a coil current of 400 mA to achieve a flux of 1.2E−4 webers?

Figure 10.19 Magnetic system for Example 10.5.

The analogous circuit consists of a single source and two reluctances, one for the sheet steel core and a second for the air gap. This is shown in Figure 10.17. Further, the analogous KVL relation is: N turns gap

$$N I = H _ { s h e e t } l _ { s h e e t } + H _ { g a p } l _ { g a p }$$

For this table there will be two rows, one for the sheet steel core and one for the air gap. As we have seen, the flux will be the same in both sections.

From there we can fill out some of the other values in the table resulting in:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1.2E−4      | 3E−4         | 0.4                |                            | 8E−2         |                |
| Gap         | 1.2E−4      | 3E−4         | 0.4                |                            | 1E−3         |                |

---


# PDF Page 340

The BH curve for sheet steel and Definition 10.11 for the air gap are used to transition to the right side, yielding:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1.2E−4      | 3E−4         | 0.4                | 63                         | 8E−2         |                |
| Gap         | 1.2E−4      | 3E−4         | 0.4                | 3.183E5                    | 1E−3         |                |

## The Hl “drops” are filled in:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 1.2E−4      | 3E−4         | 0.4                | 62                         | 8E−2         | 5.0            |
| Gap         | 1.2E−4      | 3E−4         | 0.4                | 3.183E5                    | 1E−3         | 318.3          |

Using our KVL analogy, the total “drop” is 5.0 At + 318.3 At, or 323.3 ampturns. The coil current was specified as being 400 mA. Therefore:

$$N = \frac { H I } { I }$$

 $N = \frac { 3 2 3 . 3 \text { A t } } { 4 0 0 \text { m a x } }$  N ≈ 808 turns

And finally, an example using two coils.

## Example 10.6

Given the magnetic system shown in Figure 10.20, assume the core is made of sheet steel. The cross section throughout is 3E−4 m2 and the length of the core is 20 cm. Coil one consists of 2000 turns and coil two consists of 500 turns. If a current of 120 mA into coil one achieves a flux of 2.4E−4 webers, determine the current of coil 2. Figure 10.20 Magnetic system for Example 10.6.

The analogous circuit consists of two voltage sources and a single reluctance for the sheet steel core. This is illustrated in Figure 10.21.

N2

---


# PDF Page 341

## The analogous KVL relation is:

$$N _ 1 I _ 1 - N _ 2 I _ 2 = H _ { s h e e t } l _ { s h e e t }$$

Figure 10.21 Analogous electrical circuit for the system of Figure 10.20.

As we are seeking I2, we can rearrange this equation into a more useful form: R

$$N _ 2 I _ 2 = N _ 1 I _ 1 - H _ { s h e e t } I _ { s h e e t }$$

Only one row will be required for this table. We fill out the obvious values in the table resulting in:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 2.4E−4      | 3E−4         | 0.8                |                            | 0.2          |                |

The BH curve for sheet steel is used to transition to the right side:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 2.4E−4      | 3E−4         | 0.8                | 100                        | 0.2          |                |

## The Hl “drop” is computed:

| Section     | Flux Φ (Wb) | Area A (m2 ) | Flux Density B (T) | Magnetizing Force H (At/m) | Length l (m) | “Drop” Hl (At) |
|-------------|-------------|--------------|--------------------|----------------------------|--------------|----------------|
| Sheet Steel | 2.4E−4      | 3E−4         | 0.8                | 100                        | 0.2          | 20             |

Using our KVL analogy, we find:

$$N _ 2 I _ 2 = N _ 1 I _ 1 - H _ { s h e e t } l _ { s h e e t }
N _ { 2 } I _ { 2 } = 2 0 0 0 \, \mathrm { t u r n s } \times 1 2 0 \, \mathrm { m A } - 2 0 \, \mathrm { A t }
N _ 2 I _ 2 = 2 4 0 \text { A t } - 2 0 \text { A t }
N _ { 2 } I _ { 2 } = 2 2 0 \, \mathrm { A t }$$

Coil two was specified as having having 500 turns, therefore its current is:

I 2 = 500 turns 220 At  $I _ 2 = 4 4 0 \text { m A }$

---


# PDF Page 342

An item of key importance is that the preceding example must make use of an AC current in order to function as described. A DC current will not produce the predicted results. The reason for this goes back to Definition 10.1 and Equation 10.2: Unless the flux is changing relative to the conducting coil, no voltage will be induced in a coil. So, while a DC input current will create a flux in the core, that flux will be static and unchanging. Consequently, the second coil will not produce an output. In contrast, an AC current smoothly varies in amplitude and polarity. This creates a smoothly varying magnetic flux which in turn allows a voltage to be induced in the second coil.

Assuming for a moment that an AC current was used in the preceding example, notice that the current is nearly four times higher in coil two than in coil one. If we had been able to reduce the core “drop” to zero, perhaps by reducing the core's reluctance to a negligible value, then the current would have been increased precisely by a factor four (to 480 mA versus 440 mA). This is the same as the ratio of the number of turns of coil one to the number of turns of coil two, and is known as the turns ratio. It is a key parameter describing transformers, which just happens to be the subject of the next section.

## 104 Transformers

Transformers have been in wide use in the electrical industry for over a century. Beginning with Michael Faraday and working through a sequence of scientists and inventors, the fundamentals of modern transformer design had been established by the late 1800s.

Transformer have three basic uses:

• Voltage scaling.  
• Isolation.  
• Impedance matching.

Transformers range from very small units used in communications systems up to large power distribution units many times the size of an adult human. A couple of transformers typical of the type used in consumer electronics devices is shown in Figure 10.22. These devices are designed to handle standard residential AC input voltages (120 volts in North America, 220 to 240 volts in much of the remainder of the planet) and feeding circuits that demand perhaps 10 to 30 watts of power. The unit on the left is designed to be mounted directly onto a printed circuit board while the unit on the right is designed for chassis mount.

---


# PDF Page 343

Figure 10.22 Transformers suitable for consumer electronics devices. The unit on the left features four separate coils for enhanced flexibility.

In contrast, Figure 10.23 shows pole mounted transformers used to reduce typical North American residential distribution lines (in the vicinity of 15 kV) down to home voltage (120 volts). These transformers are capable of delivering 1000 or more times as much power as the transformers of Figure 10.22. The transformers in these figures by no means present the extremes. Transformers are available that are considerably smaller or larger than the ones pictured here.

Transformers exploit magnetic circuit theory for their operation, as illustrated previously in Example 10.6. In its most basic form, the device has two coils or windings; one for the input side (called the primary winding) and one for the output side (the secondary winding). It is possible to have multiple input and/or output windings. Such is the case for the transformer on the left side of Figure 10.22; it has two input primary coils and two secondary coils. This allows for a variety of interconnection options, as we shall see. A typical schematic symbol is shown in Figure 10.24. This symbol is appropriate for the magnetic system of Figure 10.20 which featured two coils. The vertical lines in the symbol represent the magnetic core.

Figure 10.23

A cluster of three residential power transformers.

## Voltage Scaling and Isolation

A particularly important transformer parameter is the ratio of the number of turns on the primary coil  $( N _ { P } )$  to the number of turns on the secondary coil  $( N _ { S } )$ . This is denoted N, and referred to as the turns ratio.

N = N P N (10.13)

---


# PDF Page 344

As the two windings are on the same core and ideally see the same flux, the voltage ratio of the primary to secondary will be equal to N for an ideal lossless transformer. Thus, if  $N { = } 1 0$  and the primary voltage  $( V _ { P } )$  is  $6 0$  volts, the secondary voltage  $( V _ { S } )$  will be 6 volts. Thus:

$$V _ S = \frac { V _ P } { N }$$

(10.14)

The primary and secondary appear as  $^ { \epsilon } N P ^ { * }$  potentials in the magnetic circuit, therefore, the current will change inversely with N. For example, if N=10 and the primary current is 1 amp, the secondary current will be 10 amps. Thus:

| \$I _ S = N I _ P\$ | - | (10.15) |
|---------------------|---|---------|
|---------------------|---|---------|

It is important to note that the product of primary current and voltage must equal the product of secondary current and voltage for an ideal transformer. Such a device does not dissipate power but rather transforms it (hence the name).

Figure 10.24

Schematic symbol for a simple

transformer.

 $V _ S I _ S = V _ P I _ P$  (10.16)

Real world devices will exhibit some loss due to finite winding wire resistance, nonideal behavior of the magnetic circuit and the like. Instead of a power dissipation rating, power transformers are given a VA (volt-amps) rating, typically thought of as secondary voltage times maximum secondary current. Transformers like the ones pictured in Figure 10.22 have ratings in the range of 10 to 30 VA. Generally, the higher the VA rating, the larger and heavier the transformer. On the other hand, applications using signal transformers in communications systems tend to focus on the turns ratio and not on the VA rating as the associated voltages and currents tend to be small. Their goal generally is to increase the amplitude of a signal voltage.

Also, because there is no direct electrical connection between the primary and secondary, the transformer may be used solely for isolation. This is a safety feature. If N=1, then there is no change in the voltage being presented to the device, ideally.

Example 10.7

A microphone feeds a small transformer which is used as the first stage of a preamplifier. The transformer has a primary winding of 50 turns and a secondary winding of 250 turns. Assuming an ideal transformer, determine the output voltage of the transformer if the signal from the microphone is 35 microvolts.

As this is an ideal transformer, the turns ratio indicates how much the input voltage is scaled. First we use Equation 10.13 to determine the turns ratio.

---


# PDF Page 345

$N = \frac { 5 0 } { 2 5 0 }$  N = 0.2

Now we use Equation 10.14 to determine the secondary voltage.

$$V _ S = \frac { V _ P } { N }$$

VS = 35μ V 02

$$V _ { s } = 1 7 5 \, \mathrm { { u V } }$$

Power applications will make use of N to scale the voltage in order to create a more appropriate or efficient level. If the voltage is brought down (N>1), it is referred to as a step-down transformer. If N<1, it is referred to as a step-up transformer. For example, a consumer electronics product may require a modest DC voltage for its operation, say 15 or 20 volts. To achieve this, the standard North American residential “wall” voltage of 120 volts may be reduced using a step-down transformer with N=5. This would result in a secondary voltage of 24 volts that could then be rectified, filtered, and regulated to the desired DC level. Conversely, a step-up transformer could be used to create a much higher secondary potential (for example, in long distance power transmission to reduce I 2R losses). For some applications, split secondaries or multiple secondaries may be used. A center tap is relatively common and is used to divide the secondary into two equal voltage sections (e.g., a 24 volt center-tapped secondary would behave as two 12 volt secondaries in series). The schematic symbol for a transformer with a centertapped secondary is shown in Figure 10.25.

Multiple secondaries are also common and are more flexible than a center-tapped secondary. Multiple secondaries can be combined in series to increase the secondary voltage or combined in parallel to increase secondary current capacity (i.e, load current).

Figure 10.25

Schematic symbol for a transformer with a centertapped secondary.

Example 10.8

The power transformer shown in Figure 10.26 has turns ratio of 10. If the primary is connected to a 120 volt source and the secondary is connected in series with a 32 Ω load resistor, determine the current through the load resistor. Assume this is an ideal transformer.

The turns ratio indicates secondary voltage via Equation 10.4.

Figure 10.26

Circuit for Example 10.8.

i

---


# PDF Page 346

$$V _ S = \frac { 1 2 0 \text { V } } { 1 0 }$$

$$V _ S = 1 2 \text { V }$$

Ohm's law can be used to find the secondary current.

I S = RL V S I S = 32Ω 12V I S = 375mA

As mentioned earlier, transformers work with AC voltages and currents. Unlike the consistent polarity of DC sources, AC (literally, Alternating Current) flips back and forth in voltage polarity and current direction. In order to determine the phase relationship between the primary and secondary, transformers use “dot notation”. The dot indicates the positive polarity of voltage. This is illustrated in the circuit of Figure 10.27.

Figure 10.27

Transformer dot convention.

On the primary side, the current flows into the dot and establishes the positive reference. In this case, the primary is seen as the load for the source, E. On the secondary side, current flows out of the dot and also notates the positive reference because the secondary is seen as the source for the load, R.

## Impedance Matching

The third use of the transformer is impedance matching. Impedance is an AC phenomenon that consists of both resistance and reactance (an ohmic value associated with capacitors and inductors). The symbol for impedance is Z. Although impedance is measured in ohms, it differs from ordinary resistance in that it is a vector quantity and has a phase angle. For our present purposes, we can ignore this distinction.27

<span id="page-345-0"></span>

27 The concept of impedance is covered in great detail in the companion text, AC Electrical Circuit Analysis, another free OER title.

---


# PDF Page 347

Because both the voltage and current are being scaled, the source's “view” of the load changes. The impedance seen by the source can be defined via Ohm's law as the voltage it produces divided by its output current.

$$Z _ P = \frac { F _ P } { I _ p } \quad ( 1 0 . 1 7 )$$

From Equation 10.14, we know that  $V _ { P } = V _ { S } \cdot N .$  Substituting this into Equation 10.17 yields:

$$Z _ P = \frac { V _ S N } { I _ p } \quad ( 1 0 . 1 8 )$$

From Equation 10.15, we know that  $I _ { P } = I _ { S } / N$ . Substituting this into Equation 10.18 yields:

$$Z _ p = \frac { V _ s N ^ 2 } { I _ s } \quad ( 1 0 . 1 8 )$$

By definition,

| ZS = I V S S | (10.19) |
|--------------|---------|
|--------------|---------|

Combining Equations 10.18 and 10.19 leaves us with:

| Z P = N 2 ZS | (10.20) |
|--------------|---------|
|--------------|---------|

Thus, the impedance seen by the source is the secondary impedance times the square of the turns ratio. This is called the reflected impedance.

## Example 10.9

Assume that the transformer shown in Figure 10.27 has turns ratio of 5. If the primary is connected to an 20 volt source and the secondary is connected to an 8 Ω load resistor, determine the primary current and the reflected impedance. Assume this is an ideal transformer.

First we'll use Equation 10.20 to find the reflected impedance seen in the primary.

---


# PDF Page 348

$Z _ p = N ^ 2 Z _ S$  Z P = 5 2×8Ω  $Z _ p = 2 0 0 \, \Omega$ 

Ohm's law can be used to find the primary current.

 $I _ P = \frac { F _ P } { R _ P }$  I P = 200Ω 20V

$$I _ { p } = 1 0 0 \, \mathrm { m A }$$

Here is where impedance matching comes in. In the preceding example, if the source, E, had a large internal resistance compared to the load resistance, R, and there was no transformer, there would be considerable loss in the system. For example, if the source impedance was 10 Ω and it was directly connected to the 8 Ω load without the transformer, the resulting voltage divider would cause a great deal of internal power dissipation in the source leading to inefficiency. On the other hand, in the given circuit with transformer, the source sees a reflected impedance of 200 Ω. The resulting voltage divider between 200 Ω and the 10 Ω internal resistance of the source will cause very little loss, yielding a much more efficient transfer.

## 10.5 Summary

This chapter has extended the material presented in Chapter 9 on inductance into the realm of magnetic circuits. We began with the concept of electromagnetic induction, which in simple terms states that if a conductor experiences changing magnetic lines of force, then a voltage will be induced in that conductor. This concept is exploited by an array of different devices including electric motors, generators, relays, loudspeakers, microphones, and other transducers and sensors. For example, dynamic loudspeakers and microphones both make use of a coil of wire suspended in a fixed magnetic field. In the case of the loudspeaker, the signal fed into the coil creates a changing magnetic field that interacts with the permanent magnet's field and causes an attached diaphragm to vibrate against the air, which in turn creates sound. A dynamic microphone works in an opposite manner. Sound waves cause a diaphragm to vibrate back and forth. This diaphragm is attached to a coil, and the motion of the coil within the permanent magnet's field causes a voltage to be induced in the coil. This voltage can then be amplified by electronic circuitry.

Magnetic circuits are constructed by creating one or more coils of wire wrapped around a core that is made of a ferromagnetic material such as steel. A key part of analyzing magnetic circuits is Hopkinson's law (also called Rowland's law), which is the magnetic circuit version of Ohm's law. In this analogy, magnetic flux is likened

---


# PDF Page 349

to current flow, magnetic reluctance stands in for resistance, and magnetomotive force is analogous to electromotive force (i.e., voltage). Further, the magnetomotive force is the product of the number of turns in a coil and the current through said coil, or NI. When current is passed through the coil, a magnetizing force, H, and an associated magnetic flux are created. Given this, the core material will have a corresponding flux density, B. The linkage between B and H is found through a BH curve for that particular material. BH curves are non-linear for ferromagnetic materials. They also exhibit hysteresis, meaning that the recent operational history of the material plays a role in its current state. Every element of the core has a certain reluctance and thus exhibits an analogous “voltage drop”. These “drops” must add up to the NI “rises” of the coil(s), in a KVL analogy.

Transformers use one or more primary coils to transform an input voltage into one more output voltages appearing on secondary coils. The ratio between the number of turns of the primary coil to the number of turns of the secondary coil is called the turns ratio, N. The secondary voltage is equal to the primary voltage divided by N while the secondary current is equal to the primary current times N. If N is greater than one, we have a step-down transformer (reducing the voltage), and if N is less than one, we have a step-up transformer (increasing the voltage). Ideally, transformers do not dissipate power. Thus, they do not have a power rating, but instead have a VA (volt-amps) rating to indicate their capacity. Transformers can also be used for impedance matching to increase the efficiency of a system. The impedance seen by the source on the primary is equal to the secondary impedance times the square of the turns ratio. This is called the reflected impedance.

## Review Questions

1. Describe the concept of electromagnetic induction.  
2. Describe Ohm's law for magnetic circuits (Hopkinson's or Rowland's law).  
3. Describe hysteresis.  
4. Define residual magnetism and coercivity.  
5. Outline the operation of a relay.  
6. What are some of the uses of transformers?  
7. What is turns ratio? How does it affect voltage and current in the primary and secondary?  
8. What is the difference between a step-up and a step-down transformer?  
9. What is reflected impedance?

---


# PDF Page 350

## Analysis

1. In the magnetic circuit shown in Figure 10.1, assume the cross section is 1 cm by 1 cm with a path length of 8 cm. The entire core is made of sheet steel and there are 100 turns on the winding. Determine the current to establish a flux of 8E−5 webers.

Figure 10.1

N turns

2. Repeat problem 1 using cast steel for the core.  
3. Given the core shown in Figure 10.1, assume the cross section is 2 cm by 2 cm with a path length of 10 cm. The entire core is made of cast steel and there are 200 turns on the winding. Determine the current to establish a flux of 4E−4 webers.  
4. Repeat problem 3 using sheet steel for the core.

---


# PDF Page 351

5. In the magnetic circuit shown in Figure 10.1, assume the cross section is 1 cm by 1 cm with a path length of 8 cm. The entire core is made of sheet steel. Determine the number of turns required to establish a flux of 8E−5 webers given a current of 50 mA.  
6. Given the core shown in Figure 10.1, assume the cross section is 2 cm by 2 cm with a path length of 10 cm. The entire core is made of sheet steel Determine the number of turns required to establish a flux of 4E−4 webers given a current of 200 mA.  
7. In the magnetic circuit shown in Figure 10.2, assume the cross section is 1 cm by 1 cm. Section A is sheet steel with a path length of 6 cm. Section B is cast steel with a length of 2 cm. There are 500 turns on the winding. Determine the current to establish a flux of 5E−5 webers.

Figure 10.2

N turns

8. In the magnetic circuit shown in Figure 10.2, assume the cross section is 1 cm by 1 cm. Section A is sheet steel with a path length of 6 cm. Section B is cast steel with a length of 2 cm. Determine the number of turns on the coil to establish a flux of 6E−5 webers with a current of 50 mA.  
9. A transformer is shown in Figure 10.3, assume the cross section is 5 cm by 5 cm. The core is sheet steel with a path length of 20 cm. N1 is 500 turns and N2 is 200 turns. Determine the secondary current (I2) if a primary current (I1) of 1 amp establishes a flux of 1.5E−3 webers.

I1

Figure 10.3

10. Given the same conditions of problem 9, alter the secondary turns (N2) so that the secondary current (I2) is 3 amps given the original primary current of 1 amp.

---


# PDF Page 352

11. In general, how would the performance noted in problem 9 change if cast steel was substituted for sheet steel?  
12. Given the results of problems 9 through 11, what does the ratio of N1 to N2 represent in terms of idealized performance, and what steps should be taken to make the transformer operate as close to ideal as possible?  
13. Given the magnetic circuit shown in Figure 10.4, assume the cross section is 1 cm by 2 cm with a path length of 6 cm. The entire core is made of sheet steel with the exception of a 1 mm air gap. Determine the current required to establish a flux of 8E−5 webers if N = 1000 turns.

Figure 10.4

| N turns | gap |
|---------|-----|
|---------|-----|

14. Using the data given in problem 13, determine the number of turns required to establish the same flux when the input current is 200 mA.  
15. An ideal transformer has a 6:1 voltage step-down ratio. If the primary is driven by 24 VAC and the load is 100 Ω, determine the load voltage and current, and the primary side current.  
16. A 120 VAC transformer is specified as having a 36 volt center-tapped secondary. If each side of the secondary is connected to its own 50 Ω load, determine the load currents and the primary side current.  
17. An ideal transformer has a 12:1 voltage step-down ratio. If the secondary is connected to a 10 Ω load, what impedance is seen from the primary side?  
18. An ideal transformer has a 1:5 voltage step-up ratio. If the secondary is connected to a 2 Ω load, what impedance is seen from the primary side?

## Design

19. A step-down transformer with N=8 has a 15 volt RMS secondary which is connected to a load with an effective value of 5 Ω. Determine the minimum acceptable VA rating of the transformer.

---


# PDF Page 353

20. A step-up transformer with N=.5 is driven from a 120 VAC source. The secondary is connected to a load with an effective value of 150 Ω. Determine the minimum acceptable VA rating of the transformer.

## Challenge

21. A transformer specified as having a 120 VAC primary with an 18 volt secondary is accidentally connected backwards, with its secondary connected to the source and its primary connected to a 16 Ω load. Determine the load current in both the normal and reversed connections. Also determine the required transformer VA rating for both connections.  
22. Consider the distributed public address system for an airport as shown in Figure 10.5. It consists of an audio power amplifier with a nominal 70 volt RMS output that is connected to four remote loudspeakers, each separate from the others and some 150 meters away from the amplifier. Each loudspeaker assembly includes a 10:1 voltage step-down transformer that feeds the loudspeaker impedance of 8 Ω (resistive) off its secondary. These four lines are fed in parallel by the amplifier. Determine the power delivered to each loudspeaker and the total current delivered by the power amplifier. Assume the transformers are ideal and ignore any cable resistance.

Figure 10.5

## IEC

## I

23. Continuing with the preceding problem, assume that the wiring connecting each transformer back to the amplifier is AWG 22. Determine the power lost in each of the 150 meter long sections of dual cable. Further, suppose the system is reconfigured without the transformers and the output of the amplifier is lowered to 7 volts RMS to compensate. Determine the power lost in each of the cable feeds under the new configuration.

---


# PDF Page 354

## Simulation

24. Use a transient analysis to verify the results of problem 15.  
25. Use a transient analysis to verify the results of problem 16.

---


# PDF Page 355

## Appendix A

## Standard Component Sizes

Passive components (resistors, capacitors and inductors) are available in standard sizes. The tables below are for resistors. The same digits are used in subsequent decades up to at least 1 Meg ohm (higher decades are not shown). Capacitors and inductors are generally not available in as many standard values as are resistors. Capacitors below 10 nF (.01 μF) are usually available at the 5% standard digits while larger capacitances tend to be available at the 20% standards.

## 5% and 10% standard values, EIA E24 and EIA E12

|      | 20% values (seldom used) are every fourth value starting from 10 |    |   |                               | 10% values (EIA E12) are bold |    |   |      |      |    |      |      |   |    |   |   |    |    |    |    |
|------|------------------------------------------------------------------|----|---|-------------------------------|-------------------------------|----|---|------|------|----|------|------|---|----|---|---|----|----|----|----|
|      |                                                                  |    |   | (i.e., every other 10% value) |                               |    |   |      |      |    |      |      |   |    |   |   |    |    |    |    |
| 10   | 11                                                               |    | - |                               | 12                            | 13 | - |      | 15 - |    | 16 - | 18 - |   | 20 | - |   | 22 | 24 | 27 | 30 |
| 33 - |                                                                  | 36 |   | -                             | 39                            | 43 |   | 47 - |      | 51 |      | 56   | - | 62 |   | - | 68 | 75 | 82 | 91 |

## 1% and 2% standard values, EIA E96 and EIA E48

|      | 2% values (EIA E48) are bold |      |      |      |      |      |      |      |      |      |      |
|------|------------------------------|------|------|------|------|------|------|------|------|------|------|
| 10.0 | 10.2                         | 10.5 | 10.7 | 11.0 | 11.3 | 11.5 | 11.8 | 12.1 | 12.4 | 12.7 | 13.0 |
| 13.3 | 13.7                         | 14.0 | 14.3 | 14.7 | 15.0 | 15.4 | 15.8 | 16.2 | 16.5 | 16.9 | 17.4 |
| 17.8 | 18.2                         | 18.7 | 19.1 | 19.6 | 20.0 | 20.5 | 21.0 | 21.5 | 22.1 | 22.6 | 23.2 |
| 23.7 | 24.3                         | 24.9 | 25.5 | 26.1 | 26.7 | 27.4 | 28.0 | 28.7 | 29.4 | 30.1 | 30.9 |
| 31.6 | 32.4                         | 33.2 | 34.0 | 34.8 | 35.7 | 36.5 | 37.4 | 38.3 | 39.2 | 40.2 | 41.2 |
| 42.2 | 43.2                         | 44.2 | 45.3 | 46.4 | 47.5 | 48.7 | 49.9 | 51.1 | 52.3 | 53.6 | 54.9 |
| 56.2 | 57.6                         | 59.0 | 60.4 | 61.9 | 63.4 | 64.9 | 66.5 | 68.1 | 69.8 | 71.5 | 73.2 |
| 75.0 | 76.8                         | 78.7 | 80.6 | 82.5 | 84.5 | 86.6 | 88.7 | 90.9 | 93.1 | 95.3 | 97.6 |

---


# PDF Page 356

## Appendix B

## Methods of Solution of Linear Simultaneous Equations

Some circuit analysis methods, such as nodal analysis and mesh analysis, yield a set of linear simultaneous equations. There will be as many equations as there are unknowns. For example, a particular circuit might yield three equations with three unknown currents (often referred to as a “3 by 3” for the matrix it creates). There are several techniques that may be used to solve this system of equations. The methods include graphical, substitution, Guass-Jordan elimination and determinants (determinants may be solved via Cramer's Rule/Sarrus’ Rule or via expansion by minors).

## Graphical

Graphical solutions involve plotting the individual equations on graph paper. The location of where the lines cross is the solution to the system (i.e., values that satisfy all of the equations). This technique will not be discussed further because it is only practical for two unknowns. It would be very difficult to draw something like a four dimensional graph for four equations with four unknowns!

## Substitution

The idea here is to write one of the equations in terms of one of the unknowns and then substitute this back into one of the other equations resulting in a simplified version. This process is iterated for as many unknowns as the system includes. Take for example the following 2x2:

10 = 20I1 + 8I2 2 = 8I1 + 4I2

Solve the second equation for I2.

2 = 8I1 + 4I2 4I2 = 2 − 8I1 I2 = 0.5 − 2I1

Substitute this back into the first equation and expand/simplify/solve.

10 = 20I1 + 8I2 10 = 20I1 + 8(.5 − 2I1) 10 = 20I1 + 4 − 16I1 10 = 4I1 + 4 I1 = 1.5

---


# PDF Page 357

2 = 8I1 + 4I2 2 = 8(1.5) + 4I2 2 = 12 + 4I2 4I2 = −10 I2 = −2.5

For a 3x3, this process is iterated as follows: Equation 2 would be solved for I3 and this would be substituted back into equation 1 yielding a new equation (let’s call it A) with only I1 and I2 terms. Similarly, Equation 3 would be solved for I3 and this would be substituted back into equation 2 yielding a new equation (let’s call it B) with only I1 and I2 terms. Equations A and B now make a 2x2 with I1 and I2 as the unknowns and can be solved as outlined above. This would yield values for I1 and I2 which could then be substituted into one of the three original equations to obtain I3. While the substitution method is perfectly valid for an arbitrarily sized system, it proves cumbersome as the system gets larger.

## Gauss-Jordan Elimination

In some respects, Gauss-Jordan is similar to substitution but it tends to involve less overhead for larger systems and thus is generally preferred. This method involves multiplying one equation by a constant such that when it is subtracted from another equation, one of the unknown terms disappears. The process is then iterated for as many unknowns exist in the system. Using the same example from before:

10 = 20I1 + 8I2 2 = 8I1 + 4I2

Multiply the second equation by the ratio of the coefficients for I2 (8/4 = 2).

2 = 8I1 + 4I2 4 = 16I1 + 8I2

Subtract this new equation from the first equation. The I2 terms will cancel leaving just I1.

10 = 20I1 + 8I2 4 = 16I1 + 8I2 6 = 4I1 I1 = 1.5

Substitute this result back into one of the original equations to obtain I2. For a 3x3, iterate as follows: Using equations 1 and 2, multiply equation 2 by the ratio of the coefficients for I3. Subtract this equation from equation 1 to generate a new equation (let’s call it equation A) that only has I1 and I2 as unknowns. Using equations 2 and 3, multiply equation 3 by the ratio of the coefficients for I3. Subtract this equation from equation 2 to generate a new equation (let’s call it equation B) that only has I1 and I2 as unknowns. Equations A and B now make a 2x2 with I1 and I2 as the unknowns and can be solved as outlined previously. This would yield values for I1 and I2 which could then be substituted into one of the three original equations to obtain I3. Like the substitution method, Gauss-Jordan grows rapidly as the system size increases. The process tends to be formulaic though, and thus easier to handle.

---


# PDF Page 358

## Determinants

Determinants revolve around the concept of a matrix which itself is little more than an ordered collection of coefficients and/or constants. It is imperative that the unknowns be in the same order in each equation (i.e., I1 ascending to IX left to right) A simple coefficient matrix for the original 2x2 example is:

20 8 8 4

The resultant value (properly referred to as the determinant) for a 2x2 matrix such as this may be solved using Sarrus’ Rule: Simply multiply the two values along the upper right-lower left diagonal and then subtract that product from the product of the two values found along on the upper left-lower right diagonal. In this example that’s:

## 20\*4 − 8\*8 = 16

A solution involves dividing one determinant by another determinant (Cramer's Rule). That is, each matrix is solved for its resultant value and then these two values are divided to determine the final answer. One of these matrices will be the coefficient matrix just discussed. This will be placed in the denominator. The numerator matrix is a modified version of the basic coefficient matrix. It is created by replacing one column of coefficients with the constant values from the original system of equations. For example, the numerator matrix used to find I1 would replace the first column (the I1 coefficients 20 and 8) with the constants 10 and 2:

10 8

2 4

The resultant value is 40 − 16 or 24.

Similarly, the numerator matrix for I2 would replace the I2 coefficients in the second column (8 and 4) with the constants 10 and 2:

20 10 8 2

The resultant value is 40 − 80 or −40. To find any particular unknown, simply divide the modified matrix by the basic coefficient matrix.

|               | 10 | 8 |
|---------------|----|---|
|               | 2  | 4 |
| I1 = -------- |    |   |
|               | 20 | 8 |
|               | 8  | 4 |
|               | 24 |   |
| I1 = ---      |    |   |
|               | 16 |   |

---


# PDF Page 359

I1 = 1.5

In like fashion I2 is found:

|               | 20  | 10 |
|---------------|-----|----|
| 8             |     | 2  |
| I2 = -------- |     |    |
| 20            |     | 8  |
| 8             |     | 4  |
|               | −40 |    |

I2 = -----

16

I2 = −2.5

Sarrus’ Rule may also be used with a 3x3 matrix. This is achieved by extending the matrix. Fourth and fifth columns are added to the right of the 3x3 matrix by simply making copies of the first two columns. This creates three right to left diagonals with three values each and three left to right diagonals with three values each. The three values along each diagonal are multiplied together. The three right to left products are then subtracted from the sum of the three left to right products yielding a single resultant value (the determinant). To create the modified numerator matrix, replace the coefficient column of interest with the constant terms and then replicate columns one and two. For example, given these three equations:

10 = 20I1 + 8I2 + 3I3 2 = 7 = 8I1 + 4I2 + 5I3 3I1 + 5I2 + 6I3

The basic coefficient matrix (i.e., denominator) is:

20 8 3 8 4 5 3 5 6

| The extended matrix is: |   |   |    |   |
|-------------------------|---|---|----|---|
| 20                      | 8 | 3 | 20 | 8 |
| 8                       | 4 | 5 | 8  | 4 |
| 3                       | 5 | 6 | 3  | 5 |

The result is:

20\*4\*6 + 8\*5\*3 + 3\*8\*5 − 3\*4\*3 − 20\*5\*5 − 8\*8\*6

Sarrus’ Rule does not work beyond 3x3.

---


# PDF Page 360

## Expansion by Minors

Expansion by Minors is another method that may be used to generate a determinant solution. This involves breaking the matrix into a series of smaller matrices (minors) that are combined using row-column coefficients. The position of these coefficients will also indicate whether the determinant of any particular sub-matrix is added or subtracted to the total.

The first step is to establish a single row or column from which to derive the coefficients. This can be any horizontal row or vertical column (no diagonals). Each element of the chosen row or column determines the associated minor (essentially, that which is left over). Consider the 3x3 used previously:

20 8 3 8 4 5 3 5 6

Choosing the top row yields coefficients of 20, 8 and 3. For each of these, blot out its row and column and see what is left. This leaves three 2x2 matrices, one for each coefficient. Multiply each coefficient by the determinant of its 2x2 matrix. To determine whether this result is added or subtracted to the others, the sign may be found using the following map for the coefficients:

+ − + + + etc. + etc. etc.

The origin in the upper left is positive and the signs continually alternate across from it and down from it. The result using the top row for the coefficients is found thus (the 2x2 matrices are bold red for clarity):

4 5 8 5 8 4 20 \* 5 6 − 8 \* 3 6 + 3 \* 3 5

If the second column was used instead (8, 4, 5), the result is found like so:

8 5 20 3 20 3 −8 \* 3 6 + 4 \* 3 6 − 5 \* 8 5

In closing, whichever method is used, always look for null coefficient terms (that is, places in the equations and matrices where the coefficients are zero). Smart use of these can considerably simplify the computations as there are few mathematical operations easier than multiplying by zero. For example, if a particular row of a matrix contains a few zeros, that would be a good candidate for the coefficient row when using expansion by minors because some 2x2 minors need not be computed (they will just be multiplied by the zero coefficient).

---


# PDF Page 361

## Appendix C

## Equation Proofs

## Maximum Power Transfer: Refining the Maximizing Value of P = R/(R^2 +2R+1)

While the algebraic and graphing technique explored in Chapter 6 leads to a proper answer, it is incomplete. For the ultimate value we can use a little differential calculus. Examining the curve of the function indicates a single peak, and thus we may find the corresponding value by taking the first derivative of the function, setting it to zero (i.e., find the point where the slope goes to zero), and solving for R. There are three basic techniques for determining the derivative of the equation above: using quotient rule, using product rule, and using chain rule. The quotient rule is perhaps the most obvious route although not necessarily the most efficient.

The quotient rule states that the derivative of a quotient is

f(x) is R and therefore f '(x) is 1.

$$g ( x )$ is $\mathrm { R ^ { 2 } + 2 R + 1 }$ and therefore $g ' ( x )$ is $2 \mathrm { R } + 2 .$$

Note that for simplicity, g(x) may also be written as (R+1)2 .

Plugging these values into the quotient formula yields

$$\frac { d P } { d P } = \frac { ( R + 1 ) ^ 2 \cdot R ( 2 R + 2 ) } { ( P + 1 ) ^ 2 - \sqrt { ( 2 R + 2 ) } }$$

This may be simplified to

P-1-R^2\$ dR (R + 1)

For dP/dR to be zero, R must equal 1, meaning that maximum power is developed in the load when the load resistance matches the resistance of the driving source.

QED

---


# PDF Page 362

## Exponential Charge and Discharge Equations

Utilizing a simple series RC circuit, such as depicted in the accompanying figure, we may write an expression for the natural discharge of the capacitor using KCL. We shall assume that the capacitor has some initial starting voltage,  $v _ { C } ( 0 ) = v _ { \theta } .$  Looking at node A, the total current entering and leaving this node must be 0. Expressing this using the fundamental current/voltage relationships for capacitors and resistors gives us:

$$C \frac { d v _ 0 } { d t } + \frac { v _ 0 } { R } = 0$$

Applying a little algebra:

 $\frac { d v _ e } { d t } + \frac { v _ 0 } { R C } = 0$  dvC v 0 = − RC 1 dt

Remember, the voltage at  $t = 0$  is  $v _ { 0 }$  and at time  $t$  is  $v _ { C } ( t ) .$  Integrating will allow us to obtain an expression for vC(t). Using x and y as variables of integration yields:

vC (t) v ∫ dx x =− RC∫ 1 t 0 dy

Using the rule regarding natural logs, this can be written as:

$$\ln \left ( \frac { y _ e ( t ) } { v _ 0 } \right ) = - \frac { 1 } { R C } t$$

And solving for  $v _ { C } ( t )$  we discover:

vC (t) = v0 ϵ − RC t

Finally, given that RC = τ and that the starting voltage for the capacitor normally would be its fully charged value; that of the associated voltage source E, we find:

 $v _ C ( t ) = E \epsilon ^ { - \frac { t } { \tau } }$  (discharge phase)

The equation above also describes the shape of the current (and hence the resistor voltage) during the charge phase, and therefore to satisfy KVL during this phase we find:

$$v _ C ( t ) = E \left ( 1 - \epsilon ^ { - \frac { t } { \tau } } \right ) \quad ( \text { c h a r g e p h a s e } )$$

---


# PDF Page 363

## Appendix D

## Answers to Selected Odd-Numbered Problems

## 1 Fundamentals

| 1. 14.54, 30060, 76.90, 0.0008475                   | 3. 5.1002, 1020.8, 1.0054, 0.000045781           |
|-----------------------------------------------------|--------------------------------------------------|
| 5. 2.361E1, 1.2E4, 7.632E3, 5.09E−3                 | 7. 4.156E1, 9.54000E5, 8.4035E1, 1.632E−4        |
| 9. 12E3 (or 12 k), 470, 6.5, 1.98E−3 (or 1.98 m)    | 11. 33.2, 313.6, 43E3 (or 43 k), 76E−6 (or 76 μ) |
| 13. 3.6E6, 16.74E3, 1.202E3, 217.3E3                | 15. 0.205, 1.21E−3, 301E3, 3.2E12                |
| 17. 482, 22.42, approx. 6.09E3 (6.08997E3), −4.14E6 | 19. 15.8, 4.734E3, 7E−3                          |
| 21. 320E6, 667E3, 307E−6                            | 23. 2 kg·m                                       |
| 25. 3 km/s                                          |                                                  |

---


# PDF Page 364

## 2 Basic Quantities

| 1. 33.858 volts to 34.542 volts                     | 3. 2 volt, 20 volt and 200 volt scales                                                                                       |
|-----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| 5. 6.81 volts to 7.19 volts                         | 7. 1.602E−7 coulombs                                                                                                         |
| 9. 1.248E20 electrons                               | 11. 0.4 amps                                                                                                                 |
| 13. 0.5 coulombs                                    | 15. 0.2 volts                                                                                                                |
| 17. 20 joules                                       | 19. 1492 watts                                                                                                               |
| 21. 24 watts                                        | 23. 82.9%                                                                                                                    |
| 25. 125 watts                                       | 27. 3 Ah                                                                                                                     |
| 29. 1200 hours                                      | 31. 160 ohms                                                                                                                 |
| 33. 8 ohms                                          | 35. 1200 ohms                                                                                                                |
| 37. 3.2 ohm-cm                                      | 39. yes, +2.26%                                                                                                              |
| 41. yes, −0.2%                                      | 43. 200 k, 68 k, 2.7 k                                                                                                       |
| 45. 3.3 M, 91, 390                                  | 47. 160 k to 240 k, 54.4 k to 81.6 k, 2.43 k to 2.97 k                                                                       |
| 49. 2.97 M to 3.63 M, 81.9 to 100.1, 370.5 to 409.5 | 51. yellow-violet-black-gold, red-red-orange-gold, orange-white-yellow-gold, brown-red-orange-gold, violet-green-brown-gold. |

---


# PDF Page 365

## 3 Series Resistive Circuits

1. 120 mA  
3. 1.44 W  
5. 15 V  
9. 20.6 k  
7. 33 V  
11. 40 mA  
13. 320 mW (200), 160 mW (100), 480 mW (source)  
17. 0.25 mA  
15. 6 V (2 k), 12 V (4 k), −6 V  
19. 15 mA, + − left to right on 200, + − top to bottom on 100, + − right to left on 500, + − top to bottom on source.  
21. 180 mW  $2 3 . 2 . 5$  V (50),  $0 . 5$  V (10),  $3$  V (60),  $V _ c = 3$  V, Vac = 3 V, Va = 6 V  
25. 200 mA, + − left to right on 25, + − top to bottom -  $2 7 . 2$  V (400), 1 V (200),  $V _ b = 1 0$  V,  $V _ c = 1$  V, on 10, + − right to left on 5, + − top to bottom on  $V _ { a c } = 1 1 \text { V }$  source.  $2 9 . \, 3 . 6$  V (2 k),  $1 4 . 4$  V (8 k),  $V _ { b } = 9 . 6$  V,  $V _ c = - 1 4 . 4 \text { V } , V _ { a c } = 2 0 . 4 \text { V }$   $3 1 . 3 5 \text { m A , } + - \text { l e f t t o r i g h t o n 4 0 0 , } + - \text { r i g h t t o l e f t }$  on 200, + − top to bottom on 12 V source, + − bottom to top on 9 V source.  
33. 1.8 mA, + − left to right on 2 k, + − right to left - on 8 k, + − top to bottom on sources.  
35.  $V _ b = 1 4 . 4$  V,  $V _ c = 9$  V,  $V _ { a c } = 6$  V  
37. 1 V, it's lower  
39. 20 V  
41. 40 V (20), 100 V (50)  
43. 12 V (4), 30 V (10), 15 V (5)  
45. 20 V at a, 0 V at b, 10 V halfway  
49. 5.5 V  
47. Change the 100 to 120  
51.  $R _ { l } = 6$  k,  $R _ { 2 } = 1 . 5$  k,  $R _ { 3 } = 5 0 0$   
53. 19.2  
55. Yes, 10 k

---


# PDF Page 366

## 4 Parallel Resistive Circuits

1. 80 Ω  
5. 4 mA down  
9. 219.5 mA (82), 264.7 mA (68), 484.2 mA (source)  
13. 333.3 μA (each 36 k), 250 μA (each 48 k)  
17. 1.6 A (10), 0.4 A (40), 16 V  
21. 145.5 mA (3 k), 218.2 μA (2 k), 36.37 μA (12 k), 0.4364 V  
25. 5.714 mA (5 k), 2.857 mA (each 10 k), 28.57 mA (1 k), 28.57 V  
29. 11.25 mA (2 k), 3.75 mA (6 k), 5 mA (4.5 k)  
33. 6.667 mA  
37. 3 k  
3. 14.3 Ω  
7. 120 mA (200), 480 mA (50), 600 mA (source)  
11. No. It is already the smallest current by an order of magnitude and this makes it smaller.  
15. 0.1915 mA (47 k), 1.765 mA (5.1 k), 5 mA (1.8 k)  
19. 50 mA (200), 25 mA (each 400), 10 V  
23. 2.571 mA (each 25 k), 0.8571 mA (75 k), higher because there is one less path for current flow.  
27. The voltage is larger but now negative, so it becomes more negative.  
31. 1.714 k  
35. 857 Ω

---


# PDF Page 367

## 5 Series-Parallel Resistive Circuits

| 1. 10 k with 30 k                                                                           | 3. None                                                                                   |
|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| 5. 200 with 300                                                                             | 7. None                                                                                   |
| 9. 12.5 k                                                                                   | 11. 23.3 k                                                                                |
| 13. 106 Ω                                                                                   | 15. 3 k                                                                                   |
| 17. Va = 2 V, Vb = 1.34 V, Vab = 0.662 V                                                    | 19. 0.4 mA (12 k), 0.4 mA (3 k), 0.8 mA (7.5 k)                                           |
| 21. Va = −18 V, Vb = −9.35 V, Vab = −8.65 V                                                 | 23. 903 μA (3.3 k), 602 μA (10 k), 301 μA (20 k)                                          |
| 25. Va = 100 V, Vb = 59.5 V, Vab = 40.5 V                                                   | 27. 15 mA (1 k), 3.75 mA (2.2 k), 3.75 mA (1.8 k)                                         |
| 29. \$V _ b = 2 . 8 7\$ V, \$V _ c = 5 . 1\$ V, \$V _ { c b } = 2 . 2 3\$ V                 | 31. 4 mA (2 k), 0.702 mA (5.1 k), 4.702 mA (source)                                       |
| 33. Va = 10 V, Vb = 5.263 V                                                                 | 35. 0.2222 mA (30 k), 0.3333 mA (36 k), 0.8889 mA (source)                                |
| 37. Yes, because they also have the same voltage.                                           | 39. Va = −22.4 V, Vb = −36 V, Vab = 13.6 V                                                |
| 41. 191.5 μA (47 k), 448.9 μA (5.1 k), 1.72 mA (3.9 k)                                      | 43. \$V _ { b } = 1 0 . 5 3\$ V, \$V _ { c } = 7 . 6 4 3\$ V, \$V _ { d } = 5 . 9 4 5\$ V |
| 45. 133.3 μA (left), 66.67 μA (middle), 33.33 μA (right)                                    | 47. Va = 22 V, Vb = 16 V, Vab = 6 V                                                       |
| 49. 375 mA (100 k), 125 mA (60 k), 125 mA (240 k)                                           | 51. \$V _ a = 4 . 9 1\$ V, \$V _ b = 3 . 2 7\$ V, \$V _ { a b } = 1 . 6 4\$ V             |
| 53. 50 mA (200), 25 mA (400), 25 mA (100)                                                   | 55. Va = −1.2 V, Vb = −3.2 V, Vab = 2 V                                                   |
| 57. 1.2 mA (9 k), 0.6 mA (82 k)                                                             | 59. Yes, because they also have the same voltage.                                         |
| 61. Va = 3.54 V, Vb = 35.4 V, Vab = −31.86 V                                                | 63. 878 μA (1 k), 878 μA (2.2 k), 122 μA (18 k)                                           |
| 65. \$V _ { a } = - 5 . 2 9\$ V, \$V _ { b } = - 3 . 3 1\$ V, \$V _ { a b } = - 1 . 9 8\$ V | 67. 4 mA (left), 2 mA (middle), 1 mA (right)                                              |
| 69. 133.3 Ω                                                                                 | 71. 110 Ω                                                                                 |
| 73. 2.55 k                                                                                  | 75. 1 A                                                                                   |
| 77. 4 mA                                                                                    |                                                                                           |

---


# PDF Page 368

## 6 Analysis Theorems and Techniques

1. 4.26 mA in parallel with 4.7 k  
5. 26.4 V in series with 2.2 k  
9. −18 V in series with 9 k  
13. 49.5 V  
17. 2.55 mA  
21. 1.25 mA  
25. 8.09 mA  
29. 0.696 mA  
33. 1.17 mA  
3. 4.56 mA in parallel with 5.7 k  
7. −40 V in series with 800 Ω  
11. 2.55 mA left to right  
15. 8.18 V  
19. 4.2 V  
23. 0.7 V  
27. 42.7 V  
31. Yes, it's only current sources and resistors in parallel.  
35. −15.65 V  
37. −11.6 V  
41. 38.7 mV  
45. 7.2 V with 6.2 k  
49. 5.71 V with 1.71 k  
39. 4.03 mA (up)  
43. 1.19 mA left to right  
47. 2 mA with 3 k  
51. 1.538 A with 13 Ω  
53. 66.7 μA with 3 k  
55. 1.92 mW. Yes, match Rthev.  
57. 4.27 μW. Yes, match Rthev.  
59. 3 k, 3 mW  
61. 4 k, 4.44 μW  
63. Replace 10 V/2 k with 5 mA||2 k, and 24 V/10 k with 2.4 mA||10 k  
65. Replace 2 mA|20 k with 40 V  $+ 2 0$  k, and  $0 . 4 ~ \mathrm { m A } \parallel$  3 k with 1.2 V + 3 k

---


# PDF Page 369

## 7 Nodal & Mesh Analysis, Dependent Sources

## 1. Loop ordering is left to right

$$9 = ( 1 \text { k } + 3 \text { k } ) I _ l - ( 3 \text { k } ) I _ 2
- 1 2 = - ( 3 \text { k } ) I _ l + ( 3 \text { k } + 2 \text { k } ) I _ 2$$

## 3. 0.818 mA left to right

5. 3.14 V

9. 1.03 A right to left 11. −2.3 V

7. 50  $= ( 2 0 0 + ~ 4 0 ) I _ { l } - ( 4 0 ) I _ { 2 }$   $- 1 2 0 = - ( 4 0 ) I _ { l } + ( 4 0 + 7 5 ) I _ { 2 }$ 

13. First, combine the 4 k||12 k = 3 k  $- 3 4 = ( 2 \mathrm { ~ k ~ } + 1 0 \mathrm { ~ k ) } I _ { l } - ( 1 0 \mathrm { ~ k ) } I _ { 2 }$   $2 4 = - ( 1 0 \text { k } ) I _ I + ( 1 0 \text { k } + 3 \text { k } ) I _ 2$ 

## 15. 0.696 mA (up)

17. 12.27 V

19.  $6 0 = ( 1 0 0 + 2 0 0 ) I _ { l } - ( 2 0 0 ) I _ { 2 } - ( 0 ) I _ { 3 } - ( 0 ) \, I _ { t }$   $0 = - ( 2 0 0 ) I _ 1 + ( 2 0 0 + 3 0 0 + 4 0 0 ) I _ 2 - ( 4 0 0 ) I _ 3 - ( 0 ) I _ 4$   $0 = - ( 0 ) I _ l - ( 4 0 0 ) I _ 2 + ( 4 0 0 + 5 0 0 + 6 0 0 ) I _ 3 - ( 6 0 0 ) I _ 4$   $- 1 5 0 = - ( 0 ) I _ l - ( 0 ) I _ 2 - ( 6 0 0 ) I _ 3 + ( 6 0 0 + 7 0 0 ) I _ 4$  21. 47.7 mA right to left 23. −9.34 V 25. Loop 1 at top, then left to right.

 $3 0 = ( 1 5 \mathrm { ~ k ~ } + 1 0 \mathrm { ~ k ~ } + 9 \mathrm { ~ k ~ } + 3 \mathrm { ~ k ~ } ) I _ { l } - \mathrm { ( 3 ~ k ) } I _ { 2 } - \mathrm { ( 9 ~ k ) } I _ { 3 } - ( 1 0$  k)  $I _ { 4 }$  25 = − (3 k)I1 + (2 k + 3 k + 4 k)I2 − (4 k) I3 − (0) I4 10 = − (9 k)I1 − (4 k)I2 + (4 k + 9 k + 5 k) I3 − (5 k) I4 −10 = − (10 k)I1 − (0)I2 − (5 k) I3 + (5 k + 10 k + 7 k) I4  
27. 0.86 mA left to right  
29. −3.26 V

---


# PDF Page 370

## 31. Loop ordering: left, top, bottom.

37. 20 = (6.8 k + 10 k)I1 − (10 k)I2 − (0 k) I3

 $2 4 = ( 2 \text { k } + 8 \text { k } ) I _ l - ( 2 \text { k } ) I _ 2 - ( 8 \text { k } ) I _ 3$   $0 = - ( 2 \text { k } ) I _ l + ( 2 \text { k } + 2 2 \text { k } + 8 0 0 ) I _ 2 - ( 2 2 \text { k } ) I _ 3$   $0 = - ( 8 \text { k } ) I _ l - ( 2 2 \text { k } ) I _ 2 + ( 8 \text { k } + 2 2 \text { k } + 4 0 0 ) I _ 3$   
33. 19.8 mA (down)  
35. −22.4 V

 $0 = - ( 1 0 \text { k } ) I _ l + ( 1 0 \text { k } + 8 . 5 \text { k } + 3 0 \text { k } ) I _ 2 - ( 3 0 \text { k } ) I _ 3$   $0 = - ( 0 ) I _ l - ( 3 0 \text { k } ) I _ 2 + ( 3 0 \text { k } + 2 0 \text { k } + 7 0 \text { k } ) I _ 3$   
39. 0.34 mA left to right  
41. 49.5 V −10 = − (4 k)I1 + (4 k + 20 k)I2  
45. 0.76 mA left to right  
47. −2.73 V  
51. 4.03 mA (up)  
53. −774 mV  
57. 0.538 mA  
59. 324 mV  
65. 5.94 V  
43. Current source converts to 10 V + 20 k.

$$8 = ( 5 \text { k } + 4 \text { k } ) I _ l - ( 4 \text { k } ) I _ 2$$

49.  $- 6 ~ \mathrm { m A } = ( 1 / 2 4 ~ \mathrm { k } + 1 / 1 2 \mathrm { ~ k ~ } + 1 / 9 ~ \mathrm { k } ) V _ { a } - ( 1 / 9 ~ \mathrm { k } ) V _ { b }$   $- 2 ~ \mathrm { m A } = - \, ( 1 / 9 ~ \mathrm { k } ) V _ { a } + ( 1 / 9 ~ \mathrm { k } + 1 / 2 5 ~ \mathrm { k } ) V _ { b }$   
55. Combine 15 k  $+ 2 5 \mathrm { ~ k ~ } = 4 0 \mathrm { ~ k ~ }$  2  $\mathrm { m A } = ( 1 / 2 0$  k  $+ 1 / 4 0$  k  $+$  1/5 k)  $V _ { a } - ( 1 / 5 ~ \mathrm { k } ) V _ { b }$   $0 . 4 \ \mathrm { m A } = - ( 1 / 5 \ \mathrm { k } ) V _ a + ( 1 / 5 \ k + 1 / 3 \ \text { k } ) V _ b$   $6 1 . ( 3 0 0 - 2 0 ) \mathrm { m A } = ( 1 / 4 0 + 1 / 1 0 + 1 / 1 0 0 ) V _ { a } - ( 1 / 1 0 ) V _ { b } - ( 1 / 4 0 ) V _ { c }$   $1 0 ~ \mathrm { m A } = - ( 1 / 1 0 ) V _ { a } + ( 1 / 1 0 + 1 / 5 0 + 1 / 2 5 0 ) V _ { b } - ( 1 / 2 5 0 ) V _ { c }$   $( - 3 0 0 - 5 0 ) \text { m A } = - ( 1 / 4 0 ) V _ a - ( 1 / 2 5 0 ) V _ b + ( 1 / 2 5 0 + 1 / 2 5 + 1 / 4 0 ) V _ c$   
63. 177 mA

---


# PDF Page 371

67. This is deceptively simple. First combine the parallel 36 k resistors to a single 18 k. There is only one node of concern, node a. The 4 mA source enters this node. Define an exiting current, I1, down through the 18 k.  $I _ { l } = V _ { a } / 1 8$  k. Define an entering current from the voltage source,  $I _ { 2 }$ .  $I _ { 2 } \! = \! ( 1 2 - V _ { a } ) / 3 0$  k. From KCL,  $4 ~ \mathrm { m A } + I _ { 2 } \! = \! I _ { l } .$  Substitute the current expressions into the KCL equation, expand and simplify. This results in a single node equation: 4.4 mA = (1/30 k + 1/18 k) Va.  
69. 1.25 mA left to right  
71. 4.2 V  
73. 240 V  
75. 720 V  
77. 441 mV  
79. 6 V

## 8 Capacitors

| 1. 5 μF                               | 3. 2 μF                            |
|---------------------------------------|------------------------------------|
| 5. 8 V across 10 μF, 4 V across 20 μF | 7. 2 k gets 5.38 V, 5 μF gets 0 V, |
|                                       | 4 k and 3 k get 4.62 V             |
| 9. 23. 1.5 V                          | 11. 20 μs, 100 μs                  |
| 13. 13.2 V, 24 V                      | 15. 1 ms, 5 ms                     |
| 17. 10 V, 15 ms                       | 19. 3 ms, 15 ms                    |
| 21. Replace 100 Ω with 2 k            | 23. 125 μF                         |

---


# PDF Page 372

## 9 Inductors

| 1. 6 mH                                                   | 3. 0.75 mH                                                                  |
|-----------------------------------------------------------|-----------------------------------------------------------------------------|
| 5. 2 k gets 3.33 V, 5 μF gets 0 V,                        | 7. 2 k gets 3.33 V, 3 mH gets 0 V,                                          |
| 4 k and 3 mH get 6.67 V                                   | 4 k and 5 μF get 6.67 V                                                     |
| 9. 2 k gets 5.38 V, 5 mH gets 0 V, 4 k and 3 k get 4.62 V | 11. 2 k, 10 k and 20 μF get 0 V, 8 k and 12 mH get 20 V                     |
| 13. 33 k gets 15 V, all other components get 0 V          | 15. 0.2 A                                                                   |
| 17. 20 ms, 100 ms                                         | 19. 0 V and 480 mA for both times. With 5 Ω, 2 V and 400 mA for both times. |
| 21. 40 ns, 200 ns                                         | 23. 3 mA, −60 V                                                             |
| 25. 833 ns, 4.17 μs                                       | 27. Replace 25 Ω with 250 Ω.                                                |

## 10 Magnetic Circuits and Transformers

| 1. 80 mA     | 3. 95 mA                                                                             |
|--------------|--------------------------------------------------------------------------------------|
| 5. 160 turns | 7. 20 mA                                                                             |
| 9. 2.42 A    | 11. Cast steel causes greater core losses so the secondary current would be reduced. |
| 13. 324 mA   | 15. vload = 4 volts, iload = 40 mA, iprimary = 6.67 mA                               |
| 17. 1440 Ω   | 19. 45 VA                                                                            |

---


# PDF Page 373

## Appendix E

## Base Units

In Chapters 1 and 2, a variety of measurement units were introduced and defined, along with the metric system. It is useful to understand that all of the units used are built from three foundational units. These units describe the conceptual building blocks of the system. They are mass (kilograms, kg), length (meters, m) and time (seconds, s). They are the foundation of the MKS system. Every other unit used, such as watts, volts or amps, can be built from these three fundamental elements. For example, it is not arbitrary that ohms times amps yields volts.

In Chapter 2 it was noted that power equals current times voltage, and that this can be derived from the associated units. Current was defined as the rate of charge movement per unit time, and one amp equals one coulomb per second. Similarly, voltage was defined as the energy required to move a certain charge, and one volt equals one joule per coulomb. If we multiply the units together we get:

P = I×V P = s C × C J P = J

Joules per second is energy per unit time and that is the very definition of power, with one watt being equal to one joule per second. But this brings up the question, “Then what is a joule in terms of the three fundamental units?” Energy can be defined as a force working over a specified distance. One joule is defined as the force of one newton working over a distance of one meter. This creates a new question, “Then what is a newton?” Newton's second law of motion states that force is equal to mass times acceleration. Acceleration, in turn, is the rate of change of velocity, or distance per unit time, per unit time. For these units, we find:

force = mass×acceleration force = kg× m 2 force = kg m 2 energy = force×distance energy = kg m 2 ×m energy = kg m s 2 2

Thus, we verify that one joule is equal to one kilogram-meter2 per second2 . If we apply this back to the definition for power, we find that one watt is equal to one kilogram-meter2 per second3 .

---


# PDF Page 374

## Appendix F

“Could I do one more immediately?” – Bill Bruford

---
