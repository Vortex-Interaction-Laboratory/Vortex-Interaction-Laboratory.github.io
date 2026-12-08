---
title: Morphing Blades
eyebrow: Flagship project · EPSRC
parent: /research/
kind: project
order: 2
image: /assets/images/research/tidal-turbine-des.jpg
banner: /assets/images/research/tidal-turbine-des.jpg
summary: Morphing blades that passively reduce the unsteady loads on tidal and wind turbines, from passively pitching blades to the flexible rubber blades published in Nature in 2026.
lead: New-Concept Tidal (and Wind) Turbine Blades for Unsteady Load Mitigation.
---

This project is funded by the Engineering and Physical Sciences Research Council through the grant [EP/V009443/1](https://gtr.ukri.org/projects?ref=EP%2FV009443%2F1).

The project "Morphing Blades: New-Concept Tidal (and Wind) Turbine Blades for Unsteady Load Mitigation" ran from June 2021 to May 2025. It demonstrated, at model scale, two technologies that reduce the unsteady loads on tidal and wind turbines, improving their resilience and reliability and decreasing the levelised cost of energy. The first is a rigid blade that pitches passively about a spanwise axis; the second is a fixed-pitch blade with a flexible trailing edge. Both concepts are protected by international patent applications, and they have since been developed further by Michelin and by the tidal energy company Proteus Marine Renewables.

Tidal energy is a promising renewable energy source that can contribute to providing energy security for the UK. The world's first arrays of tidal turbines have recently been deployed in Scotland, confirming the UK as a world leader in this emerging energy sector. One of the main technical challenges of harvesting energy from tidal currents is the large load fluctuations experienced by the blades. These can result in fatigue failures of the blades and in power fluctuations at the generator, and thus in a lower mean power when load peaks correspond to rated power. The aim of this project is to develop a technology that cancels the unsteady loading at its source, while adding minimal complexity to the turbine, to ensure high resilience and reliability of the overall system. Furthermore, morphing blades might entirely replace active pitch, ensuring high fluid mechanics efficiency while substantially decreasing the system complexity and the costs.

{{video viI6V_WCEIw "Detached eddy simulation of a tidal turbine (with Riccardo Broglia and Antonio Posa)."}}

## Passive pitch

In our paper, [Viola et al, 2022](https://doi.org/10.36688/imej.5.183-193), we conceptualised the use of a passive pitch system on a turbine to maintain either constant thrust or torque. We described the first theoretical model of a morphing blade in [Pisetta et al, 2022](https://doi.org/10.1016/j.renene.2021.10.085). Here, we showed that the thrust fluctuations can be mitigated by passively and elastically adjusting the pitch, resulting in no change to the mean torque and, thus, to the harvested power. We investigated this model with computational fluid dynamics ([Dai et al, 2022](https://doi.org/10.1016/j.jfluidstructs.2022.103599)), where we modelled a turbine with blades that were each attached to the hub by a torsional spring, allowing each blade to pitch passively about its axis. The rotor operated through a shear layer and the passive pitch blade showed a lower amplitude thrust and torque fluctuation than a fixed-pitch blade.

We then performed experiments on a 1.2-m-diameter turbine ([Gambuzza et al, 2023](https://doi.org/10.1016/j.renene.2023.01.051)) in the University of Edinburgh FloWave Ocean Energy Research Facility, a 30-m-diameter 2-m-deep recirculating open channel. The blades were connected to the hub through a torsional spring. The torque and thrust fluctuations due to turbulence and shear were significantly mitigated by the passive pitch.

{{video 6nN9O3LbJjw "Morphing blades tested on a model-scale tidal turbine in the University of Edinburgh's FloWave facility by PhD student Gabriele Pisetta in 2021."}}

These first studies mitigated fluctuations due to shear and turbulence, with periods of the order of seconds. Simulations of a two-dimensional foil showed that passive pitch can mitigate lift fluctuations by at least two-thirds ([Liu et al, 2024](https://doi.org/10.1016/j.jfluidstructs.2024.104216)). We then developed a mathematical framework to find the pivot point that maximises load mitigation; for a foil at small incidence, the optimum pivot point lies on the extended chord line ([Ōtomo et al, 2024](https://doi.org/10.1063/5.0212626)).

We then tested a new passive pitch system on a 1.2-m-diameter turbine in the recirculating open water channel of the Institute of Marine Engineering of the Italian National Research Council (CNR-INM), in Rome, a low-turbulence facility with a uniform onset flow. With increasing free-stream speed, the thrust remained approximately constant, while the power increased at less than half the rate of a turbine with fixed-pitch blades. Power and thrust were also negligibly sensitive to yaw misalignment. Therefore, the power can be capped at its rated value by marginally increasing the angular velocity, and passive pitch is a viable alternative to active pitch ([Gambuzza et al, 2025](https://doi.org/10.1016/j.renene.2024.121921)).

The spring preload sets the performance of the passive pitch system. With the optimum preload, the passively pitching blades produce the same power and thrust as fixed-pitch blades at the design condition. At off-design conditions, they produce the same power with a lower thrust, increasing the hydrodynamic efficiency by up to 20%. Blade element momentum theory predicts these dynamics and is therefore an appropriate design tool ([Sunil et al, 2026](https://doi.org/10.1016/j.renene.2025.124698)). The design and modelling of the blades are described in Frankowski et al. (2026, International Marine Energy Journal, in press).

## Flexible blades

We also developed fixed-pitch blades whose trailing edge deforms in response to a change in the hydrodynamic load. The deformation changes the camber of the blade, which keeps the load approximately constant in a variable flow. Experiments on plunging foils, whose trailing edge consisted of two independent flexible skins, revealed how load alleviation scales with the flexibility of the foil, which we quantified through two Cauchy numbers ([Ōtomo et al, 2025](https://doi.org/10.1103/6t5l-spq1)).

{{video dAS_0MA33RE "CFD simulation of a flexible foil performed in 2023 by Research Associate Dr Yabin Liu, with OpenFOAM and CalculiX."}}

Building on these results, and working with Michelin, we developed flexible rubber blades for tidal turbines ([Zhang et al, 2026, Nature](https://doi.org/10.1038/s41586-026-11278-w)). Under load, the blades deform chordwise, flattening their camber. Over simulated tidal cycles, the rubber blades harvest the same total energy as rigid blades with active pitch control, while mitigating the high-frequency, fatigue-inducing load fluctuations by up to one-third. Chordwise-flexible blades could therefore make tidal turbines more durable and less costly, without the mechanical complexity of active pitch systems.

## Patents

The two concepts are protected by two international patent applications by the University of Edinburgh: [PCT/GB2024/050216](https://patents.google.com/patent/WO2024157031A1/en), "Apparatus and method for pitching a turbine blade", for the passively pitching blade; and [PCT/GB2024/050899](https://patents.google.com/patent/WO2024209197A1/en), "Turbine blade", for the blade with a flexible trailing edge, which is also pending in Europe and in the United States.

## The team

The project was led by Professor Ignazio Maria Viola, Dr Eddie McCarthy, Dr Anna Young (University of Bath) and Dr Riccardo Broglia (CNR-INM). It involved VOILAb members Dr Stefano Gambuzza, Dr Yabin Liu, Dr Shūji Ōtomo, Dr Puja Sunil, Dr Junchen Tan, Dr Zhehong Zhang and Kuba Frankowski, and the tidal and wind energy companies SIMEC Atlantis Energy, Orbital Marine Power, Nova Innovation, Proteus Marine Renewables, Schottel Hydro, ACT Blades and the Wood Group.
