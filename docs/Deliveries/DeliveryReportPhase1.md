![METIS](assets/metis-logo.png)

# METIS AIT Archive Delivery Report Phase 1

| Document field | Value |
| --- | --- |
| Document number | ENT-TT-MTS-DLV-001 |
| Issue | 0.1 |
| Issue date | 2026-12-17 |
| Work package | 2.5.2 |

## Signature and approval

| Role | Name | Date / approval record | Signature |
| --- | --- | --- | --- |
| Prepared | H. Buddelmeijer | 2026-12-17 | |
| Reviewed | |  | |
| Approved |  |  | |
| Released |  | | |

## Revision history

| Issue | Date | Owner | Changes |
| --- | --- | --- | --- |
| 0.1 | 2026-12-16| H. Buddelmeijer | Initial Draft |

## Contents

- [Signature and approval](#signature-and-approval)
- [Revision history](#revision-history)
- [1 METIS AIT Archive Delivery Report Phase 1](#1-metis-ait-archive-delivery-report-phase-1)
- [2 Deliveries](#2-deliveries)
- [3 Phase 1 requirements matrix](#3-phase-1-requirements-matrix)

## 1 METIS AIT Archive Delivery Report Phase 1

This report describes the delivery corresponding to the [Statement of Work (SOW), TT-MTS-SOW-001](#11-reference-documents), and the [Project Order (PO), PO-TT-Entropynaut-261215-14](#11-reference-documents). Both documents are version 1, dated 2026/12/14.

### 1.1 Reference documents

| Citation key | Document / source | Document number / issue | Location / availability |
| --- | --- | --- | --- |
| SOW | Statement of Work | TT-MTS-SOW-001, version 1, 2026/12/14 | |
| PO | Project Order | PO-TT-Entropynaut-261215-14, version 1, 2026/12/14 | |
| Specification | METIS AIT Data Archive Specification | E-SPE-NOVA-MET-2449, issue 0.2, 2026-12-08 | [Archive Specification](../Specification/METIS_AIT_Archive_Specification.md) |
| DRLD | Data Reduction Library Design | E-REP-AST-MET-1006, 1.0 | [METIS DRLD repository](https://github.com/AstarVienna/METIS_DRLD) |

## 2 Deliveries

D1. Development database and data-server systems, deployed for Phase 1 functional testing.
D2. Installable MetisWISE Python package (pip or conda), including the raw-data model and simulated raw-data ingestion/query/retrieval functions.
D3. Database initialization scripts and development/test setup scripts.
D4. Tests for consistency with METIS DRLD and Pipeline, with test results.
D5. Initial ingestion script for use in the Leiden integration hall.
D6. Interfaces 1, 3 and 4 available for functional testing on development infrastructure; Interface 2 is not ready.
### 2.1 D1 Development database

The development database is ran locally and can be deployed in three ways:

- By running the test suite of `MetisWISE` (see D2).
- Through `podman-compose` as described in `METIS_Environments`.
- Manually by following the podman files in `METIS_Environments`.

The `METIS_Environments` code can be found at https://github.com/AstarVienna/METIS_Environments, see the [README.md](https://github.com/AstarVienna/METIS_Environments/blob/main/README.md) for usage instructions.

`METIS_Environments` provides a local development database and data server, an interactive Jupyter notebook environment for accessing the database.
The ScopeSIM simulator is automatically ran through `METIS_Simulations`, the data is processed with the METIS Pipeline through the `EDPS` and the data is subsequently ingested into the development archive.

### 2.2 D2 MetisWISE Python package

This delivery corresponds to version 0.0.6 of the MetisWISE Python package.
The MetisWISE Python package can be found as

- Wheels package on https://pip.entropynaut.com/packages/metiswise/metiswise-0.0.6-py3-none-any.whl.
- Source package on https://pip.entropynaut.com/packages/metiswise/metiswise-0.0.6.tar.gz.
- Source repository on https://github.com/AstarVienna/MetisWISE/tree/v0.0.6.

For the installation instructions, see the package [README.md](https://github.com/AstarVienna/MetisWISE/tree/v0.0.6).

The needed `commonwise` dependency can be found on the same pipe server;

### 2.3 D3 Database Initialization scripts

The database initialization script is the [`dbtestsetup.py`](https://github.com/AstarVienna/MetisWISE/blob/v0.0.6/metiswise/tools/dbtestsetup.py) script.

### 2.4 D4 Test for consistency

The consistency tests with the Data Reduction Library Design (DRLD) is implicit, as this version of the archive creates the data model from the DRLD.

The consistency with the pipeline is verified by ingesting all files from the simulations and Pipeline release with the [`ingest_file.py`](https://github.com/AstarVienna/MetisWISE/blob/v0.0.6/metiswise/tools/ingest_file.py) script.  The only data products that could not be ingested were `LM_IMAGE_SKY_RAW` and `N_IMAGE_SKY_RAW` files, because these used different `DPR` keywords than described in the DRLD.

Subsequent releases of MetisWISE will use the Pipeline as the source of truth to ensure compatibility with the pipeline.

### 2.5 D5 Initial ingestion script

The ingestion services is a podman image called `ConanTheLibrarian` hosted at https://gitlab.strw.leidenuniv.nl/metis-ait-leiden/metis-drs-setup/-/tree/main/ConanTheLibrarian.

### 2.6 D6 Interfaces ready

Interfaces 1, 3 and 4 available for functional testing on development infrastructure (see Specification).

- Interface 1 can be used by starting the `ConanTheLibrarian` podman container.
- Interface 2 is not yet ready.
- Interface 3 can be used by visiting the dbviewer container when starting a `METIS_Environment`.
- Interface 4 can be used by importing `metiswise` from the `MetisWISE` Python package.

## 3 Phase 1 requirements matrix

The matrix follows the Phase 1 targets and conditional fallbacks in
[Specification section 7.1](../Specification/METIS_AIT_Archive_Specification.md#71-phase-1-development-database-system-for-raw-data),
including the common delivery-report requirement. Interface milestones refer to
readiness for functional testing on development infrastructure. The applicable
METIS AIT Flow milestone is not yet identified in this report.

| Requirement | Phase 1 target | Report reference | Recorded status | Evidence and outstanding verification |
| --- | --- | --- | --- | --- |
| [R_ARC_001](../Specification/METIS_AIT_Archive_Specification.md#r-arc-001) | Python client library | [D2](#22-d2-metiswise-python-package) | Delivery described | Version 0.0.6 package and source links are provided. |
| [R_ARC_002](../Specification/METIS_AIT_Archive_Specification.md#r-arc-002) | Pipeline data model | [D4](#24-d4-test-for-consistency) | Delivery described | The model is generated from the DRLD. |
| [R_ARC_003](../Specification/METIS_AIT_Archive_Specification.md#r-arc-003) | Installable package | [D2](#22-d2-metiswise-python-package) | Delivery described | Wheel, source package and installation instructions are linked. |
| [R_ARC_004](../Specification/METIS_AIT_Archive_Specification.md#r-arc-004) | Raw FITS data model | [D4](#24-d4-test-for-consistency) | Limitations reported | Ingestion is reported with two unsupported raw categories. |
| [R_ARC_011](../Specification/METIS_AIT_Archive_Specification.md#r-arc-011) | Metadata database | [D1](#21-d1-development-database) | Delivery described | Deployment methods are provided. |
| [R_ARC_012](../Specification/METIS_AIT_Archive_Specification.md#r-arc-012) | Bulk data server | [D1](#21-d1-development-database) | Delivery described | The deployment of a development data server is described.. |
| [R_ARC_021](../Specification/METIS_AIT_Archive_Specification.md#r-arc-021) | Development environment | [D1](#21-d1-development-database) | Delivery described | Local deployment options are listed. |
| [R_ARC_031](../Specification/METIS_AIT_Archive_Specification.md#r-arc-031) | Interface 1: raw ingestion | [D5](#25-d5-initial-ingestion-script), [D6](#26-d6-interfaces-ready) | Readiness reported | ConanTheLibrarian is identified. |
| [R_ARC_032](../Specification/METIS_AIT_Archive_Specification.md#r-arc-032) | Interface 2: processed ingestion | [D6](#26-d6-interfaces-ready) | Deferred to Phase 2 | Interface 2 is not ready and is outside the Phase 1 acceptance target. |
| [R_ARC_033](../Specification/METIS_AIT_Archive_Specification.md#r-arc-033) | Interface 3: web access | [D6](#26-d6-interfaces-ready) | Readiness reported | The dbviewer container is identified. |
| [R_ARC_034](../Specification/METIS_AIT_Archive_Specification.md#r-arc-034) | Interface 4: Python access | [D2](#22-d2-metiswise-python-package), [D6](#26-d6-interfaces-ready) | Readiness reported | The package entry point is identified. |
| [R_ARC_041](../Specification/METIS_AIT_Archive_Specification.md#r-arc-041) | Simulated raw ingestion, query and retrieval | [D4](#24-d4-test-for-consistency) | Limitations reported | Ingestion is reported except for LM_IMAGE_SKY_RAW and N_IMAGE_SKY_RAW. |
| [R_ARC_051](../Specification/METIS_AIT_Archive_Specification.md#r-arc-051) | Database initialization scripts | [D3](#23-d3-database-initialization-scripts) | Delivery described | dbtestsetup.py is linked at v0.0.6. |
| [R_ARC_052](../Specification/METIS_AIT_Archive_Specification.md#r-arc-052) | Development/test setup scripts | [D1](#21-d1-development-database), [D3](#23-d3-database-initialization-scripts) | Delivery described | Several setup approaches are described. |
| [R_ARC_053](../Specification/METIS_AIT_Archive_Specification.md#r-arc-053) | DRLD/Pipeline consistency tests | [D4](#24-d4-test-for-consistency) | Delivery described | Model generation and ingestion are described. |
| [R_ARC_054](../Specification/METIS_AIT_Archive_Specification.md#r-arc-054) | Leiden raw-ingestion script | [D5](#25-d5-initial-ingestion-script) | Delivery described | The ConanTheLibrarian source location is given. |
| [R_ARC_056](../Specification/METIS_AIT_Archive_Specification.md#r-arc-056) | Retain earlier delivery capabilities | Phase 1 scope | Not applicable in Phase 1 | Regression against earlier archive delivery phases starts in Phase 2. |
| [R_ARC_057](../Specification/METIS_AIT_Archive_Specification.md#r-arc-057) | Delivery verification report | [This matrix](#3-phase-1-requirements-matrix) | Delivery described | This report maps Phase 1 requirements to delivery descriptions and gaps. |
| [R_ARC_301](../Specification/METIS_AIT_Archive_Specification.md#r-arc-301) | Fallback for nonconforming simulations | [D4](#24-d4-test-for-consistency) | Limitations reported | The report attributes unsupported LM_IMAGE_SKY_RAW and N_IMAGE_SKY_RAW files to differing DPR keywords. |
| [R_ARC_304](../Specification/METIS_AIT_Archive_Specification.md#r-arc-304) | Fallback for restricted WISE distribution | [D2](#22-d2-metiswise-python-package) | Limitations reported | The required `commonwise` dependency is not yet open source but is already accessible without password. |

<!--
LocalWords:  AST SPE LIS 10s 60k
 -->
