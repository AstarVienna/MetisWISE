![METIS](assets/metis-logo.png)

# METIS AIT Data Archive Specification

| Document field | Value |
| --- | --- |
| Document number | E-SPE-NOVA-MET-2449 |
| Issue | 0.2 |
| Issue date | 2026-12-08 |
| Work package | 2.5.2 |

## Signature and approval

| Role | Name | Date / approval record | Signature |
| --- | --- | --- | --- |
| Prepared | H. Buddelmeijer | 2026-11-24 | |
| Reviewed | |  | |
| Approved |  |  | |
| Released |  | | |

## Revision history

| Issue | Date | Owner | Changes |
| --- | --- | --- | --- |
| 0.1 | 2026-11-24| H. Buddelmeijer | Initial Draft |
| 0.2 | 2026-12-08| H. Buddelmeijer | Second Draft |

## Contents

- [Signature and approval](#signature-and-approval)
- [Revision history](#revision-history)
- [1 Introduction](#1-introduction)
- [2 Deliverables](#2-deliverables)
- [3 Interfaces](#3-interfaces)
- [4 Data Rates and Volume](#4-data-rates-and-volume)
- [5 Use Cases](#5-use-cases)
- [6 Requirements](#6-requirements)
- [7 Verification Matrices for Deliveries per Phase](#7-verification-matrices-for-deliveries-per-phase)

## 1 Introduction

This document specifies the METIS AIT Archive.

### 1.1 Scope

This document describes the AIT Archive for the Mid-infrared E-ELT Imager and Spectrograph (METIS), one of the instruments for the Extremely Large Telescope (ELT).

### 1.2 Reference documents

| Citation key | Title | Document number / issue | Link |
| --- | --- | --- | --- |
| DRLD | Data Reduction Library Design | E-REP-AST-MET-1006, 1.0 | https://github.com/AstarVienna/METIS_DRLD |

### 1.3 Acronyms

This document employs several abbreviations and acronyms to refer concisely to an item, after it has been introduced.
The following list helps the reader recall the extended meaning of each short expression.

| Acronym | Meaning                                    |
| ------- | ------------------------------------------ |
| AIT     | Assembly Integration and Test              |
| DRL     | Data Reduction Library                     |
| DRLD    | Data Reduction Library Design              |
| ICS     | Instrument Control Software                |
| ELT     | Extremely Large Telescope                  |
| ESO     | European Southern Observatory              |
| FITS    | Flexible Image Transport System            |
| IFU     | Integral Field Unit                        |
| LMS     | L/M band Spectrograph Subsystem            |
| METIS   | Mid-infrared E-ELT Imager and Spectrograph |
| WCU     | Warm Calibration Unit                      |

## 2 Deliverables

### 2.1 Infrastructure

METIS AIT Archive infrastructure consisting of following components:

- database for metadata, e.g. FITS headers (the current version is accessible for those with an account at https://metis.hpc.rug.nl)
- bulk storage area for FITS files (and any other bulky data items if needed).

There will be three versions of this infrastructure:

- Development, to run locally on your machine.
- Testing, a shared infrastructure for testing and validation, with a small amount of storage.
- Production, a shared infrastructure with a large amount of storage.

The production system will grow with the respective data rates.

### 2.2 Interfaces

![METIS AIT Archive Overview](assets/METIS_AIT_Archive_Overview.svg)

The archive has four interfaces

- Interface 1: ingest interface between the ICS / INS Workstation and METIS AIT Archive. This is a software→software interface that allows the raw FITS files to be ingested into the METIS Archive.
- Interface 2: an interface between the ESO-Data Processing System with the METIS pipeline on the PIP Workstation and the METIS AIT Archive. This is a software→software interface that allows the processed FITS files output by the pipeline to be ingested into the METIS AIT Archive.
- Interface 3: a web-browser-based Graphical User Interface between the user and the METIS AIT Archive. This is a user↔software interface that allows any person anywhere to query and download data items from the archive. Provided that user has a METIS AIT Archive user account.
- Interface 4: an Application Programming Interface for software applications (including jupyter notebooks) to query the METIS Archive and then retrieve data items from the archive as Python objects.

### 2.3 Python Library

Open source python package(s) called `MetisWISE`, with

- The METIS AIT Data Model (see below)
- The server side software for both infrastructure components above.
- The client software for interfaces 1, 2 and 4 above.


## 3 Interfaces

Four interfaces are distinguished.

### 3.1 Interface 1: ingest interface between ICS / INS Workstation and METIS AIT Archive

The ICS / INS Workstation outputs on the staging area the FITS data that are ESO compliant and conform to the METIS DRLD. During normal operations, the OLAS software will upload the FITS files to the ESO archive. During AIT,  a python Monitoring & Ingest Script installed on the INST Workstation will monitor arrival of new raw FITS data and ingest it into the METIS AIT Archive instead.

Alternatively, if feasible, the METIS AIT Archive will support the data ingestion interface of the ESO Archive such that the OLAS software itself can be used to ingest the data. This option mimics operations more closely, but would require the OLAS software to be available to us in a timely manner.

### 3.2 Interface 2: ingest interface between METIS AIT Pipeline Workstation and METIS AIT Archive

Interface 2 will have three levels:

- Interface 4 already contains support for ingesting data that can be used as-is. Based upon that we will provide:
- A script to ingest a specific FITS file.
- A script + cronjob to monitor a specific directory for new files to ingest automatically.

### 3.3 Interface 3: Web-browser-based Graphical User Interface between the user and the METIS AIT Archive
For illustration, see the similar interface for the Kilo Degree Survey on https://dbview.astro-wise.org/.

### 3.4 Interface 4: Application Programmatic Interface between Python programs and METIS AIT Archive
All other interfaces are built upon the Python Object-Relational Mapping, but this Python interface can be used on its own. For example, some of the METIS AIT tests might require data that is no longer on the Staging Area. This data can then be queried and retrieved programmatically from the archive.

## 4 Data Rates and Volume

The data rate will increase over time as more subsystems of METIS will be integrated.  The data floodgates will be expected around January 2029.

The following assumptions are made about the data:

- About 200 TiB is sufficient for 2027 and 2028.
- About 2 PiB will be needed in total.
- The maximum expected data rate is about 1 TiB / hour.

![Expected METIS Data Volume](assets/cumulative_data_volume.svg)

## 5 Use Cases

The Platform is meant to be used by following users:

- AIT Test Operator
- AIT manager
- Calibration Scientist
- METIS Pipeline Operator

Additional users can apply for an account on the METIS AIT Archive; the procedure for this is to be written.

Some user stories for the archive

1. Time evolution of METIS construction / functionality
Teddy is part of the IFU integration team in Leiden and needs to determine whether the correction to the alignment of the LMS boresight was successful (METIS-9795). He takes data with cold METIS, determines the position of the boresight from the fresh data (multiple 10s of frames), and then calls up data from the archive to check whether the offset matches that determined during the warm intervention.
For this Teddy needs to access the processed LMS data from the previous bore-sight integration test 2 months ago. Teddy notices that the pipeline software has been updated in the intervening months, and hence wants to re-reduce the raw data from the initial boresight test.

2. Benoit works at ESO in Garching. He needs to characterize the dark current of the Geosnap detector to see if this has changed due to the frequent warm up and cool down cycles. For this he needs access to >10 raw dark frames at >10 different exposure times from all the cool down periods (>5 epochs). This totals >500 frames (30 GB of data). He wishes to download this data set and analyze them locally on his own machine.

3. Remko has just finished running the imager in burst mode for 10 minutes (60k frames = 4TB) to monitor the temperature of the readout electronics. He is interested in fine-tuning the liquid nitrogen pumps to reduce vibrations. After plotting the dark current properties against the temperature sensor values in the FITS headers, he plans to discard the data set. Just in case some-one else redoes the test in the next cool down period, Remko wants to upload every 100th frame to the archive for posterity. Maybe they will be useful again in the future.

4. Yannis is responsible for tracking the scientific performance of METIS during AIT and commissioning. Therefore he is interested in determining the final sensitivity of METIS after using all the tricks the pipeline has to offer. He writes scripts which mimic the use of METIS on-sky and runs mock METIS observations in the integration Hall. To mock an hour-long observation, Yannis runs METIS with the expected read-out parameters for an hour-long OB, thus producing ~100 GB of raw data and several 10 GB's of processed data. As it is his job to track the scientific readiness of METIS over time, he wishes to keep all raw and processed data from each observing run in the archive.

5. Kieran is working on the pipeline and wants to test whether the new persistence correction algorithm from ESO is any good. So Kieran uses some QC parameters to find a particular bright observation, and subsequently queries all exposures taken in the next two hours and downloads those to test the new algorithm.

6. Roy van Boekel finds out that certain data sets are processed incorrectly, and suspects a dependency on the time of day. Roy quickly puts a script together that fetches a key QC parameter of the processed data, as well as the date and the fractional lunar illumination of the raw data, for hundreds of thousands of observations and plots the QC parameter as a function of time.

7. The alignment of one of the filter wheels seems off during AIT; the archive is consulted for exposures from the WCU camera to proof the filters were correctly installed.

## 6 Requirements

The following top level requirements are grouped by topic. Each table gives the
requirement identifier and statement, followed by its rationale and verification
methods. More detailed requirements can be derived.

### 6.1 Software

| R_ARC_001 | The Archive client software will be delivered as a Python library. |
| --- | --- |
| **Rationale** | The rest of the METIS data reduction environment is mostly Python. |
| **Verification** | Design, Inspection |

| R_ARC_002 | The Archive uses the Data Model as defined by the Pipeline |
| --- | --- |
| **Rationale** | The Archive and the Pipeline should use the same data model. |
| **Verification** | Design, Inspection |

### 6.2 Services

| R_ARC_003 | The Archive should include a metadata database that stores the header information from the FITS files. |
| --- | --- |
| **Rationale** | The database allows the users to search for the FITS files they need. |
| **Verification** | Design, Inspection |

| R_ARC_004 | The Archive should include a bulk data server to store the FITS files themselves. |
| --- | --- |
| **Rationale** | The data server allows the users to download the FITS files. |
| **Verification** | Design, Inspection |

### 6.3 Deployments

| R_ARC_005 | There will be a development environment that people can set-up locally. |
| --- | --- |
| **Rationale** | A development environment allows people to experiment with the archive software themselves. |
| **Verification** | Design, Inspection |

| R_ARC_006 | There will be a testing environment of the archive that can be used to test and validate new versions of the archive software. |
| --- | --- |
| **Rationale** | This will ensure smooth upgrades of the archive and will allow tests to be performed. |
| **Verification** | Design, Inspection |

| R_ARC_007 | There will be a production archive. |
| --- | --- |
| **Rationale** | This archive will host the data. |
| **Verification** | Design, Inspection |

### 6.4 Interfaces

| R_ARC_008 | Interface 1, automatic ingestion of raw data, will be supported. |
| --- | --- |
| **Rationale** | Data should be ingested automatically. |
| **Verification** | Design, Test |

| R_ARC_009 | Interface 2, automatic ingestion of processed data, will be supported. |
| --- | --- |
| **Rationale** | Processed data should be ingested automatically. |
| **Verification** | Design, Test |

| R_ARC_010 | Interface 3, a web interface, will be supported. |
| --- | --- |
| **Rationale** | Data should be accessible through a web interface. |
| **Verification** | Design, Test |

| R_ARC_011 | Interface 4, a Python client library, will be supported. |
| --- | --- |
| **Rationale** | Data should be accessible through a Python environment. |
| **Verification** | Design, Test |

### 6.5 Use cases

| R_ARC_101 | Use case 1  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

| R_ARC_102 | Use case 2  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

| R_ARC_103 | Use case 3  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

| R_ARC_104 | Use case 4  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

| R_ARC_105 | Use case 5  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

| R_ARC_106 | Use case 6  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

| R_ARC_107 | Use case 7  will be supported. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

### 6.6 Data rates and volumes

| R_ARC_201 | The METIS Data Archive shall have a minimum usable capacity of 2.1 PiB. |
| --- | --- |
| **Rationale** | 2026 December METIS AIT Data Flow with Data Rates estimate of 1.62 PiB plus 30% margin. The maximum capacity is not needed until the start of Phase E of the METIS AIT Flow. |
| **Verification** | Design, Inspection |

| R_ARC_202 | The Archive shall have a minimum capacity of 260 TiB for up to Phase E of the METIS AIT Flow. |
| --- | --- |
| **Rationale** | 2026 December METIS AIT Data Flow with Data Rates estimate of 200 TiB plus 30% margin. |
| **Verification** | Design, Inspection |

| R_ARC_203 | The METIS Data Archive shall receive data from the Instrument Workstation at rates up to 1.05 TiB per hour. |
| --- | --- |
| **Rationale** | E-LIS-NOVA-MET-1161 Rev 4 science mode maximum data rate of 10.5 TiB over 10 hour night. |
| **Verification** | Design, Test |

## 7 Verification Matrices for Deliveries per Phase

Four delivery phases are identified, where the requirements are met in stages.

### 7.1 Phase 1: Development database system for raw data.

Deployments:

- Development database and data server systems.

Deliveries:

- Python package (pip or conda) with MetisWISE library. Including
  - Data Model for raw data.
  - Support for ingesting, querying, and retrieving simulated data.
  - Database initialization scripts.
  - Scripts for development and test setup.
  - Tests for consistency with DRLD and Pipeline.
- Initial ingestion script to run in Leiden integration hall.

Interfaces supported (for raw data, development infrastructure):

- Interface 1: Ready for functional testing.
- Interface 2: Not ready.
- Interface 3: Ready for functional testing.
- Interface 4: Ready for functional testing.

External risks:

- Simulated data should have the proper structure (as currently defined in the DRLD). Workaround: support part of the data.
- The WISE system is not properly open sourced. Workaround: have the software behind a login.

### 7.2 Phase 2: Test database system for raw and processed data
 Deployments:

- Test database and data server systems.

Deliveries:

- Python package with MetisWISE library.
  - Everything from Phase 1.
  - Support for ingesting, querying, and retrieving processed data.
  - Queries with the WISE hierarchical dot-syntax.
- Ingestion script for raw and processed data in Leiden integration hall.

Interfaces supported (for raw and processed data, test infrastructure):

- Interface 1: Ready for functional testing.
- Interface 2: Ready for functional testing.
- Interface 3: Ready for functional testing.
- Interface 4: Ready for functional testing.

External Risks:

- Pipeline produces incorrect files. Workaround: support only the files that are available.

### 7.3 Phase 3: Delivery of functional database system: entry level for Pipeline development

Deployments:

- Production database and data server systems.

Deliveries:

- Python package with
  - Everything from Phase 1 and 2.
  - Support for raw data from the instrument control software.
- Ingestion script for raw and processed data in Leiden integration hall.

Interfaces supported (for raw and processed data, on proposed production infrastructure):

- Interface 1: Ready for performance testing.
- Interface 2: Ready for performance testing.
- Interface 3: Ready for performance testing.
- Interface 4: Ready for performance testing.

External Risks:

- Instrument control software produces incorrect files. Workaround: store files as dumb files.
- Pipeline produces incorrect files. Workaround: store files as dumb files.
- No agreement for production infrastructure reached. Workaround: use an interim environment.

### 7.4 Phase 4: Delivery of production database system

Deployments:

- Production database and data server systems.

Deliveries:

- Python package with
  - Everything from Phase 1, 2 and 3.
- Ingestion script for raw and processed data in Leiden integration hall.

Interfaces supported (for raw and processed data, on production infrastructure):

- Interface 1: Ready for production.
- Interface 2: Ready for production.
- Interface 3: Ready for production.
- Interface 4: Ready for production.

Performance capabilities:

- Archive client and server software should support expected data rates.
- Maximum data rate is currently expected to be 100,000 files totaling 1 TiB per hour.

External Risks:

- Instrument control software produces incorrect files. Workaround: store files as dumb files.
- Pipeline produces incorrect files. Workaround: store files as dumb files.
- No agreement for production infrastructure reached. Workaround: scale back.

### 7.5 Phase 5 & 6: Operations and Maintenance of the Archive

The maintenance and operations phases are beyond the scope of the archive specification.

<!--
LocalWords:  AST SPE LIS 10s 60k
 -->
