---
title: Sail aerodynamics benchmarks
eyebrow: Sail aerodynamics
parent: /research/sail-aerodynamics/
lead: Experimental and numerical test cases for upwind and downwind sails.
---

## Downwind sails test case (AC33 asymmetric spinnaker)

**Available data:** forces; surface pressures; numerical simulation (detached eddy simulation).

A flexible and a rigid 1:15-scale model of an AC33-class yacht were tested in the Yacht Research Unit wind tunnel at the University of Auckland. Forces and surface pressures were measured. The tested geometry is:

- IMViola-et-2014OE-Geo.igs

The measurements were presented in the following papers.

### Pressure measurements on the rigid model and comparison with previous measurements

- [Bot et al., 2014, OE, 90:84–92](https://www.research.ed.ac.uk/portal/en/publications/windtunnel-pressure-measurements-on-modelscale-rigid-downwind-sails(7b5ed201-3c81-40fa-9cc3-f10a382d465d).html)

### Pressure measurements on the flexible model and comparison with other sails

- [Viola and Flay, 2010, IJSCT, 151(1):41–48](https://www.research.ed.ac.uk/portal/en/publications/pressure-distributions-on-modern-asymmetric-spinnakers(e22952ae-86ad-425b-8372-4dadf7263a3a).html)
- [Viola and Flay, 2015, IJSCT, 157(1) (comments)](https://www.dropbox.com/s/gwluwilvm9rxg1v/Viola-Flay-2014IJSCT.pdf?dl=0)

### Force measurements on the flexible model and comparison with other sails

- [Viola and Flay, 2009, IJSCT, 151(2):31–40](http://www.research.ed.ac.uk/portal/en/publications/force-and-pressure-investigation-of-modern-asymmetric-spinnakers(1319877d-5ffc-4e86-b5cb-af5002db1bb1).html)
- [Viola and Flay, 2010, IJSCT, 152(1):51–53 (comments)](http://www.research.ed.ac.uk/portal/en/publications/force-and-pressure-investigation-of-modern-asymmetric-spinnakers(f3804cd4-a511-48f3-8804-1fda03a215f0).html)

### Numerical simulation (detached eddy simulation) of the wind tunnel tests

- [Viola et al., 2014, OE, 90:93–103](http://www.research.ed.ac.uk/portal/en/publications/detached-eddy-simulation-of-a-sailing-yacht(9e3fe574-fdee-4fdc-89a7-a62d68c8f3c4).html)

Videos of the numerical simulations can be downloaded here. If you want to use these videos, please acknowledge the authors as "Courtesy of Viola et al., 2014, Ocean Eng., 90:93–103".

- [GIF file, 1.6 GB](https://www.dropbox.com/s/kpfcs2m88i1twmy/Viola-et-al_2013_IsoQ500-1v.gif?dl=0)
- [GIF file, 1.3 GB](https://www.dropbox.com/s/qdwznp3pri8vp9g/Viola-et-al_2013_IsoQ500-2v.gif?dl=0)
- [GIF file, 980 MB](https://www.dropbox.com/s/7vab70znl69sbau/Viola-et-al_2013_IsoQ500-4v.gif?dl=0)
- [GIF file, 1.1 GB](https://www.dropbox.com/s/szihj17yvnedmm7/Viola-et-al_2013_IsoQ500-5v.gif?dl=0)
- [GIF file, 1.4 GB](https://www.dropbox.com/s/ug6fzut88ndwgua/Viola-et-al_2013_IsoQ500-6v.gif?dl=0)

## Upwind sails test case

**Available data:** surface pressures; numerical simulation (Reynolds-averaged Navier–Stokes); guidelines and an example of verification and validation of Reynolds-averaged Navier–Stokes simulations; questions and answers.

A rigid 1:15-scale model of an AC33-class yacht was tested in the Yacht Research Unit wind tunnel at the University of Auckland. Forces and surface pressures were measured. The sails were supported with wind-transparent fishing lines, and a flat plate was used to model the boat deck. Four genoa and four mainsail trims were tested varying the sheet angle, resulting in 16 test conditions. Four twists of the mainsail and three twists of the genoa were also tested, resulting in 7 additional trims. The geometry of the sails, the pressure coefficients along four horizontal sections of each sail, the results of the numerical simulations and a full verification and validation of the computed pressure distributions are provided herein.

### Description of the experiments and results

- [Viola et al., 2011, IJSCT, 153(1):47–58](http://www.research.ed.ac.uk/portal/en/publications/upwind-sail-aerodynamics(1b447de9-4f4f-465b-a8e8-8a3897efc6a6).html)

### Data files

- Table of the pressure coefficients: Viola-et-al-IJSCT2010.xlsx
- Sail geometries: Viola-et-al-IJSCT2010-sheet.igs and Viola-et-al-IJSCT2010-twist.igs

### Numerical simulations (Reynolds-averaged Navier–Stokes) of the wind tunnel tests

- [Viola et al., 2013, IJHFF, 39:90–101](http://www.research.ed.ac.uk/portal/en/publications/upwind-sail-aerodynamics-a-rans-numerical-investigation-validated-with-wind-tunnel-pressure-measurements(619b69d3-6d35-404c-9407-cb17cbf0cd40).html). Erratum: Fig. 4 is not G3M2 as stated but G3M4.

### Verification and validation of Reynolds-averaged Navier–Stokes simulations

- [Viola et al., 2013, IJNMF, 71(11):1146–1164](http://www.research.ed.ac.uk/portal/en/publications/on-the-uncertainty-of-cfd-in-sail-aerodynamics(a173478e-e414-48aa-a0d4-f89ed47e33fc).html)

## Questions and answers

**Q: Geometry: 4 positions of the genoa and of the mainsail in the IGES. With respect to your paper in which you mention G#M#, we would like to know the relation between these numbers # and the positions in the IGES file.**

A: The notation G#M# uses 1 as the tightest trim (highest angle of attack) and 4 for the loosest trim (lowest angle of attack).

**Q: Boundary conditions: in your opinion, what is the best boundary condition to use for the computation on the bottom plane of the computational domain? Slip or no-slip? In the experiments, is the boundary layer very thick at the location of the sails?**

A: I suggest using a no-slip condition on the bottom plane. However, I guess that the lower face of your domain will be larger than the bottom plane, so you will need to decide what to do elsewhere. Elsewhere I suggest no-slip. If you want to make it more complicated but possibly more accurate, you can take some ideas from Viola et al., 2012, where we performed two simulations: the first simulation provided the boundary conditions for the second one.

**Q: Inlet conditions: from the Reynolds number 2.3E05 given in the paper (using an averaged chord c = 0.49 m), we deduced that the inlet velocity is about 7.1 m/s. Is this a correct value to prescribe at the inlet?**

A: The Reynolds number was based on the model height h = 2.3 m, the dynamic pressure was 32.5 ± 1 Pa and the free-stream turbulence intensity was 3%.
