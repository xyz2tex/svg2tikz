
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

We use black_ and pylint_ to format and lint the code. GitHub actions are run on the
pull request to check that the code is valid. You can run them locally with::

    $ uv run black .
    $ uv run pylint --rcfile=pylintrc svg2tikz

To build the documentation::

    $ uv sync --group docs
    $ cd docs && uv run make html

.. _uv: https://docs.astral.sh/uv/
.. _PyGObject: https://pygobject.gnome.org/
.. _black: https://github.com/psf/black
.. _pylint: https://github.com/pylint-dev/pylint

Tests
=====
The tests of SVG2TikZ are written using the unittest_ package. You can run all the tests with::

    $ uv run python -m unittest

or a single file or test with, for example::

    $ uv run python -m unittest tests.test_svg2tikz
    $ uv run python -m unittest tests.test_svg2tikz.PaintingTest.test_inherited_fill

Packaging
=========
The metadata follows the standard ``[project]`` table of ``pyproject.toml`` and the
package is built with hatchling_, so ``python -m build`` (or ``uv build``) produces the
wheel and the source archive without any project-specific tool.

.. _hatchling: https://hatch.pypa.io/


.. _unittest: https://docs.python.org/3/library/unittest.html
