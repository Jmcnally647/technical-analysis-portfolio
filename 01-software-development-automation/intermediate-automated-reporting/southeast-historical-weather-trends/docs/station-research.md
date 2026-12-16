# NOAA Station Research and Selection

**Project:** Southeast Historical Weather Trends  
**Document Version:** 1.0  
**Document Status:** Research Complete — Stations Approved  
**Research Validation Period:** January 1, 2015 – December 31, 2024  
**Research Date:** December 12, 2026

---

## 1. Purpose

This document records the research, evaluation, validation, and selection of weather stations for the Southeast Historical Weather Trends application.

The application will retrieve historical weather observations from the National Oceanic and Atmospheric Administration (NOAA), using its Global Historical Climatology Network Daily (GHCN-Daily) dataset.

The selected stations represent eight locations across the southeastern United States. Station identification numbers will be maintained in application configuration to support consistent and reproducible reporting.

Research focused on confirming:

- Official station identification and geographic metadata.
- Historical availability of the three required weather measurements.
- Actual observation coverage over a common ten-year validation period.
- Availability and interpretation of measurement, quality, and source attributes.
- Suitability of the selected stations for the application's reporting requirements.

All eight candidate stations successfully passed the initial validation test and are approved for the application.

## 2. Data Source and Terminology

### 2.1 Primary Data Provider

The primary data provider is NOAA's National Centers for Environmental Information (NCEI).

The application will use the NCEI Access Data Service to retrieve daily observations associated with the GHCN-Daily dataset.

The tested service endpoint is:

`https://www.ncei.noaa.gov/access/services/data/v1`

The application will request the `daily-summaries` dataset using fixed GHCN-Daily station identifiers.

The NCEI Access Data Service supports data retrieval through a Representational State Transfer (REST) Application Programming Interface (API). Supported response formats include Comma-Separated Values (CSV) and JavaScript Object Notation (JSON).

The service supports metric or standard unit conversion where applicable. The research tests successfully retrieved data using the `units=metric` parameter without an API token.

**Important service distinction:** The NCEI Access Data Service is the endpoint used for this project. It is separate from the Climate Data Online (CDO) API, which has its own documentation and access model.

### 2.2 Required Weather Measurements

The application will retrieve three NOAA data elements.

| NOAA Element Code | Full Description | Measurement |
|---|---|---|
| TMAX | Maximum Temperature | Highest recorded daily temperature |
| TMIN | Minimum Temperature | Lowest recorded daily temperature |
| PRCP | Precipitation | Total daily precipitation |

These are official NOAA data element codes and will be retained in the application and reporting outputs.

The application will request metric units:

- Temperature: degrees Celsius (°C).
- Precipitation: millimeters (mm).

The raw GHCN-Daily dataset stores TMAX and TMIN in tenths of degrees Celsius and PRCP in tenths of millimeters. The Access Data Service performs supported unit conversion when the metric parameter is selected.

### 2.3 Station and Observation Metadata

NOAA provides two primary inventory resources:

**Station inventory (`ghcnd-stations.txt`)**

Contains station identification, name, latitude, longitude, elevation, and state information.

**Element inventory (`ghcnd-inventory.txt`)**

Contains station identification, geographic coordinates, measurement element, and the beginning and ending years of the element's reported period of record.

These resources are used to establish station identity and historical measurement availability.

An overall station period of record must not be interpreted as proof that every measurement is available throughout that entire period.

### 2.4 Observation Attributes

The application will request observation attributes using `includeAttributes=true`.

GHCN-Daily observations may include the following attributes:

| Attribute | Description | Purpose |
|---|---|---|
| Measurement flag (MFLAG) | Provides additional context about how a measurement was obtained or represented. | Identifies conditions such as trace precipitation. |
| Quality flag (QFLAG) | Indicates whether an observation failed a quality assurance check. | Supports data-quality evaluation. |
| Source flag (SFLAG) | Identifies the source of an observation. | Supports source traceability. |
| Observation time | Provides the reported observation time when available. | Retains additional timing context. |

