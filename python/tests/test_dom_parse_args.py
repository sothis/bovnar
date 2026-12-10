# SPDX-License-Identifier: MIT
#
# Copyright (c) 2026 Janos Sonntag
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""DomDoc.parse and dom_parse share one argument check."""

import bovnar
import pytest
from bovnar.dom import DomDoc
from conftest import needs_lib


@needs_lib
class TestDomParseArguments:
    def test_str_is_accepted_by_both(self):
        assert DomDoc.parse(".x = 1;\n")["x"].as_i64() == 1
        assert bovnar.dom_parse(".x = 1;\n")["x"].as_i64() == 1

    def test_wrong_type_is_a_clean_typeerror(self):
        for fn in (DomDoc.parse, bovnar.dom_parse):
            for bad in (5, None, 1.5, [b".x = 1;"], object()):
                with pytest.raises(TypeError, match="expects bytes"):
                    fn(bad)  # pyright: ignore[reportArgumentType]
