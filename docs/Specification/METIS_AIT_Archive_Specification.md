![METIS](assets/metis-logo.png)

# METIS AIT Data Archive Specification

| Document field | Value |
| --- | --- |
| Document number | E-SPE-NOVA-MET-2449 |
| Issue | 0.1 |
| Issue date | 2026-11-24 |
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
| 0.1 | 2026-11-24| H. Buddelmeijer | Initial Version |

## Contents

- [Signature and approval](#signature-and-approval)
- [Revision history](#revision-history)
- [Introduction](#introduction)
  - [Scope](#scope)
  - [Reference documents](#reference-documents)
  - [Acronyms](#acronyms)
- [Deliverables](#deliverables)
  - [Infrastructure](#infrastructure)
  - [Interfaces](#interfaces)
  - [Python Library](#python-library)
- [Interfaces](#interfaces_1)
  - [Interface1: ingest interface between ICS / INS Workstation and METIS AIV Archive](#interface1-ingest-interface-between-ics-ins-workstation-and-metis-aiv-archive)
  - [Interface2: ingest interface between METIS AIV Pipeline Workstation and and METIS AIV Archivea](#interface2-ingest-interface-between-metis-aiv-pipeline-workstation-and-and-metis-aiv-archivea)
  - [Interface3: Web-browser-based Graphical User Interface between the user and the METIS AIV Archive](#interface3-web-browser-based-graphical-user-interface-between-the-user-and-the-metis-aiv-archive)
  - [Interface4: Application Programmatic Interface between Python programs and METIS AIV Archive](#interface4-application-programmatic-interface-between-python-programs-and-metis-aiv-archive)
- [Data Rates](#data-rates)
- [Use Cases](#use-cases)
- [Requirements](#requirements)
- [Verification Matrices for Deliveries per Phase](#verification-matrices-for-deliveries-per-phase)
  - [Phase 1: Development database system for raw data.](#phase-1-development-database-system-for-raw-data)
  - [Phase 2: Test database system for raw and processed data](#phase-2-test-database-system-for-raw-and-processed-data)
  - [Phase 3: Delivery of functional database system: entry level for Pipeline development](#phase-3-delivery-of-functional-database-system-entry-level-for-pipeline-development)
  - [Phase 4: Delivery of production database system](#phase-4-delivery-of-production-database-system)

## Introduction

This document specifies the METIS AIT Archive.

### Scope

This document describes the AIT Archive for the Mid-infrared E-ELT Imager and Spectrograph (METIS), one of the instruments for the Extremely Large Telescope (ELT).

### Reference documents

| Citation key | Title | Document number / issue | Link |
| --- | --- | --- | --- |
| DRLD | Data Reduction Library Design | (E-REP-AST-MET-1006, 1.0 | https://github.com/AstarVienna/METIS_DRLD |

### Acronyms

This document employs several abbreviations and acronyms to refer concisely to an item, after it has been introduced.
The following list helps the reader recall the extended meaning of each short expression.

| Acronym | Meaning |
| --- | --- |
| AIT | Assembly Integration and Test |
| DRL | Data Reduction Library |
| ELT | Extremely Large Telescope |
| ESO | European Southern Observatory |
| FITS | Flexible Image Transport System |
| METIS | Mid-infrared E-ELT Imager and Spectrograph |

## Deliverables

### Infrastructure

METIS AIV Archive infrastructure consisting of following components:

- database for metadata, e.g. FITS headers (the current version is accessible for those with an account at https://metis.hpc.rug.nl)
- bulk storage area for FITS files (and any other bulky data items if needed).

There will be three versions of this infrastructure:

- Development, to run locally on your machine.
- Testing, a shared infrastructure for testing and validation, with a small amount of storage.
- Production, a shared infrastructure with a large amount of storage.

The production system will grow with the respective data rates.

### Interfaces

![METIS AIT Archive Overvies](assets/METIS_AIT_Archive_Overview.svg)

The archive has four interfaces

- Interface1: ingest interface between the ICS / INS Workstation and METIS AIV Archive. This is a software→software interface that allows the raw FITS files to be ingested into the METIS Archive.
- Interface2: an interface between the ESO-Data Processing System with the METIS pipeline on the PIP Workstation and the METIS AIV Archive. This is a software→software interface that allows the processed FITS files output by the pipeline to be ingested into the METIS AIV Archive. 
- Interface3: a web-browser-based Graphical User Interface between the user and the METIS AIV Archive. This is a user↔software interface that allows any person anywhere to query and download data items from the archive. Provided that user has a METIS AIT Archive user account.
- Interface4: an Application Programming Interface for software applications (including jupyter notebooks) to query the METIS Archive and then retrieve data items from the archive as Python objects.

### Python Library

Open source python package(s) called `MetisWISE`, with

- The METIS AIV Data Model (see below)
- The server side software for both infrastructure components above.
- The client software for interfaces 1, 2 and 4 above.


## Interfaces

Four interfaces are distinguished.

### Interface1: ingest interface between ICS / INS Workstation and METIS AIV Archive

The ICS / INS Workstation outputs on the staging area the FITS data that are ESO compliant and conform to the METIS DRLD. During normal operations, the OLAS software will upload the FITS files to the ESO archive. During AIV,  a python Monitoring & Ingest Script installed on the INST Workstation will monitor arrival of new raw FITS data and ingest it into the METIS AIV Archive instead.

Alternatively, if feasible, the METIS AIV Archive will support the data ingestion interface of the ESO Archive such that the OLAS software itself can be used to ingest the data. This option mimics operations more closely, but would require the OLAS software to be available to us in a timely manner.

### Interface2: ingest interface between METIS AIV Pipeline Workstation and and METIS AIV Archivea

Interface2 will have three levels:
- Interface4 already contains support for ingesting data that can be used as-is. Based upon that we will provide:
- A script to ingest a specific FITS file.
- A script + cronjob to monitor a specific directory for new files to ingest automatically.

### Interface3: Web-browser-based Graphical User Interface between the user and the METIS AIV Archive
For illustration, the similar interface for the MICADO Simulated Archive: the  MICADO Simulated Archive web service.

### Interface4: Application Programmatic Interface between Python programs and METIS AIV Archive
All other interfaces are built upon the Python Object-Relational Mapping, but this Python interface can be used on its own. For example, some of the METIS AIV tests might require data that is no longer on the Staging Area. This data can then be queried and retrieved programmatically from the archive.

## Data Rates

TODO


## Use Cases

The Platform is meant to be used by following users:

- AIV Test Operator
- AIV manager
- Calibration Scientist
- METIS Pipeline Operator

Additional users can apply for an account on the METIS AIV Archive; the procedure for this is to be written.

Some user stories for the archive

1. Time evolution of METIS construction / functionality
Teddy is part of the IFU integration team in Leiden and needs to determine whether the correction to the alignment of the LMS boresight was successful (METIS-9795). He takes data with cold METIS, determines the position of the boresight from the fresh data (multiple 10s of frames), and then calls up data from the archive to check whether the offset matches that determined during the warm intervention. 
For this Teddy needs to access the processed LMS data from the previous bore-sight integration test 2 months ago. Teddy notices that the pipeline software has been updated in the intervening months, and hence wants to re-reduce the raw data from the initial boresight test.

2. Benoit works at ESO in Garching. He needs to characterise the dark current of the Geosnap detector to see if this has changed due to the frequent warm up and cool down cycles. For this he needs access to >10 raw dark frames at >10 different exposure times from all the cool down periods (>5 epochs). This totals >500 frames (30 GB of data). He wishes to download this data set and analyse them locally on his own machine.

3. Remko has just finished running the imager in burst mode for 10 minutes (60k frames = 4TB) to monitor the temperature of the readout electronics. He is interested in fine-tuning the liquid nitrogen pumps to reduce vibrations. After plotting the dark current properties against the temperature sensor values in the FITS headers, he plans to discard the data set. Just in case some-one else redoes the test in the next cool down period, Remko wants to upload every 100th frame to the archive for posterity. Maybe they will be useful again in the future.

4. Yannis is responsible for tracking the scientific performance of METIS during AIV and commissioning. Therefore he is interested in determining the final sensitivity of METIS after using all the tricks the pipeline has to offer. He writes scripts which mimic the use of METIS on-sky and runs mock METIS observations in the integration Hall. To mock an hour-long observation, Yannis runs METIS with the expected read-out parameters for an hour-long OB, thus producing ~100 GB of raw data and several 10 GBs of processed data. As it is his job to track the scientific readiness of METIS over time, he wishes to keep all raw and processed data from each observing run in the archive.

5. Kieran is working on the pipeline and wants to test whether the new persistence correction algorithm from ESO is any good. So Kieran uses some QC parameters to find a particular bright observation, and subsequently queries all exposures taken in the next two hours and downloads those to test the new algorithm.

6. Roy van Boekel finds out that certain data sets are processed incorrectly, and suspects a dependency on the time of day. Roy quickly puts a script together that fetches a key QC parameter of the processed data, as well as the date and the fractional lunar illumination of the raw data, for hundreds of thousands of observations and plots the QC parameter as a function of time.



## Requirements

We summarize the following requirements:

Software:

- [ ] A Python library for the archive (MetisWISE)
- [ ] Using the Data Model as defined by the Pipeline

Services:

- [ ] Metadadata database
- [ ] Bulk file storage

In three different deployments:

- [ ] Development
- [ ] Testing
- [ ] Production

Supporting the following interfaces

- [ ] Interface 1
- [ ] Interface 2
- [ ] Interface 3
- [ ] Interface 4

Meeting the following use cases

- [ ] Usecase 1
- [ ] Usecase 2
- [ ] Usecase 3
- [ ] Usecase 4
- [ ] Usecase 5
- [ ] Usecase 6

Achieving the following data rates/volumes

- [ ] TODO



## Verification Matrices for Deliveries per Phase

Four delivery phases are identified, where the requirements are met in stages.

### Phase 1: Development database system for raw data.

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
- The WISE system is properly open sourced. Workaround: have the software behind a login.

### Phase 2: Test database system for raw and processed data
 Deployments:

- Test database and data server systems.

Deliveries:

- Python package with MetisWISE library.
  - Everything from Phase 1.
  - Support for ingesting, querying, and retrieving processed data.
  - Queries with the WISE hierarchical dot-syntax.
- Ingestion script for raw and processed data in Leiden integration hall.

Interfaces supported (for raw and processed data data, test infrastructure):

- Interface 1: Ready for functional testing.
- Interface 2: Ready for functional testing.
- Interface 3: Ready for functional testing.
- Interface 4: Ready for functional testing.

External Risks:
- Pipeline produces incorrect files. Workaround: support only the files that are available.

### Phase 3: Delivery of functional database system: entry level for Pipeline development

Deployments:

- Production database and data server systems.

Deliveries:

- Python package with
  - Everything from Phase 1 and 2.
  - Support for raw data from the instrument control software.
- Ingestion script for raw and processed data in Leiden integration hall.

Interfaces supported (for raw and processed data data, on proposed production infrastructure):

- Interface 1: Ready for performance testing.
- Interface 2: Ready for performance testing.
- Interface 3: Ready for performance testing.
- Interface 4: Ready for performance testing.

External Risks:

- Instrument control software produces incorrect files. Workaround: store files as dumb files.
- Pipeline produces incorrect files. Workaround: store files as dumb files.
- No agreement for production infrastructure reached. Workaround: use an interim environment.

### Phase 4: Delivery of production database system

Deployments:

- Production database and data server systems.

Deliveries:

- Python package with
  - Everything from Phase 1, 2 and 3.
- Ingestion script for raw and processed data in Leiden integration hall.

Interfaces supported (for raw and processed data data, on production infrastructure):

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