The application must preserve these attributes where returned.

## 3. Candidate Locations

The initial research evaluated eight locations across Georgia, South Carolina, Florida, and North Carolina.

The candidate stations were selected based on their geographic relevance and potential availability of the required weather measurements.

| City | State | NOAA Station ID | Official Station Name | Selection Status |
|---|---|---|---|---|
| Augusta | Georgia | USW00003820 | AUGUSTA BUSH FIELD AIRPORT | Approved |
| Atlanta | Georgia | USW00013874 | ATLANTA HARTSFIELD JACKSON INTERNATIONAL AIRPORT | Approved |
| Savannah | Georgia | USW00003822 | SAVANNAH HILTON HEAD INTERNATIONAL AIRPORT | Approved |
| Charleston | South Carolina | USW00013880 | CHARLESTON INTL. AIRPORT | Approved |
| Columbia | South Carolina | USW00013883 | COLUMBIA METROPOLITAN AIRPORT | Approved |
| Jacksonville | Florida | USW00013889 | JACKSONVILLE INTERNATIONAL AIRPORT | Approved |
| Orlando | Florida | USW00012815 | ORLANDO INTERNATIONAL AIRPORT | Approved |
| Raleigh | North Carolina | USW00013722 | RALEIGH DURHAM INTERNATIONAL AIRPORT | Approved |

All eight stations returned observations for the required measurements during the validation period described in Section 5.

## 4. Station Research Methodology

Station research used NOAA's official GHCN-Daily station and element inventory resources, supplemented by NCEI station-detail records and live Access Data Service requests.

### 4.1 Station Metadata

Each candidate station was matched to its official station identifier and geographic metadata.

The following table records the selected station information.

| City | Station ID | Latitude | Longitude | Elevation (m) | Overall Record Start |
|---|---|---:|---:|---:|---|
| Augusta | USW00003820 | 33.36517 | -81.96353 | 40.9 | 1942-12-01 |
| Atlanta | USW00013874 | 33.62972 | -84.44224 | 308.2 | 1930-01-01 |
| Savannah | USW00003822 | 32.13133 | -81.20230 | 8.7 | 1948-01-01 |
| Charleston | USW00013880 | 32.89945 | -80.04070 | 11.8 | 1937-03-01 |
| Columbia | USW00013883 | 33.94225 | -81.11802 | 68.3 | 1942-04-24 |
| Jacksonville | USW00013889 | 30.49529 | -81.69374 | 7.2 | 1938-04-01 |
| Orlando | USW00012815 | 28.41822 | -81.32413 | 27.1 | 1952-05-16 |
| Raleigh | USW00013722 | 35.89227 | -78.78194 | 120.5 | 1944-05-18 |

Coordinates are expressed in decimal degrees. Elevations are expressed in meters.

The overall record start date represents the beginning of the station's reported GHCN-Daily period of record. It does not establish that TMAX, TMIN, and PRCP were all available beginning on that date.

### 4.2 Measurement Availability

The GHCN-Daily element inventory identifies the reported period of availability for each station and measurement.

Each candidate station was evaluated for:

- TMAX availability.
- TMIN availability.
- PRCP availability.
- Historical coverage.
- Actual returned observations during the validation period.

The element inventory is useful for identifying historical availability, but its reported beginning and ending years do not guarantee an observation for every individual day.

For that reason, a separate live data retrieval test was conducted for all eight stations.

### 4.3 Station Selection Criteria

Stations were evaluated using the following criteria:

1. Official NOAA station identification.
2. Geographic suitability for the intended city.
3. Availability of all three required measurements.
4. Historical coverage and continuity.
5. Suitability for daily, weekly, monthly, and annual reporting.
6. Availability of usable observations and quality attributes.
7. Reproducibility through a fixed station identifier.

Priority was given to stations with consistent historical coverage rather than proximity to a city center alone.

## 5. Candidate Station Evaluation and Live Validation

### 5.1 Validation Objective

A live retrieval test was conducted to confirm that each selected station could return the three required measurements over a common ten-year period.

