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

This document specifies the Assembly Integration and Test (AIT) Archive for the
Mid-infrared E-ELT Imager and Spectrograph (METIS), an instrument for the Extremely
Large Telescope (ELT). It describes the archive deliverables, interfaces, expected
data volumes and user workflows, followed by requirements and a phased
verification plan.

### 1.1 Scope

The archive supports ingestion of simulated and instrument raw FITS data and
processed FITS products from the METIS Pipeline. It provides a metadata database,
bulk file storage, a web interface and a Python interface for finding and
retrieving those data. Its data model follows the Pipeline data model and the
Data Reduction Library Design (DRLD).

The archive supplies the data access needed for the scientific workflows in
section 5. Pipeline execution and scientific analysis are performed by users and
their software, as described in section 7.4. This specification covers the four
archive delivery phases; subsequent operations and maintenance are outside its
scope (section 7.6).

### 1.2 Reference documents

| Citation key | Document / source | Document number / issue | Location / availability |
| --- | --- | --- | --- |
| DRLD | Data Reduction Library Design | E-REP-AST-MET-1006, 1.0 | [METIS DRLD repository](https://github.com/AstarVienna/METIS_DRLD) |
| AIT data flow | METIS AIT Data Flow with Data Rates | December 2026 estimate | |
| Science-mode data rate | Science-mode data-rate source | E-LIS-NOVA-MET-1161, Rev 4 | |

### 1.3 Acronyms

| Acronym | Meaning |
| --- | --- |
| AIT | Assembly Integration and Test |
| API | Application Programming Interface |
| DRL | Data Reduction Library |
| DRLD | Data Reduction Library Design |
| ELT | Extremely Large Telescope |
| ESO | European Southern Observatory |
| FITS | Flexible Image Transport System |
| GUI | Graphical User Interface |
| ICS | Instrument Control Software |
| IFU | Integral Field Unit |
| LMS | L/M band Spectrograph Subsystem |
| METIS | Mid-infrared E-ELT Imager and Spectrograph |
| QC | Quality Control |
| WCU | Warm Calibration Unit |

## 2 Deliverables

The following deliverables implement the requirements in section 6. Their
availability and verification targets for each archive delivery phase are defined
in section 7.

### 2.1 Infrastructure

The archive separates searchable metadata from bulk file storage.

| Component | Purpose | Requirements |
| --- | --- | --- |
| Metadata database | Store FITS header information for archive queries. | [R_ARC_011](#r-arc-011) |
| Bulk data server | Store and retrieve the FITS files themselves. | [R_ARC_012](#r-arc-012) |

Both components are provided in three environments:

| Environment | Purpose | Requirement |
| --- | --- | --- |
| Development | Local setup for developing and experimenting with archive software. | [R_ARC_021](#r-arc-021) |
| Testing | Shared setup with a limited amount of storage for testing and validating new versions. | [R_ARC_022](#r-arc-022) |
| Production | Shared archive hosting the AIT data, with storage growing according to the capacity milestones. | [R_ARC_023](#r-arc-023) |

Archive access for account holders: [metis.hpc.rug.nl](https://metis.hpc.rug.nl).
Production capacity targets are
summarized in section 4 and verified at the METIS AIT Flow milestones in section 7.5.

### 2.2 Interfaces

![METIS AIT Archive Overview](assets/METIS_AIT_Archive_Overview.svg)

*Figure 1. Archive components and their four interfaces.*

| Interface | Caller and purpose | Requirement |
| --- | --- | --- |
| 1 — Raw-data ingestion | Software on the ICS / INS Workstation ingests raw FITS data. | [R_ARC_031](#r-arc-031) |
| 2 — Processed-data ingestion | Software on the Pipeline Workstation ingests processed FITS products. | [R_ARC_032](#r-arc-032) |
| 3 — Web GUI | Users with an archive account query metadata and download selected files through a browser. | [R_ARC_033](#r-arc-033) |
| 4 — Python API | Python applications and Jupyter notebooks ingest, query and retrieve archive data. | [R_ARC_034](#r-arc-034) |

Section 3 describes the workflow and data exchanged through each interface.

### 2.3 Python library and delivery tools

The archive software delivery includes the `MetisWISE` Python library, the data
model, server-side software for the infrastructure components in section 2.1,
and client software for interfaces 1, 2 and 4. The intended distribution is open
source; the conditional distribution arrangement is defined by
[R_ARC_304](#r-arc-304).

| Deliverable | Purpose | Requirements |
| --- | --- | --- |
| Installable Python library | Provide the MetisWISE client library as a package installable using pip or conda. | [R_ARC_001](#r-arc-001), [R_ARC_003](#r-arc-003) |
| Initialization and setup scripts | Initialize the database and set up development and testing environments. | [R_ARC_051](#r-arc-051), [R_ARC_052](#r-arc-052) |
| Model consistency tests | Check the archive data model against the DRLD and Pipeline. | [R_ARC_053](#r-arc-053) |
| Ingestion scripts | Ingest raw and processed FITS data in the Leiden integration hall. | [R_ARC_054](#r-arc-054), [R_ARC_055](#r-arc-055) |
| Delivery verification report | Record evidence, results and outstanding requirements for each delivery. | [R_ARC_057](#r-arc-057) |

### 2.4 Data model and supported data

The archive uses the data model defined by the Pipeline
([R_ARC_002](#r-arc-002)), with representations for raw and processed FITS data
([R_ARC_004](#r-arc-004), [R_ARC_005](#r-arc-005)). FITS header metadata are stored
in the database, while the FITS files are held by the bulk data server.

Data support is introduced in stages: simulated raw data for development, processed
Pipeline products for testing, and raw data from the instrument control software
for the production deployment ([R_ARC_041](#r-arc-041),
[R_ARC_042](#r-arc-042), [R_ARC_043](#r-arc-043)). The Python interface supports
queries across related objects using the WISE hierarchical dot-syntax
([R_ARC_035](#r-arc-035)). The phase assignments are specified in section 7.

## 3 Interfaces

All four interfaces use the Python object-relational mapping provided through
Interface 4. Interfaces 1 and 2 provide ingestion workflows; Interface 3 provides
browser access; Interface 4 is also available directly to Python programs.

### 3.1 Interface 1: Raw-data ingestion

**Caller and location:** The ICS / INS Workstation produces raw FITS data in its
staging area. A Python monitoring and ingestion script on the Instrument
Workstation monitors new data during AIT.

**Input:** Raw FITS files produced by the instrument control software, conforming
to the ESO format and METIS DRLD. Simulated raw data are used for the initial
development delivery.

**Operation and result:** The script automatically ingests the raw data into the
archive, making metadata available for queries and files available for retrieval.
The interface and the Leiden ingestion script are covered by
[R_ARC_031](#r-arc-031) and [R_ARC_054](#r-arc-054).

During normal instrument operations, OLAS uploads FITS files to the ESO archive.
An alternative for AIT is to support the ESO Archive ingestion interface so that
OLAS can upload directly to the METIS AIT Archive. This remains a feasibility
option, dependent on timely availability of OLAS; the monitoring and ingestion
script is the specified delivery approach.

### 3.2 Interface 2: Processed-data ingestion

**Caller and location:** The ESO data-processing system running the METIS Pipeline
on the Pipeline Workstation produces processed FITS products.

**Input:** FITS products produced by the METIS Pipeline.

**Operation and result:** Processed products are ingested into the archive for
metadata queries and file retrieval. Three levels of access are provided:

1. Direct ingestion through the Python API (Interface 4).
2. A script to ingest a specified FITS file.
3. A script and cron job to monitor a specified directory and ingest new files
   automatically.

The automatic interface is covered by [R_ARC_032](#r-arc-032), processed-data
support by [R_ARC_042](#r-arc-042), and the Leiden ingestion script by
[R_ARC_055](#r-arc-055).

### 3.3 Interface 3: Web GUI

**User and location:** A user with a METIS AIT Archive account accesses the archive
through a web browser.

**Input:** User queries and selections of archive data.

**Operation and result:** The user searches archive metadata, selects data and
downloads the corresponding files ([R_ARC_033](#r-arc-033)).

The [Kilo Degree Survey interface](https://dbview.astro-wise.org/) illustrates a
similar browser-based archive interface.

### 3.4 Interface 4: Python API

**Caller and location:** Python programs and Jupyter notebooks use the MetisWISE
client library in their Python environment.

**Input:** FITS files for ingestion, metadata query criteria and selections of
archive objects for retrieval.

**Operation and result:** The API supports ingestion, queries and retrieval through
the Python object-relational mapping ([R_ARC_034](#r-arc-034)). Queries can traverse
related archive objects using the WISE hierarchical dot-syntax
([R_ARC_035](#r-arc-035)); selected data are accessible as Python objects, and the
associated FITS files can be retrieved.

For example, an AIT test can query and retrieve earlier data that are no longer
available in the Instrument Workstation staging area.

## 4 Data Rates and Volume

The data volume and ingestion rate are expected to increase as more METIS
subsystems are integrated, with a substantial increase around January 2029.
The approximate planning figures and the specified delivery targets are
summarized below. The requirements in section 6 define the acceptance targets.

| Quantity / period | Planning basis | Requirement / target |
| --- | --- | --- |
| Storage for 2027–2028 | Approximately 200 TiB; the December 2026 AIT data-flow estimate is the basis for the early capacity requirement. | [R_ARC_202](#r-arc-202): at least 260 TiB up to METIS AIT Flow Phase E. |
| Total archive storage | Approximately 2 PiB; the capacity rationale uses the December 2026 estimate of 1.62 PiB plus approximately 30% margin. | [R_ARC_201](#r-arc-201): at least 2.1 PiB of usable capacity by the start of METIS AIT Flow Phase E. |
| Ingested data volume per hour | Approximately 1 TiB/hour; E-LIS-NOVA-MET-1161 Rev 4 gives a science-mode maximum of 10.5 TiB over a 10-hour night. | [R_ARC_203](#r-arc-203): up to 1.05 TiB/hour. |
| Ingested files per hour | The production delivery workload includes up to 100,000 FITS files per hour. | [R_ARC_204](#r-arc-204): up to 100,000 FITS files/hour. |

The calendar planning estimates and the lettered METIS AIT Flow milestones describe
different aspects of the storage plan; this document does not assign a calendar
date to Phase E. Archive delivery phases are numbered separately, as explained in
section 7.

![Expected METIS Data Volume](assets/cumulative_data_volume.svg)

*Figure 2. Expected cumulative archive data volume during METIS integration.*

## 5 Use Cases

The archive serves AIT test operators, AIT managers, calibration scientists and
METIS Pipeline operators. Additional users can apply for an archive account; the
account application procedure remains to be defined.

The following stories describe the scientific context. Each **Archive outcome**
identifies the archive operations needed by the user and links to the corresponding
requirement. Section 7.4 defines the verification targets for these operations.
Scientific analysis and Pipeline execution are carried out by the users and their
software.

### 5.1 Use case 1: Historical comparison and re-reduction

Teddy is part of the IFU integration team in Leiden and needs to determine whether the correction to the alignment of the LMS boresight was successful (METIS-9795). He takes data with cold METIS, determines the position of the boresight from the fresh data (multiple 10s of frames), and then calls up data from the archive to check whether the offset matches that determined during the warm intervention.

For this Teddy needs to access the processed LMS data from the previous bore-sight integration test 2 months ago. Teddy notices that the pipeline software has been updated in the intervening months, and hence wants to re-reduce the raw data from the initial boresight test.

**Archive outcome:** Find and retrieve historical processed LMS data and the corresponding raw data for comparison and re-reduction. ([R_ARC_101](#r-arc-101)).

### 5.2 Use case 2: Dark-current comparison across observing epochs

Benoit works at ESO in Garching. He needs to characterize the dark current of the Geosnap detector to see if this has changed due to the frequent warm up and cool down cycles. For this he needs access to >10 raw dark frames at >10 different exposure times from all the cool down periods (>5 epochs). This totals >500 frames (30 GB of data). He wishes to download this data set and analyze them locally on his own machine.

**Archive outcome:** Select raw dark frames by exposure time and observing epoch and retrieve the selected dataset for local analysis. ([R_ARC_102](#r-arc-102)).

### 5.3 Use case 3: Selective archiving of burst-mode data

Remko has just finished running the imager in burst mode for 10 minutes (60k frames = 4TB) to monitor the temperature of the readout electronics. He is interested in fine-tuning the liquid nitrogen pumps to reduce vibrations. After plotting the dark current properties against the temperature sensor values in the FITS headers, he plans to discard the data set. Just in case someone else redoes the test in the next cool down period, Remko wants to upload every 100th frame to the archive for posterity. Maybe they will be useful again in the future.

**Archive outcome:** Ingest a selected subset of burst-mode frames and make that subset available for later queries and retrieval. ([R_ARC_103](#r-arc-103)).

### 5.4 Use case 4: Retention of raw and processed observing runs

Yannis is responsible for tracking the scientific performance of METIS during AIT and commissioning. Therefore he is interested in determining the final sensitivity of METIS after using all the tricks the pipeline has to offer. He writes scripts which mimic the use of METIS on-sky and runs mock METIS observations in the integration Hall. To mock an hour-long observation, Yannis runs METIS with the expected read-out parameters for an hour-long OB, thus producing ~100 GB of raw data and several tens of GB of processed data. As it is his job to track the scientific readiness of METIS over time, he wishes to keep all raw and processed data from each observing run in the archive.

**Archive outcome:** Ingest, retain, query and retrieve the raw and processed data from each observing run. ([R_ARC_104](#r-arc-104)).

### 5.5 Use case 5: Selection by QC parameters and observation time

Kieran is working on the pipeline and wants to test whether the new persistence correction algorithm from ESO is any good. So Kieran uses some QC parameters to find a particular bright observation, and subsequently queries all exposures taken in the next two hours and downloads those to test the new algorithm.

**Archive outcome:** Find an observation using QC parameters, select exposures taken in the following two hours and retrieve them. ([R_ARC_105](#r-arc-105)).

### 5.6 Use case 6: Programmatic analysis of archive metadata

Roy van Boekel finds out that certain data sets are processed incorrectly, and suspects a dependency on the time of day. Roy quickly puts a script together that fetches a key QC parameter of the processed data, as well as the date and the fractional lunar illumination of the raw data, for hundreds of thousands of observations and plots the QC parameter as a function of time.

**Archive outcome:** Retrieve QC values, observation dates and fractional lunar illumination programmatically for hundreds of thousands of observations. ([R_ARC_106](#r-arc-106)).

### 5.7 Use case 7: Retrieval of WCU exposures for installation checks

The alignment of one of the filter wheels seems off during AIT; the archive is consulted for exposures from the WCU camera to verify that the filters were correctly installed.

**Archive outcome:** Find and retrieve WCU camera exposures relevant to checking the filter-wheel installation. ([R_ARC_107](#r-arc-107)).

## 6 Requirements

The requirements are grouped by topic. Each table gives the requirement identifier
and statement, followed by its rationale and verification methods. Section 7 links
these requirements to the archive delivery phases and their verification evidence.
Identifiers are allocated in ranges by topic; their numbers do not imply a
delivery sequence.

Verification methods are **Design** (review the proposed design), **Inspection**
(examine delivered software, configuration or records), and **Test** (exercise the
specified behaviour and record the result).

Requirements R_ARC_301 to R_ARC_306 apply only when the stated condition occurs.
A fallback does not demonstrate compliance with a requirement that it cannot meet;
any remaining gaps must be recorded in the delivery verification report.

### 6.1 Software and data model

<a id="r-arc-001"></a>

| R_ARC_001 | The Archive client software shall be delivered as a Python library. |
| --- | --- |
| **Rationale** | The rest of the METIS data reduction environment is mostly Python. |
| **Verification** | Design, Inspection |

<a id="r-arc-002"></a>

| R_ARC_002 | The Archive shall use the data model defined by the Pipeline. |
| --- | --- |
| **Rationale** | The Archive and the Pipeline should use the same data model. |
| **Verification** | Design, Inspection |

<a id="r-arc-003"></a>

| R_ARC_003 | The MetisWISE Python library shall be delivered as an installable package using pip or conda. |
| --- | --- |
| **Rationale** | Each deployment needs a reproducible way to install the delivered library. |
| **Verification** | Inspection, Test |

<a id="r-arc-004"></a>

| R_ARC_004 | The Archive data model shall represent raw FITS data in accordance with the DRLD and Pipeline data model. |
| --- | --- |
| **Rationale** | Raw data support is needed before processed data support is delivered. |
| **Verification** | Design, Test |

<a id="r-arc-005"></a>

| R_ARC_005 | The Archive data model shall represent processed FITS data in accordance with the DRLD and Pipeline data model. |
| --- | --- |
| **Rationale** | Raw and processed products need a common model for archive access. |
| **Verification** | Design, Test |

### 6.2 Services

<a id="r-arc-011"></a>

| R_ARC_011 | The Archive shall include a metadata database that stores FITS header information. |
| --- | --- |
| **Rationale** | The database allows the users to search for the FITS files they need. |
| **Verification** | Design, Inspection |

<a id="r-arc-012"></a>

| R_ARC_012 | The Archive shall include a bulk data server to store and retrieve FITS files. |
| --- | --- |
| **Rationale** | The data server allows the users to download the FITS files. |
| **Verification** | Design, Inspection |

### 6.3 Deployments

<a id="r-arc-021"></a>

| R_ARC_021 | The Archive shall provide a development environment with a metadata database and bulk data server that users can set up locally. |
| --- | --- |
| **Rationale** | A development environment allows people to experiment with the archive software themselves. |
| **Verification** | Design, Inspection |

<a id="r-arc-022"></a>

| R_ARC_022 | The Archive shall provide a shared testing environment with a metadata database and bulk data server for testing and validating new software versions. |
| --- | --- |
| **Rationale** | This will ensure smooth upgrades of the archive and will allow tests to be performed. |
| **Verification** | Design, Inspection |

<a id="r-arc-023"></a>

| R_ARC_023 | The Archive shall provide a production environment with a metadata database and bulk data server. |
| --- | --- |
| **Rationale** | This archive will host the data. |
| **Verification** | Design, Inspection |

### 6.4 Interfaces

<a id="r-arc-031"></a>

| R_ARC_031 | The Archive shall support Interface 1 for automatic ingestion of raw FITS data. |
| --- | --- |
| **Rationale** | Data should be ingested automatically. |
| **Verification** | Design, Test |

<a id="r-arc-032"></a>

| R_ARC_032 | The Archive shall support Interface 2 for automatic ingestion of processed FITS data. |
| --- | --- |
| **Rationale** | Processed data should be ingested automatically. |
| **Verification** | Design, Test |

<a id="r-arc-033"></a>

| R_ARC_033 | The Archive shall support Interface 3 for querying and downloading data through a web interface. |
| --- | --- |
| **Rationale** | Data should be accessible through a web interface. |
| **Verification** | Design, Test |

<a id="r-arc-034"></a>

| R_ARC_034 | The Archive shall support Interface 4 for ingesting, querying and retrieving data through a Python client library. |
| --- | --- |
| **Rationale** | Data should be accessible through a Python environment. |
| **Verification** | Design, Test |

<a id="r-arc-035"></a>

| R_ARC_035 | The Python interface shall support queries using the WISE hierarchical dot-syntax. |
| --- | --- |
| **Rationale** | Users need to query related archive objects through the data model. |
| **Verification** | Design, Test |

### 6.5 Data support

<a id="r-arc-041"></a>

| R_ARC_041 | The Archive shall support ingesting, querying and retrieving simulated raw FITS data conforming to the DRLD. |
| --- | --- |
| **Rationale** | Development and functional verification must be possible before instrument data are available. |
| **Verification** | Design, Test |

<a id="r-arc-042"></a>

| R_ARC_042 | The Archive shall support ingesting, querying and retrieving processed FITS data produced by the METIS Pipeline. |
| --- | --- |
| **Rationale** | Pipeline products must be accessible alongside raw observations. |
| **Verification** | Design, Test |

<a id="r-arc-043"></a>

| R_ARC_043 | The Archive shall support ingesting, querying and retrieving raw FITS data produced by the instrument control software. |
| --- | --- |
| **Rationale** | The production archive must support data from the instrument as well as simulations. |
| **Verification** | Design, Test |

### 6.6 Delivery tools and continuity

<a id="r-arc-051"></a>

| R_ARC_051 | The Archive delivery shall include database initialization scripts. |
| --- | --- |
| **Rationale** | A new archive deployment needs a repeatable database initialization procedure. |
| **Verification** | Inspection, Test |

<a id="r-arc-052"></a>

| R_ARC_052 | The Archive delivery shall include scripts to set up the development and testing environments. |
| --- | --- |
| **Rationale** | Developers and testers need to reproduce the supported environments. |
| **Verification** | Inspection, Test |

<a id="r-arc-053"></a>

| R_ARC_053 | The Archive delivery shall include tests for consistency of its data model with the DRLD and Pipeline. |
| --- | --- |
| **Rationale** | Model differences must be detected before a delivery is accepted. |
| **Verification** | Inspection, Test |

<a id="r-arc-054"></a>

| R_ARC_054 | The Archive delivery shall include an ingestion script for raw FITS data for use in the Leiden integration hall. |
| --- | --- |
| **Rationale** | Raw data ingestion must be deployable where integration tests are performed. |
| **Verification** | Inspection, Test |

<a id="r-arc-055"></a>

| R_ARC_055 | The Archive delivery shall include an ingestion script for processed FITS data for use in the Leiden integration hall. |
| --- | --- |
| **Rationale** | Processed data ingestion must be deployable alongside raw data ingestion. |
| **Verification** | Inspection, Test |

<a id="r-arc-056"></a>

| R_ARC_056 | Each archive delivery shall retain the capabilities delivered in earlier archive delivery phases. |
| --- | --- |
| **Rationale** | Later deliveries extend the archive while preserving existing workflows. |
| **Verification** | Inspection, Test |

<a id="r-arc-057"></a>

| R_ARC_057 | Each archive delivery shall include a verification report recording the result and supporting evidence for each applicable requirement, the applicable archive delivery phase and METIS AIT Flow milestone, any conditional fallbacks used, and outstanding requirements. |
| --- | --- |
| **Rationale** | Delivery acceptance needs a traceable record of what was verified and which limitations remain. |
| **Verification** | Inspection |

### 6.7 Use cases

<a id="r-arc-101"></a>

| R_ARC_101 | The Archive shall support the archive operations described in use case 1 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

<a id="r-arc-102"></a>

| R_ARC_102 | The Archive shall support the archive operations described in use case 2 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

<a id="r-arc-103"></a>

| R_ARC_103 | The Archive shall support the archive operations described in use case 3 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

<a id="r-arc-104"></a>

| R_ARC_104 | The Archive shall support the archive operations described in use case 4 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

<a id="r-arc-105"></a>

| R_ARC_105 | The Archive shall support the archive operations described in use case 5 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

<a id="r-arc-106"></a>

| R_ARC_106 | The Archive shall support the archive operations described in use case 6 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

<a id="r-arc-107"></a>

| R_ARC_107 | The Archive shall support the archive operations described in use case 7 in section 5. |
| --- | --- |
| **Rationale** | See use case description. |
| **Verification** | Design, Test |

### 6.8 Data rates and volumes

<a id="r-arc-201"></a>

| R_ARC_201 | The METIS Data Archive shall have a minimum usable capacity of 2.1 PiB. |
| --- | --- |
| **Rationale** | 2026 December METIS AIT Data Flow with Data Rates estimate of 1.62 PiB plus 30% margin. The maximum capacity is not needed until the start of Phase E of the METIS AIT Flow. |
| **Verification** | Design, Inspection |

<a id="r-arc-202"></a>

| R_ARC_202 | The Archive shall have a minimum capacity of 260 TiB for up to Phase E of the METIS AIT Flow. |
| --- | --- |
| **Rationale** | 2026 December METIS AIT Data Flow with Data Rates estimate of 200 TiB plus 30% margin. |
| **Verification** | Design, Inspection |

<a id="r-arc-203"></a>

| R_ARC_203 | The METIS Data Archive shall receive data from the Instrument Workstation at rates up to 1.05 TiB per hour. |
| --- | --- |
| **Rationale** | E-LIS-NOVA-MET-1161 Rev 4 science mode maximum data rate of 10.5 TiB over 10 hour night. |
| **Verification** | Design, Test |

<a id="r-arc-204"></a>

| R_ARC_204 | The Archive client and server software shall support ingestion of up to 100,000 FITS files per hour. |
| --- | --- |
| **Rationale** | The file handling rate must be verified in addition to the data volume rate. |
| **Verification** | Design, Test |

### 6.9 Conditional delivery and fallback arrangements

<a id="r-arc-301"></a>

| R_ARC_301 | If simulated data do not conform to the DRLD, the development delivery shall identify and support the conforming subset and document unsupported data. |
| --- | --- |
| **Rationale** | Early development must be able to proceed with incomplete simulator coverage. |
| **Verification** | Inspection, Test |

<a id="r-arc-302"></a>

| R_ARC_302 | If Pipeline products are unavailable or nonconforming during testing, the testing delivery shall identify and support the available conforming subset and document gaps. |
| --- | --- |
| **Rationale** | Pipeline availability may limit the scope of early functional verification. |
| **Verification** | Inspection, Test |

<a id="r-arc-303"></a>

| R_ARC_303 | If instrument or Pipeline FITS files cannot be represented by the data model, the Archive shall support storing and retrieving those files as bulk files without a typed data-model representation. |
| --- | --- |
| **Rationale** | Files need to be preserved while upstream format problems are resolved. |
| **Verification** | Design, Test |

<a id="r-arc-304"></a>

| R_ARC_304 | If WISE open-source availability prevents public delivery, the development delivery shall provide access-controlled software distribution. |
| --- | --- |
| **Rationale** | Development access needs a fallback while open-source availability is unresolved. |
| **Verification** | Inspection |

<a id="r-arc-305"></a>

| R_ARC_305 | If the production infrastructure agreement is not available for archive delivery Phase 3, an interim environment shall be provided for functional verification and preparation for performance testing. |
| --- | --- |
| **Rationale** | Functional delivery must be able to proceed while infrastructure arrangements are pending. |
| **Verification** | Inspection, Test |

<a id="r-arc-306"></a>

| R_ARC_306 | If the production infrastructure agreement is not available for archive delivery Phase 4, the delivery shall document a reduced deployment scope and identify the requirements that remain unmet. |
| --- | --- |
| **Rationale** | Scaling back a delivery must make its limitations explicit. |
| **Verification** | Inspection |

## 7 Verification Matrices for Deliveries per Phase

Four archive delivery phases are identified below. These numbered phases are
separate from the lettered phases of the METIS AIT Flow referenced by the capacity
requirements. No equivalence between the two phase schemes is assumed.

The matrices define planned delivery targets and the evidence required to verify
them; they do not record completed verification. Under [R_ARC_057](#r-arc-057),
each delivery report records the result and evidence for the applicable requirements, including limitations,
conditional fallbacks and outstanding requirements. Later deliveries retain earlier
capabilities under [R_ARC_056](#r-arc-056); their verification includes regression
checks of those capabilities.

For interface milestones, **ready for functional testing** means the interface is
installed and a representative workflow can be exercised on the stated data and
environment. **Ready for performance testing** means functional checks pass and the
interface is configured for representative load tests. **Ready for production**
means the applicable functional, use-case and performance checks pass on the
production deployment. These are acceptance targets for the linked interface
requirements, not claims that verification has already succeeded.

**Checks common to the delivery phases**

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_056](#r-arc-056) | For Phases 2 to 4, inspect the retained capabilities and record regression-check results against earlier deliveries. |
| [R_ARC_057](#r-arc-057) | Inspect each delivery verification report for requirement-by-requirement results, evidence, applicable milestones, conditional fallbacks and outstanding requirements. |

### 7.1 Phase 1: Development database system for raw data

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_011](#r-arc-011), [R_ARC_012](#r-arc-012), [R_ARC_021](#r-arc-021) | Provide the local development database and bulk data server. Inspect configuration and demonstrate metadata access and file storage/retrieval. |
| [R_ARC_001](#r-arc-001), [R_ARC_003](#r-arc-003) | Deliver the MetisWISE library as a pip- or conda-installable package. Inspect the package and demonstrate installation and import. |
| [R_ARC_002](#r-arc-002), [R_ARC_004](#r-arc-004), [R_ARC_053](#r-arc-053) | Deliver the raw-data model and consistency tests. Review the model against the DRLD and Pipeline and record the test results. |
| [R_ARC_041](#r-arc-041) | Demonstrate ingestion, querying and retrieval of simulated raw FITS data. |
| [R_ARC_051](#r-arc-051), [R_ARC_052](#r-arc-052) | Deliver database initialization and development/test setup scripts. Inspect them and demonstrate setup of a clean development environment; verify the shared test setup in Phase 2. |
| [R_ARC_054](#r-arc-054) | Deliver the initial raw-data ingestion script for the Leiden integration hall. Inspect the deployment procedure and exercise the script with representative simulated raw data. |
| [R_ARC_031](#r-arc-031), [R_ARC_033](#r-arc-033), [R_ARC_034](#r-arc-034) | Interfaces 1, 3 and 4 are ready for functional testing with raw data on the development infrastructure. Demonstrate their representative workflows and record limitations. |
| [R_ARC_032](#r-arc-032) | Interface 2 is deferred to Phase 2; processed-data ingestion is not an acceptance target for Phase 1. |

**Conditional fallbacks**

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_041](#r-arc-041), [R_ARC_301](#r-arc-301) | If simulated files do not match the DRLD, identify and test the conforming subset and record the unsupported files and verification gaps. |
| [R_ARC_001](#r-arc-001), [R_ARC_003](#r-arc-003), [R_ARC_304](#r-arc-304) | If WISE open-source availability prevents public delivery, inspect the access-controlled distribution and record how developers obtain the package. |

### 7.2 Phase 2: Test database system for raw and processed data

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_011](#r-arc-011), [R_ARC_012](#r-arc-012), [R_ARC_022](#r-arc-022), [R_ARC_052](#r-arc-052) | Provide the shared testing database and bulk data server. Demonstrate the test setup scripts and metadata and file access on that environment. |
| [R_ARC_001](#r-arc-001), [R_ARC_003](#r-arc-003), [R_ARC_056](#r-arc-056) | Deliver the updated MetisWISE package, retaining Phase 1 capabilities. Record installation and regression-check results. |
| [R_ARC_002](#r-arc-002), [R_ARC_005](#r-arc-005), [R_ARC_042](#r-arc-042), [R_ARC_053](#r-arc-053) | Deliver the processed-data model and demonstrate ingestion, querying and retrieval of Pipeline products. Record DRLD/Pipeline consistency-test results. |
| [R_ARC_034](#r-arc-034), [R_ARC_035](#r-arc-035) | Demonstrate queries traversing related objects using the WISE hierarchical dot-syntax. |
| [R_ARC_054](#r-arc-054), [R_ARC_055](#r-arc-055) | Deliver the raw- and processed-data ingestion scripts for the Leiden integration hall and demonstrate both on representative FITS files. |
| [R_ARC_031](#r-arc-031), [R_ARC_032](#r-arc-032), [R_ARC_033](#r-arc-033), [R_ARC_034](#r-arc-034) | All four interfaces are ready for functional testing with raw and processed data on the testing infrastructure. Record representative workflow results. |

**Conditional fallbacks**

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_005](#r-arc-005), [R_ARC_042](#r-arc-042), [R_ARC_302](#r-arc-302) | If Pipeline products are unavailable or nonconforming, identify and test the available conforming subset and record missing products and verification gaps. |

### 7.3 Phase 3: Functional production database system for Pipeline development

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_011](#r-arc-011), [R_ARC_012](#r-arc-012), [R_ARC_023](#r-arc-023) | Deploy the production database and bulk data server on the proposed production infrastructure. Inspect configuration and demonstrate metadata and file access. |
| [R_ARC_001](#r-arc-001), [R_ARC_003](#r-arc-003), [R_ARC_056](#r-arc-056) | Deliver the updated MetisWISE package with the Phase 1 and 2 capabilities retained. Record installation and regression-check results. |
| [R_ARC_004](#r-arc-004), [R_ARC_043](#r-arc-043), [R_ARC_053](#r-arc-053) | Demonstrate ingestion, querying and retrieval of raw data from the instrument control software and record model consistency-test results. |
| [R_ARC_054](#r-arc-054), [R_ARC_055](#r-arc-055) | Demonstrate the Leiden ingestion scripts with instrument raw data and Pipeline products. |
| [R_ARC_031](#r-arc-031), [R_ARC_032](#r-arc-032), [R_ARC_033](#r-arc-033), [R_ARC_034](#r-arc-034), [R_ARC_203](#r-arc-203), [R_ARC_204](#r-arc-204) | All four interfaces are ready for performance testing with raw and processed data. Record functional-check results and the load-test configuration for the data-volume and file-count targets; full performance acceptance is due in Phase 4. |

**Conditional fallbacks**

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_042](#r-arc-042), [R_ARC_043](#r-arc-043), [R_ARC_303](#r-arc-303) | If instrument or Pipeline files cannot be represented by the data model, demonstrate bulk-file storage and retrieval and identify which typed ingestion checks remain unmet. |
| [R_ARC_023](#r-arc-023), [R_ARC_305](#r-arc-305) | If the production infrastructure agreement is pending, demonstrate the interim environment and document which production deployment and performance checks remain outstanding. |

### 7.4 Phase 4: Production database system

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_011](#r-arc-011), [R_ARC_012](#r-arc-012), [R_ARC_023](#r-arc-023) | Inspect the production database and bulk data server configuration and demonstrate operational metadata and file access. |
| [R_ARC_001](#r-arc-001), [R_ARC_003](#r-arc-003), [R_ARC_056](#r-arc-056) | Deliver the production MetisWISE package with the Phase 1, 2 and 3 capabilities retained. Record installation and regression-check results. |
| [R_ARC_054](#r-arc-054), [R_ARC_055](#r-arc-055) | Verify the raw- and processed-data ingestion scripts in the Leiden integration hall deployment. |
| [R_ARC_031](#r-arc-031), [R_ARC_032](#r-arc-032), [R_ARC_033](#r-arc-033), [R_ARC_034](#r-arc-034) | All four interfaces are ready for production with raw and processed data. Record functional acceptance on the production infrastructure. |
| [R_ARC_101](#r-arc-101) | Use case 1: retrieve historical processed LMS data and the corresponding raw data needed for re-reduction. |
| [R_ARC_102](#r-arc-102) | Use case 2: select dark frames by exposure time and observing epoch and retrieve the selected dataset. |
| [R_ARC_103](#r-arc-103) | Use case 3: ingest a selected subset of burst-mode frames and demonstrate that this subset can be queried and retrieved. |
| [R_ARC_104](#r-arc-104) | Use case 4: ingest, retain, query and retrieve the raw and processed data from an observing run. |
| [R_ARC_105](#r-arc-105) | Use case 5: select an observation by QC parameters, query exposures taken in the following two hours and retrieve them. |
| [R_ARC_106](#r-arc-106) | Use case 6: retrieve QC values, observation dates and fractional lunar illumination through a Python script for hundreds of thousands of observations; record the sample size and query results. |
| [R_ARC_107](#r-arc-107) | Use case 7: select and retrieve WCU camera exposures relevant to filter-wheel installation checks. |
| [R_ARC_203](#r-arc-203), [R_ARC_204](#r-arc-204) | Measure ingestion throughput through the Archive client and server: up to 1.05 TiB per hour and up to 100,000 FITS files per hour. Record the workload, file sizes, duration, configuration and achieved rates against both requirements. |

Use-case verification covers the archive operations needed for the scientific
workflows in section 5. The subsequent scientific analysis and Pipeline reduction
are performed by the users and their software.

**Conditional fallbacks**

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_042](#r-arc-042), [R_ARC_043](#r-arc-043), [R_ARC_303](#r-arc-303) | If instrument or Pipeline files remain nonconforming, demonstrate bulk-file preservation and retrieval and record the unmet typed ingestion requirements. |
| [R_ARC_023](#r-arc-023), [R_ARC_203](#r-arc-203), [R_ARC_204](#r-arc-204), [R_ARC_306](#r-arc-306) | If the production infrastructure agreement is still pending, inspect the reduced deployment scope and list the production and performance requirements that remain unmet. A scaled-back delivery does not establish full production acceptance. |

### 7.5 Capacity verification at METIS AIT Flow milestones

Capacity grows with the METIS AIT Flow, independently of the archive delivery phase
number. The delivery report shall identify the applicable AIT Flow milestone and
record the capacity available at that milestone.

| Requirement(s) | Delivery target and verification evidence |
| --- | --- |
| [R_ARC_202](#r-arc-202) | Verify at least 260 TiB for the period up to AIT Flow Phase E by inspecting the allocated storage and recording its capacity. |
| [R_ARC_201](#r-arc-201) | Verify at least 2.1 PiB of usable capacity by the start of AIT Flow Phase E by inspecting the storage configuration and recording usable capacity. |

### 7.6 Phases 5 and 6: Operations and maintenance

The operations and maintenance phases remain outside the scope of this specification;
no additional delivery requirements or verification targets are assigned to them.

<!--
LocalWords:  AST SPE LIS 10s 60k
 -->
