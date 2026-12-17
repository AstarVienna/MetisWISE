![METIS](assets/metis-logo.png)

# METIS AIT Archive Delivery Report Phase 1

| Document field | Value |
| --- | --- |
| Document number | ENT-TT-MTS-DLV-001 |
| Issue | 0.1 |
| Issue date | 2026-12-16 |
| Work package | 2.5.2 |

## Signature and approval

| Role | Name | Date / approval record | Signature |
| --- | --- | --- | --- |
| Prepared | H. Buddelmeijer | 2026-12-16 | |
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

## 1 METIS AIT Archive Delivery Report Phase 1

This report describes the delivery corresponding to the [Statement of Work (SOW), TT-MTS-SOW-001](#11-reference-documents), and the [Project Order (PO), PO-TT-Entropynaut-261215-14](#11-reference-documents). Both documents are version 1, dated 2026/12/14.

### 1.1 Reference documents

| Citation key | Document / source | Document number / issue | Location / availability |
| --- | --- | --- | --- |
| SOW | Statement of Work | TT-MTS-SOW-001, version 1, 2026/12/14 | |
| PO | Project Order | PO-TT-Entropynaut-261215-14, version 1, 2026/12/14 | |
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

### 2.2 D2 MetisWISE Python package

This delivery corresponds to version 0.0.6 of the MetisWISE Python package.
The MetisWISE Python package can be found as

- Wheels package on https://pip.entropynaut.com/packages/metiswise/metiswise-0.0.6-py3-none-any.whl.
- Source package on https://pip.entropynaut.com/packages/metiswise/metiswise-0.0.6.tar.gz.
- Source repository on https://github.com/AstarVienna/MetisWISE/tree/v0.0.6.

For the installation instructions, see the package [README.md](https://github.com/AstarVienna/MetisWISE/tree/v0.0.6).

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

<!--
LocalWords:  AST SPE LIS 10s 60k
 -->