The test also evaluated:

- Number of returned station-day records.
- Availability of each required measurement.
- Days with all three measurements present.
- Availability of observation attributes.
- Presence of nonblank quality flags.
- Presence of trace precipitation measurement flags.

### 5.2 Test Configuration

| Parameter | Test Configuration |
|---|---|
| Data provider | NOAA / NCEI |
| Retrieval service | NCEI Access Data Service |
| Dataset parameter | `daily-summaries` |
| Start date | 2015-01-01 |
| End date | 2024-12-31 |
| Reporting period | Ten calendar years |
| Station selection | One station per request |
| Data elements | TMAX, TMIN, PRCP |
| Units parameter | `metric` |
| Response format | `json` |
| Attributes | Enabled |
| Authentication | No API token required for tested requests |

The following request parameters were used:

```text
dataset=daily-summaries
startDate=2015-01-01
endDate=2024-12-31
dataTypes=TMAX,TMIN,PRCP
units=metric
format=json
includeAttributes=true
stations=<station_id>
```

The test period contains 3,653 calendar days, including leap days in 2016, 2020, and 2024.

Each station was queried independently using its fixed station identifier.

### 5.3 Measurement Coverage Results

All eight stations successfully returned 3,653 station-day records.

| City | Station ID | Returned Records | TMAX | TMIN | PRCP | Complete Days |
|---|---|---:|---:|---:|---:|---:|
| Augusta | USW00003820 | 3,653 | 3,649 | 3,648 | 3,652 | 3,647 |
| Atlanta | USW00013874 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| Savannah | USW00003822 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| Charleston | USW00013880 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| Columbia | USW00013883 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| Jacksonville | USW00013889 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| Orlando | USW00012815 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| Raleigh | USW00013722 | 3,653 | 3,653 | 3,653 | 3,653 | 3,653 |
| **Total** | | **29,224** | **29,220** | **29,219** | **29,223** | **29,218** |

**Results:**

- All eight stations returned the expected 3,653 station-day records.
- Seven stations returned all three required measurements for every day.
- Augusta had some missing measurements.
- Across all stations, 29,218 of 29,224 possible station-days contained all three measurements.
- Combined complete-day coverage was approximately 99.98%.

The six incomplete Augusta station-days represent days with at least one missing measurement. The individual measurement counts should not be added together to calculate the number of incomplete days because missing measurements can occur on the same date.

**Station evaluation decision:** All eight stations passed the initial ten-year measurement-coverage test.

### 5.4 Observation Attribute Results

A second validation test examined the attributes returned for the requested measurements.

All valid measurements examined included returned attribute information.

The test identified no nonblank quality flags across the eight stations during the validation period.

#### Quality Flags

The GHCN-Daily quality flag identifies whether an observation failed a quality assurance check.

A blank quality flag means the observation did not fail any recorded quality assurance check.

The test results were:

| Quality Flag Result | Finding |
|---|---|
| Blank quality flags | All valid measurements |
| Nonblank quality flags | None identified |
| Missing attribute fields for valid measurements | None identified in the test |

A blank quality flag does not guarantee that an observation is error-free. It indicates only that no applicable quality assurance failure was recorded.

#### Measurement Flags

The measurement flag provides additional context about an observation.

Maximum and minimum temperature observations had blank measurement flags throughout the test.

Precipitation observations included blank flags and the `T` measurement flag.

The `T` flag identifies trace precipitation. A trace amount is present but is smaller than the smallest measurable amount under the applicable reporting convention.

The trace flag must not be interpreted as an ordinary measured zero. The original numeric value and its measurement flag should be preserved separately.

Trace precipitation observations identified during testing:

| City | Trace Precipitation Observations |
|---|---:|
| Augusta | 377 |
| Atlanta | 410 |
| Savannah | 395 |
| Charleston | 481 |
| Columbia | 376 |
| Jacksonville | 397 |
| Orlando | 540 |
| Raleigh | 383 |
| **Total** | **3,359** |

