![METIS](assets/metis-logo.png)

# METIS AIT Data Archive Specification

| Document field | Value |
| --- | --- |
| Document number | E-SPE-NOVA-MET-2449 |
| Issue | 1.0 |
| Issue date | 2023-09-05 |
| Work package | 42 |

## Signature and approval

| Role | Name | Date / approval record | Signature |
| --- | --- | --- | --- |
| Prepared | H. Buddelmeijer | 05-09-2023 | |
| Reviewed | Z. Kostrzewa | In Polarion | |
| Approved | Adrian Glauser | In Polarion | |
| Released | Felix Bettonvil | In Polarion | |

## Revision history

| Issue | Date | Owner | Changes |
| --- | --- | --- | --- |
| | 2020-05-27 | Czoske | initial draft |
| 0.1 | 2020-09-27 | all | MTR release |
| 0.2 | 2022-06-30 | all | preliminary internal release |
| 0.3 | 2022-09-07 | all | LSS Sections |
| 0.35 | 2023-05-26 | all | Telluric correction revision |
| 0.4 | 2023-07-01 | all | Internal review release |
| 1.0 | 2023-09-05 | all | PIP-FDR release |

## Contents

- [Signature and approval](#signature-and-approval)
- [Revision history](#revision-history)
- [Introduction](#introduction)
  - [Scope](#scope)
  - [Applicable documents](#applicable-documents)
  - [Reference documents](#reference-documents)
  - [Acronyms](#acronyms)
- [Document body](#document-body)

## Introduction

### Scope

This document describes the design of the data reduction software for the
Mid-infrared E-ELT Imager and Spectrograph (METIS), one of the instruments for the
Extremely Large Telescope (ELT). It builds upon the Data Reduction Library
Specifications document (DRLS; see [Reference documents](#reference-documents))
presented for Preliminary Design Review (PDR) and supersedes that document for
Final Design Review (FDR).

### Applicable documents

TODO: List the documents that impose requirements on this work, including their
identifiers, issues, and links. The source references `references.bib`, which was
not supplied, so its bibliography cannot be reproduced.

| ID | Title | Document number / issue | Link |
| --- | --- | --- | --- |
| TODO | TODO | TODO | TODO |

### Reference documents

TODO: Complete these entries from the missing bibliography. Citation keys are
preserved below; no titles or destinations have been inferred for DRLVT or PIPVCD.

| Citation key | Title | Document number / issue | Link |
| --- | --- | --- | --- |
| DRLS | Data Reduction Library Specifications | TODO | TODO |
| DRLVT | TODO | TODO | TODO |
| PIPVCD | TODO | TODO | TODO |

### Acronyms

This document employs several abbreviations and acronyms to refer concisely to an
item, after it has been introduced. The following list helps the reader recall
the extended meaning of each short expression.

| Acronym | Meaning |
| --- | --- |
| ADC | Atmospheric Dispersion Corrector |
| ADI | Angular Differential Imaging |
| ADU | Analogue-Digital-Unit |
| AIT | Assembly Integration and Test |
| AO | Adaptive Optics |
| CRIRES | CRyogenic high-resolution InfraRed Echelle Spectrograph |
| CPL | Common Pipeline Library |
| DPR | Data Products |
| DRL | Data Reduction Library |
| DRS | Data Reduction Software |
| EDPS | ESO Data Processing System |
| ELFN | Excess Low Frequency Noise |
| ELT | Extremely Large Telescope |
| ESO | European Southern Observatory |
| FDR | Final Design Review |
| FITS | Flexible Image Transport System |
| FoV | Field-of-View |
| FWHM | Full Width Half Maximum |
| HCI | High-Contrast Imaging |
| HDRL | High-Level Data-Reduction Library |
| HITRAN | HIgh-resolution TRANsmission molecular absorption database |
| HST | Hubble-Space-Telescope |
| ICS | Instrument Control System |
| IAU | International Astronomical Union |
| IFU | Integral Field Unit |
| IMG | Imaging Mode |
| IRTF | NASA Infrared Telescope Facility |
| JWST | James-Webb-Space-Telescope |
| KMOS | K-band Multi Object Spectrograph |
| LHATPRO | Low Humidity And Temperature Profiling microwave RadiOmeter |
| LSF | Line Spread Function |
| LMS | L/M band Spectrograph Subsystem |
| LSS | Long-Slit Spectroscopy |
| METIS | Mid-infrared E-ELT Imager and Spectrograph |
| MIR | Mid-Infrared |
| NGS | Natural Guide Star |
| OB | Observation Block |
| OCA | Organisation Classification Association |
| PAE | Preliminary Acceptance Europe |
| PDR | Preliminary Design Review |
| PSF | Point Spread Function |
| PWV | Precipitable Water Vapour |
| QC | Quality Control |
| QCL | Quantum Cascade Laser |
| RSRF | Relative Spectral Response Function |
| SNR | Signal-to-Noise Ratio |
| SCAO | Single Conjugate Adaptive Optics |
| SDP | Science Data Product |
| SOF | Set-of-Files |
| STD | Standard star |
| TSS | Telluric Standard Star |
| WFS | Wave Front Sensor |
| WFS-FS | Wave Front Sensor Field Selector |
| VISIR | VLT Imager and Spectrometer for mid Infrared |
| WCU | Warm Calibration Unit |

## Document body

TODO: Replace this paragraph with the specification, design, or other document
content. Keep the descriptions with the software they describe, and link to
source files or existing documentation when that information is maintained there.

See the [requirements compliance appendix](REQUIREMENTS.md).
