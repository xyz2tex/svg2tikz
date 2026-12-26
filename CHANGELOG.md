# Changelog

## [Unreleased]

### Fixed
- Linear gradients: percentage or missing coordinates (`x1`, `y1`, `x2`, `y2`) no longer raise `ValueError`, and `stop-color` attributes are used instead of exporting black

## v3.4.0 - 15/12/2026

### Added
- Installation guide section on `PyGObject` build failures and how to install without it (#266)
- `tests/testcases.toml` as single source of truth for end-to-end test cases (options, dependencies)
- `scripts/generate_tex.py` to regenerate expected `.tex` golden files (`--dry-run`, `--category`, per-ID)
- `tests/conftest.py` with autouse fixture isolating `sys.argv` from pytest flags (fixes ~30 broken tests)
- `tests/fixtures/` for SVG files used as unit test fixtures
- `tests/testdest/.gitignore` to stop tracking test scratch files
- `transform_composed` test cases (rotate, scale, nested groups) in both y-axis modes and with a global scale of 2

### Changed
- `inkex` upper bound (`<1.5`) removed, now that the colour export works with the next inkex release
- Ruff replaces Black and pylint for formatting and linting (configuration in `pyproject.toml`, `pylintrc` removed); one `lint.yml` workflow replaces `black.yml` and `pylint.yml` and checks the whole project
- Project managed with uv instead of Poetry: metadata in the standard `[project]` table, dev and docs tools in `[dependency-groups]`, `uv.lock` replaces `poetry.lock`
- Package built with hatchling instead of poetry-core, so packagers only need `python -m build`
- Dependency constraints relaxed for distribution packagers: `inkex>=1.4.1,<1.5`, `lxml>=5.1.1`; `pygobject` is no longer a direct dependency (it comes from inkex) and its `<=3.50.0` cap is removed
- `tests/testfiles/` reorganised into `shapes/`, `paths/`, `text/`, `transforms/`, `groups/`, `misc/`
- `test_complete_files.py` replaced by `test_generated_cases.py` (TOML-driven, dependency ordering, unified diffs)
- `test_calc_arc` uses `self.subTest()` to report each arc configuration individually
- `test_handle_markers` zip truncation fixed: tested nodes now listed explicitly

### Fixed
- Render one-stop linear gradients (including Inkscape solid swatches) as solid paint without requiring gradient coordinates (#269)
- Colours: compatibility with the next inkex release, whose `to_rgb()`/`to_named()` keep the alpha and returned `rgba(...)`, an invalid TikZ colour (e.g. `draw=rgba(0, 0, 0, 100%)` instead of `draw=black`)
- Docs: run a single test with pytest; `python -m unittest <test name>` fails because inkex parses the test name as an argument
- Prefer the native clipboard helper on Wayland and use the clipboard selection with `xsel` (#271).
- File-output tests in `CommandlineModule` now delete their output file after asserting
- Transforms: with the Inkscape origin option (`--noreversey`), `rotate()` turned the wrong way on paths and groups
- Transforms: with a global scale other than 1, `translate()` and `matrix()` offsets were scaled twice
- Transforms: wrong offset for `scale()` without the Inkscape origin option (used `d·H` instead of `(1 - d)·H`)
- Transforms: matrix and scale coefficients keep at least 4 decimals, whatever `--round-number` is (rounding them to 1 decimal moved rotated objects by several mm)
- Text: with the Inkscape origin option, text was mirrored above the drawing (y flipped twice)
- Text: the rotation, scale or skew of a text transform was not applied to its position
- Writing the output to a file no longer uses `codecs.open()`, which is deprecated in Python 3.14 (#270)
- CI: update CI

### Security

## v3.3.6 - 15/06/2026

### Added
### Changed
### Deprecated
### Removed
### Fixed
- Relax constrain to the version of "pygobject"
### Security

## v3.3.5 - 14/06/2026

### Added
- Adding support for linear gradient
### Changed
- Upgrade version of doc packages
### Deprecated
### Removed
### Fixed
- Fix issue with invalid escape sequence
### Security

## v3.3.4 - 29/11/2025

### Added
- Option to use svg.path instead of converting to pgf's standard path operations for paths.
- Option to export subscript to latex code
### Fixed
- Docs from code was not genenerated correctly

## v3.3.3 - 13/10/2025

### Fixed
- Fix rounding errors of angles

## v3.3.2 - 30/05/2025

### Added
- Extended exporting to clipboard functionality to support wayland
### Changed
### Deprecated
### Removed
### Fixed
- S command were not correctly handled in the path if the previous command were not an S or a C
### Security

## v3.3.1 - 24/05/2025

### Added
- Adding troubleshooting section in the README
### Changed
### Deprecated
### Removed
### Fixed
- Deploy on the github pages
- Update lxml version to work with python 3.13
- A rectangle with two corner radius will use the smallest one
### Security

## v3.3.0 - 12/01/2025

### Added
### Changed
### Deprecated
### Removed
### Fixed
- Fix `get-shape-inside-function` with new inkex
### Security

## v3.2.1 - 24/09/2024

### Added
- Adding support for the S command letter in svg

## v3.2.0 - 30/08/2024

### Added
- Adding info about the dependencies and how to contribute in the README
- Adding test for the arc direction
### Fixed
- Fixing the latex build of the docs
- Fixing some arc were not rendered correctly by tikz

## v3.1.0 - 19/05/2024

### Added
- Adding option to specify texmode via a SVG attribute (see --texmode)
- Adding tests to improve the coverage of the code
### Changed
### Deprecated
### Removed
### Fixed
- Fixed string encoding exception when using stdout as output
- Fixing multiple bugs along the code related to the news tests to improve the coverage
- Fixing typo in github action for pylint and tests
### Security

## v3.0.1 - 14/01/2024

### Added
- Version is now displayed in the inkscape extension
### Changed
### Deprecated
### Removed
### Fixed
- Fix bug with arc where angles values were not replaced
- Fix trailing slash on shebang
### Security

## v3.0.0 - 12/12/2023

### Added
- Adding support for text-anchor
- Rounding of all values + options to change the number of after decimal
- News tests for complete files
- Cleaning of the comments
- Basic colors are not redefined anymore
- Adding logo for SVG2TikZ
- Adding theme for doc of SVG2TikZ
- Adding autodoc
- Adding basic switch tag handle
- Adding failsafe for non defined sys.stdout.buffer
- Adding list of tikz color
- Adding dev dependencies group in the pyproject.toml
- Adding autodoc to generate code doc
- Adding example section in the doc
- Adding scaling on nodes
### Changed
- Using style from new inkex
- Using path from new inkex
- Using transform from new inkex
- Using colors from new inkex
- Using Vector2d from inkex instead of Point DataClass
- Removing input-options and using unit from viewbox
- Correcting license in the pyproject
- Unify conversion of coordinate: (x, y)
- Convert_file and convert_svg functions are now directly accessible from root
- Try excepting non existing tags in a svg
- Changing the select file option in tikz effect to new file
### Deprecated
- Gradient are commented for the time being
### Removed
- GraphicState class
- ’nsplit’, ’chunks’, ’\_ns’, ’filter\_tag’, ’open\_anything’ functions
- License in the main file
### Fixed
- Transform working with --noreversey
- Fixing the installation of svg2tikz as command line tool
- Wrapping line now respect newline
- Fixing error on treating polylines and polygones
- Verbose option to add name of shapes and layers
- Converting line tag
- Transformation matrix for nodes
### Security

## v2.1.0 - 2023/06/28

### Added
### Changed
- Update version and authors to the doc
### Deprecated
### Removed
### Fixed
- Removing misplaced <br/> leading to warning from inkscape
- Typo in tag leading to mismtach and error from inkscape
- No rounded corners by default
- Correct unit of round corners
### Security

## v2.0.0 - 2023/05/04

### Added
- Tests for all functions and class
- Tests for complete svg document
- Github action for running test on PR
- `Kjell Magne Fauske` to authors in `pyproject.toml`
- Maintainer field in `pyproject.toml`
- Linting with pylint + github action
- Formatting with black + github action
- Doc about contributing
- Template for issues
- Template for pull request

### Changed
- Moving the changelog from `README.md` to `CHANGELOG.md`
- Updating python package info
- Updating current Docs about module
- Running GH action for linting and test only when python files are modified
- Rework of the .inx files

### Fixed
- Fixing calc_arc function
- Fixing noreversy option
- Fixing error on path punch variable
- Fixing path selection for inkscape > 1.0.0

### Removed
- to/tikzoutput option as the output option already exist

## V1.2.0
- Adding option to set document unit `input-unit` and the output unit `output-unit`
- Now the tikz output used the unit define by `output-unit`
- Now the default behaviour will read the height of the svg and use the bottom left corner as reference
- This option can be disabled with --noreversey


## V1.1.1
- Supporting svg encoded in utf-8
- Simple `Symbol` handling
- Simple Arrow handling

## V1.1
- Publishing the package to Pypi
- Publishing the document to ReadTheDocs
- Fixing the translate error from matrix

## V1.0
- Now images can also be exported to tikz
- Added a variable `/def /globalscale` to the output tikz document (standalone and tikz figure)
- `/globalscale` when changed will scale the tikzfigure by transforming the vector coordinates.
- `/globalscale` when changed will scale the tikzfigure by scaling the embedded images
- The path element was not exported in correct coordinates. This is fixed
- Added an entry to specify the path to be removed from absolute paths in the images. This is useful to work in a latex project directly
