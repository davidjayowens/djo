"""
XLr
Author: David Owens
"""
from __future__ import annotations


__version__ = '2026.12.13'
__date__ = __version__


from pathlib import Path
from datetime import datetime as dt
from typing import Literal

import pandas as pd

from _xlrlib.core import StyledCell, Frame, Sheet, Book
from _xlrlib.styles import (
    COLORS, FONT_STYLES, HORIZ_ALIGNS, VERT_ALIGNS, BORDERS, NUM_FORMATS,
    color
)

