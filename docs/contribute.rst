
How to contribute
*****************

First of all thanks for your interest in contributing in this project.

Tools
=====
The project is managed with uv_. Once uv is installed, the following command creates
a virtual environment with SVG2TikZ and the development tools::

    $ uv sync

Building SVG2TikZ needs the system libraries used by PyGObject_ (a dependency of inkex).
On Debian or Ubuntu::

    $ sudo apt install libcairo2-dev pkg-config libgirepository-2.0-dev

We use Ruff_ to format and lint the code; its configuration is in ``pyproject.toml``.
GitHub actions are run on the pull request to check that the code is valid. You can run
the same checks locally with::

    $ uv run ruff format .
    $ uv run ruff check .

``ruff check --fix`` corrects the issues that can be fixed automatically. To silence a
rule on one line, add ``# noqa: <code>`` with the code Ruff reports, e.g.
``# noqa: PLR0912``.

To build the documentation::

    $ uv sync --group docs
    $ cd docs && uv run make html

.. _uv: https://docs.astral.sh/uv/
.. _PyGObject: https://pygobject.gnome.org/
.. _Ruff: https://docs.astral.sh/ruff/

Tests
=====
The tests of SVG2TikZ are written using the unittest_ package. You can run all the tests with::

    $ uv run python -m unittest

To run a single file or test, use pytest (``tests/conftest.py`` keeps the test names out
of the arguments that inkex parses), for example::

    $ uv run pytest tests/test_svg2tikz.py
    $ uv run pytest tests/test_svg2tikz.py::PaintingTest::test_inherited_fill

Packaging
=========
The metadata follows the standard ``[project]`` table of ``pyproject.toml`` and the
package is built with hatchling_, so ``python -m build`` (or ``uv build``) produces the
wheel and the source archive without any project-specific tool.

.. _hatchling: https://hatch.pypa.io/


.. _unittest: https://docs.python.org/3/library/unittest.html
