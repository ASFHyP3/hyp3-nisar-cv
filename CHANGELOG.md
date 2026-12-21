# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.3]

### Changed
- Content tag of TIF files changed to create consistent download behavior across browsers.

## [0.3.2]

### Added
- STAC 'alternate' link to point to s3 location of STAC JSON

### Changed
- STAC 'self' link now points to object URL instead of S3 bucket


## [0.3.1]

### Added
- Dependabot updates for `conda` dependencies

### Changed
- Changed data type of n_valid and n_water arrays from `uint16` to `uint8` to reduce memory usage
- Increased fsspec cache `maxblocks` to eliminate duplicate block fetches when loading mask layer
- If multiple granules exist for an acquisition on the same date, only one will be used:
    - Prefer PR products over UR over OD
    - Then prefer the granule with the highest CRID
    - Then prefer the granule with the highest product counter
- An "input_granules" field listing the granules used in processing has been added to the STAC item

## [0.3.0]

### Changed
- Command line interface now expects a single combined stack_id parameter instead of separate relative orbit,
  orbit direction, and frame number parameters.
- Changed --bucket-prefix from 'test' to 'default'
    
## [0.2.1]

### Changed
- Changed names for STAC assets to human-readable shortnames.
- Granules are now streamed rather than being downloaded.
    
## [0.2.0]

### Changed
- Workflow now accepts a start and end time and NISAR orbit and frame information instead of a list of granules.

### Added
- A STAC JSON file containing links to the output files is now created and uploaded to the s3 bucket.
- Added unit tests to the workflow.
- Brotli vulnerability fix

### Fixed
- Crop area products are now correctly uploaded to s3 bucket.
   
## [0.1.0]

### Added
- Initial Release
- Implemented workflow for computing coefficient of variation and crop area from NISAR GCOV data.