The trace flag appeared in approximately 11.49% of the 29,223 valid precipitation observations examined.

This finding supports preserving measurement flags in the application output rather than treating every numeric precipitation value as an ordinary measured amount.

#### Source Flags

The source flag identifies the origin of an observation.

The test returned `W` in the source-flag position for the example observations examined.

According to the official GHCN-Daily documentation, source flag `W` identifies WBAN/ASOS Summary of the Day data from NCEI's Integrated Surface Database.

This must be distinguished from `W` in the measurement-flag position, where it has a different meaning.

The source flag is metadata for traceability. It is not a quality failure and should not be used as a reason to exclude an observation.

### 5.5 Data Quality and Processing Recommendations

The research supports the following initial application data-handling rules.

| Observation Condition | Recommended Application Behavior |
|---|---|
| Valid measurement with blank quality flag | Include in standard analysis. |
| Valid precipitation measurement with measurement flag `T` | Preserve numeric value and trace flag; identify it as trace precipitation. |
| Valid measurement with nonblank quality flag | Preserve original observation and flag; exclude from default analytical calculations and report a quality warning. |
| Missing measurement | Retain as missing; never substitute zero. |
| Missing or unavailable attributes | Preserve the observation, identify unavailable metadata, and report the condition. |
| Source flag present | Preserve the source flag for traceability; do not treat it as a quality failure. |

The original returned values and attributes should remain available in the detailed observation output.

Analytical summaries should apply the documented inclusion rules consistently.

Trace precipitation should remain identifiable in the output. The application should not invent a numeric trace amount or silently convert it into a measured zero.

### 5.6 Station Approval Decision

All eight candidate stations passed the initial ten-year live retrieval test.

The stations are approved for inclusion in the application's fixed station registry.

| City | NOAA Station ID | Required Measurements | 2015–2024 Validation | Decision |
|---|---|---|---|---|
| Augusta | USW00003820 | TMAX, TMIN, PRCP | Passed; minor missing observations | Approved |
| Atlanta | USW00013874 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |
| Savannah | USW00003822 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |
| Charleston | USW00013880 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |
| Columbia | USW00013883 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |
| Jacksonville | USW00013889 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |
| Orlando | USW00012815 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |
| Raleigh | USW00013722 | TMAX, TMIN, PRCP | Passed; complete test coverage | Approved |

Station identifiers will be maintained in a dedicated configuration file rather than embedded directly in application source code.

The application will use these approved identifiers to ensure that reports consistently reference the same stations.

Station approval does not guarantee complete coverage for every historical date range. The application must evaluate the actual observations returned for each user request and communicate missing data or quality warnings.

## 6. Approved Station Registry

The following stations are approved for application configuration.

| City | State | NOAA Station ID | Official Station Name |
|---|---|---|---|
| Augusta | GA | USW00003820 | AUGUSTA BUSH FIELD AIRPORT |
| Atlanta | GA | USW00013874 | ATLANTA HARTSFIELD JACKSON INTERNATIONAL AIRPORT |
| Savannah | GA | USW00003822 | SAVANNAH HILTON HEAD INTERNATIONAL AIRPORT |
| Charleston | SC | USW00013880 | CHARLESTON INTL. AIRPORT |
| Columbia | SC | USW00013883 | COLUMBIA METROPOLITAN AIRPORT |
| Jacksonville | FL | USW00013889 | JACKSONVILLE INTERNATIONAL AIRPORT |
| Orlando | FL | USW00012815 | ORLANDO INTERNATIONAL AIRPORT |
| Raleigh | NC | USW00013722 | RALEIGH DURHAM INTERNATIONAL AIRPORT |

**Registry management requirements:**

- Station identifiers must be stored in application configuration.
- The application must not dynamically substitute a different station when a selected station has missing observations.
- Station identity should be validated during application startup.
- Any change to an approved station identifier must be documented.
- The application must report the station name and identifier in generated workbooks.

## 7. Research Sources

The following official NOAA/NCEI resources support station selection, data retrieval, and interpretation.

