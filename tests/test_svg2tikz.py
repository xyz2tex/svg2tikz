# -*- coding: utf-8 -*-
"""Test top level functions of svg2tikz"""

import codecs
import unittest
import warnings

import sys
import os
from io import StringIO
from unittest import mock

# Use local svg2tikz version
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)) + "/../")

from svg2tikz import convert_file, convert_svg
from tests.common import (
    SVG_2_PATH,
    SVG_2_RECT,
    SVG_3_RECT,
    SVG_ARROW,
    SVG_TEXT_BLUE,
    SVG_DEFS,
    SVG_PAINT,
    SVG_NO_HEIGHT,
)


class InterfaceTest(unittest.TestCase):
    """Class test for all the interfaces"""

    def test_basicsvg(self):
        """Test converting simple svg"""
        code = convert_file(StringIO(SVG_2_RECT))
        assert "rect" in code

    def test_basic_codeonly(self):
        """Test converting basic svg with codeonly"""
        code = convert_file(StringIO(SVG_2_RECT), codeoutput="codeonly")
        assert "documentclass" not in code
        assert r"\begin{tikzpicture}" not in code

    def test_basic_figonly(self):
        """Test converting basic svg with figonly"""
        code = convert_file(StringIO(SVG_2_RECT), codeoutput="figonly")
        assert "documentclass" not in code
        assert r"\begin{tikzpicture}" in code

    def test_no_ids(self):
        """Test converting basic svg 2"""
        code = convert_file(StringIO(SVG_3_RECT), ids=[], verbose=True)
        assert "rect1" in code
        assert "rect2" in code

    def test_select_id_rect1(self):
        """Test converting basic svg 2 with selection"""
        code = convert_file(StringIO(SVG_3_RECT), ids=["rect1"], verbose=True)
        assert "rect1" in code
        assert "rect2" not in code

    def test_select_id_rect1and3(self):
        """Test converting basic svg 2 with multiple selection"""
        code = convert_file(StringIO(SVG_3_RECT), ids=["rect1", "rect3"], verbose=True)
        assert "rect1" in code
        assert "rect2" not in code
        assert "rect3" in code


class PaintingTest(unittest.TestCase):
    """Test class to test painting"""

    def test_solid_swatch_with_default_gradient_coordinates(self):
        """An Inkscape solid swatch works as both fill and stroke."""
        svg = """<svg xmlns="http://www.w3.org/2000/svg"
                       xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"
                       xmlns:xlink="http://www.w3.org/1999/xlink"
                       width="100" height="100" viewBox="0 0 100 100">
          <defs>
            <linearGradient id="swatch" inkscape:swatch="solid">
              <stop offset="0" style="stop-color:#123456"/>
            </linearGradient>
            <linearGradient id="paint" xlink:href="#swatch"/>
          </defs>
          <rect x="10" y="10" width="50" height="50"
                style="fill:url(#paint);stroke:url(#paint)"/>
        </svg>"""
        code = convert_file(StringIO(svg))
        self.assertIn(r"\definecolor{c123456}{RGB}{18,52,86}", code)
        self.assertIn("draw=c123456,fill=c123456", code)
        self.assertNotIn("shading angle=", code)

    def test_linear_gradient_coordinates(self):
        """Percentages, default values and stop-color attributes are read."""
        # The viewBox is 200x100, so a user space diagonal is not at 45 degrees
        for coordinates, angle in (
            ("", 90.0),
            ('x1="0%" y1="0%" x2="100%" y2="0%"', 90.0),
            ('x1="0%" y1="0%" x2="0%" y2="100%"', 180.0),
            ('x1="0" y1="0" x2="1" y2="100%"', 135.0),
            (
                'gradientUnits="userSpaceOnUse" x1="0%" y1="0%" x2="100%" y2="100%"',
                116.5651,
            ),
        ):
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
                           width="200" height="100" viewBox="0 0 200 100">
              <defs>
                <linearGradient id="paint" {coordinates}>
                  <stop offset="0%" stop-color="red"/>
                  <stop offset="100%" style="stop-color:blue"/>
                </linearGradient>
              </defs>
              <rect x="10" y="10" width="50" height="50" fill="url(#paint)"/>
            </svg>"""
            with self.subTest(coordinates=coordinates):
                code = convert_file(StringIO(svg))
                self.assertIn(
                    f"left color=red,right color=blue,shading angle={angle}]", code
                )

    def test_inherited_fill(self):
        """Testing the inherited painting"""
        code = convert_file(StringIO(SVG_PAINT))
        self.assertTrue("fill=red" in code)


class TestTextMode(unittest.TestCase):
    """Class to test the texmode"""

    def test_escape(self):
        """Test the escape mode"""
        code = convert_file(StringIO(SVG_TEXT_BLUE), codeoutput="codeonly")
        self.assertTrue(r"a\%b" in code)
        code = convert_file(
            StringIO(SVG_TEXT_BLUE), codeoutput="codeonly", texmode="escape"
        )
        self.assertTrue(r"a\%b" in code)

    def test_raw(self):
        """Test the raw mode"""
        code = convert_file(
            StringIO(SVG_TEXT_BLUE), codeoutput="codeonly", texmode="raw"
        )
        self.assertTrue(r"a%b" in code)

    def test_math(self):
        """Test the math mode"""
        code = convert_file(
            StringIO(SVG_TEXT_BLUE), codeoutput="codeonly", texmode="math"
        )
        self.assertTrue(r"\(a%b\)" in code)

    def test_bad_textmode_option(self):
        """Test texmode option to attribute without texmode--attribute set"""
        code = convert_file(
            StringIO(SVG_TEXT_BLUE), texmode="attribute", texmode_attribute=None
        )
        self.assertEqual(code, "")


class DifformSVGTest(unittest.TestCase):
    """Test class for limit case of SVG"""

    def test_no_svgheight_error(self):
        """Test with no height in the viewbox"""
        code = convert_file(StringIO(SVG_NO_HEIGHT))
        self.assertTrue("rectangle" in code)


class DefsTest(unittest.TestCase):
    """Test class for def property of SVG"""

    def test_no_used_defs(self):
        """Test when defs are not used"""
        code = convert_file(StringIO(SVG_DEFS))
        self.assertTrue("circle" not in code)


class MarkersTest(unittest.TestCase):
    """Test class for marker option"""

    def test_marker_options_ignore(self):
        """Test ignore option with marking"""
        code = convert_file(
            StringIO(SVG_ARROW), markings="ignore", codeoutput="codeonly"
        )
        self.assertTrue(">" not in code)

    def test_marker_options_arrows(self):
        """Test arrows option with marking"""
        code = convert_file(
            StringIO(SVG_ARROW), markings="arrows", arrow=">", codeoutput="codeonly"
        )
        self.assertTrue("->" in code, f'code="{code}"')


class SVGPathTest(unittest.TestCase):
    """Test class for SVG path mode"""

    def test_svg_path_mode(self):
        """Test when SVG path mode is used"""
        code = convert_file(StringIO(SVG_2_PATH), svg_paths=True)
        self.assertTrue("svg" in code)


class CommandlineModule(unittest.TestCase):
    """Test convert_svg and convert_file output to string, stream, and file."""

    def test_convert_svg_output_str(self):
        """Test convert_svg returns the expected TikZ string."""

        code = convert_svg(
            SVG_ARROW, returnstring=True, codeoutput="codeonly", indent=False
        )
        truecode = r"""\path[draw=black,line width=0.254cm,->] (2.54, 3.175) -- (5.08, 3.175) -- (6.35, 1.905);