### 7.1 Dataset and Station Metadata

1. **GHCN-Daily Product Overview**

   Dataset description, available measurements, station metadata, quality control, and access methods.

   https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily

2. **GHCN-Daily Station Inventory**

   Official station identification numbers, geographic coordinates, elevation, state, and station names.

   https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt

3. **GHCN-Daily Element Inventory**

   Station-level measurement availability and historical coverage.

   https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-inventory.txt

4. **GHCN-Daily Documentation and Readme**

   Data formats, measurement definitions, measurement flags, quality flags, source flags, and station inventory definitions.

   https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt

### 7.2 Data Retrieval

5. **NCEI Access Data Service Documentation**

   Request endpoint, dataset selection, station identifiers, date parameters, response formats, attributes, and unit conversion.

   https://www.ncei.noaa.gov/access/search/documentation/data-service/

6. **NCEI Access Data Service API User Documentation**

   Additional request examples and supported service parameters.

   https://www.ncei.noaa.gov/support/access-data-service-api-user-documentation

### 7.3 Station Detail Records

The following station-detail pages provide the geographic and period-of-record metadata recorded in Section 4.1.

7. Augusta — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00003820/detail

8. Atlanta — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00013874/detail

9. Savannah — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00003822/detail

10. Charleston — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00013880/detail

11. Columbia — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00013883/detail

12. Jacksonville — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00013889/detail

13. Orlando — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00012815/detail

14. Raleigh — https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND%3AUSW00013722/detail

**Research access date:** December 12, 2026.

## 8. Research Notes and Limitations

The following considerations will guide application development and future validation.

- GHCN-Daily integrates observations from multiple data sources and subjects the data to quality assurance procedures.
- Station metadata describes the identified station and its reported geographic location.
- Individual measurement coverage may differ from the overall station period of record.
- A reported period of record does not guarantee a complete daily observation history.
- Missing observations must be identified and handled explicitly.
- Measurement, quality, and source flags provide different types of information and must not be treated as interchangeable.
- Trace precipitation must remain distinguishable from ordinary measured precipitation.
- A blank quality flag indicates that no quality assurance check failure was recorded; it does not guarantee perfect data.
- GHCN-Daily is periodically updated and reconstructed. Historical values and flags may change as source data are revised.
- Station identifiers must remain fixed once approved unless a documented configuration change is authorized.
- Historical coverage and measurement availability must be evaluated against actual observations during each application run.

### 8.1 Retrieval Service Limitations Requiring Further Testing

The initial tests established that the public NCEI Access Data Service can retrieve the required observations without an API token.

However, the research has not established a universal maximum request duration, response size, or record count for the service.

Implementation testing must evaluate:

- Longer historical requests.
- Large response handling and retrieval performance.
- Empty responses and dates outside a station's record.
- Missing observations within otherwise valid date ranges.
- Service errors, timeouts, and transient connectivity failures.
- Retry behavior and clear reporting of retrieval failures.
- Consistency of returned values, units, and attributes across different date ranges.

The application should not impose an arbitrary ten-year historical limit solely because the initial validation used a ten-year period.

Requests should be handled safely and efficiently, with additional safeguards introduced only when supported by testing or documented service constraints.

## 9. Research Completion Criteria

Station research is considered complete because:

- All eight candidate locations have been evaluated.
- Official station identification numbers have been verified.
- Station names and geographic metadata have been documented.
- Historical station periods of record have been recorded.
- Availability of all three required measurements has been confirmed through live retrieval.
- A common ten-year validation period has been tested across all eight stations.
- Missing measurement observations have been identified and quantified.
- Measurement, quality, and source attributes have been examined.
- Data-handling recommendations have been established.
- All eight stations have been approved.
- The approved station registry is ready for application configuration.
- Official research sources have been documented.

**Document Status:** Research complete — eight stations approved.

**Next Milestone:** Finalize the data dictionary and technical design, including observation normalization, unit handling, quality rules, missing-data behavior, and reporting calculations.

---

**End of Document** 