"""
        self.assertEqual(truecode, code)

    def test_convert_svg_output_stream(self):
        """Test convert_svg writes the expected TikZ code to a stream."""

        output_stream = StringIO()
        convert_svg(
            SVG_ARROW,
            no_output=False,
            returnstring=False,
            codeoutput="codeonly",
            indent=False,
            output=output_stream,
        )

        truecode = r"""\path[draw=black,line width=0.254cm,->] (2.54, 3.175) -- (5.08, 3.175) -- (6.35, 1.905);



"""
        self.assertEqual(truecode, output_stream.getvalue())
        output_stream.close()

    def test_convert_svg_output_file(self):
        """Test convert_svg writes the expected TikZ code to a file."""

        filename = "tests/testdest/convert_svg_output_file"
        convert_svg(
            SVG_ARROW,
            no_output=False,
            returnstring=False,
            codeoutput="codeonly",
            indent=False,
            output=filename,
        )

        truecode = r"""\path[draw=black,line width=0.254cm,->] (2.54, 3.175) -- (5.08, 3.175) -- (6.35, 1.905);



"""
        with open(filename, "r", encoding="utf8") as f:
            self.assertEqual(truecode, f.read())
        os.remove(filename)

    def test_convert_svg_output_file_no_codecs_open(self):
        """Test writing to a file does not use codecs.open (deprecated in Python 3.14)."""

        real_codecs_open = codecs.open

        def deprecated_codecs_open(*args, **kwargs):
            # Python 3.14 emits this warning; emulate it on older versions
            warnings.warn(
                "codecs.open() is deprecated. Use open() instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return real_codecs_open(*args, **kwargs)

        filename = "tests/testdest/convert_svg_output_file_no_codecs_open"
        with mock.patch("codecs.open", deprecated_codecs_open):
            with warnings.catch_warnings():
                warnings.simplefilter("error", DeprecationWarning)
                convert_svg(
                    SVG_ARROW,
                    no_output=False,
                    returnstring=False,
                    codeoutput="codeonly",
                    indent=False,
                    output=filename,
                )

        # Same bytes as before: UTF-8, no newline translation
        with open(filename, "rb") as f:
            content = f.read()
        os.remove(filename)
        self.assertNotIn(b"\r\n", content)
        self.assertTrue(content.startswith(rb"\path[draw=black"))

    def test_convert_file_output_str(self):
        """Test convert_file returns the expected TikZ string."""

        code = convert_file(
            StringIO(SVG_ARROW), returnstring=True, codeoutput="codeonly", indent=False
        )
        truecode = r"""\path[draw=black,line width=0.254cm,->] (2.54, 3.175) -- (5.08, 3.175) -- (6.35, 1.905);



"""
        self.assertEqual(truecode, code)

    def test_convert_file_output_stream(self):
        """Test convert_file writes the expected TikZ code to a stream."""

        output_stream = StringIO()
        convert_file(
            StringIO(SVG_ARROW),
            no_output=False,
            returnstring=False,
            codeoutput="codeonly",
            indent=False,
            output=output_stream,
        )

        truecode = r"""\path[draw=black,line width=0.254cm,->] (2.54, 3.175) -- (5.08, 3.175) -- (6.35, 1.905);



"""
        self.assertEqual(truecode, output_stream.getvalue())
        output_stream.close()

    def test_convert_file_output_file(self):
        """Test convert_file writes the expected TikZ code to a file."""

        filename = "tests/testdest/convert_svg_output_file"
        convert_file(
            StringIO(SVG_ARROW),
            no_output=False,
            returnstring=False,
            codeoutput="codeonly",
            indent=False,
            output=filename,
        )

        truecode = r"""\path[draw=black,line width=0.254cm,->] (2.54, 3.175) -- (5.08, 3.175) -- (6.35, 1.905);



"""
        with open(filename, "r", encoding="utf8") as f:
            self.assertEqual(truecode, f.read())
        os.remove(filename)
