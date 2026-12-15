"""
XLr
Author: David Owens
"""
from __future__ import annotations


__version__ = '2026.12.13'
__date__ = __version__


import sys


from pathlib import Path
from datetime import datetime as dt
from typing import Literal

import pandas as pd

import openpyxl
#from openpyxl.styles import PatternFill, Border, Side, Alignment, Font
#from openpyxl.utils.dataframe import dataframe_to_rows

from _xlrlib.core import StyledCell, Frame, Sheet, Book
from _xlrlib.styles import (
    COLORS, FONT_STYLES, HORIZ_ALIGNS, VERT_ALIGNS, BORDERS, NUM_FORMATS,
    color
)


# Module logging
import logging
_log = logging.getLogger(__name__)

# Custom errors
class XLrError(Exception):
    def __init__(self, msg):
        _log.error("XLr Error Encountered: " + msg)
        super().__init__('\n' + msg)



class XLr:
    """ User-friendly Excel workbook production and styling. """

    def __init__(self,
                 file_path: str | Path,
                 df: pd.DataFrame | list[pd.DataFrame] | None = None,
                 df_id: str | list[str] | None = None,
                 df_title: str | list[str] | None = None,
                 sheet_label: str | list[str] | None = None,
                 sheet_idx: int | list[int] | None = None,
                 sheet_order: int | list[int] | None = None,
                 sheet_offset: int | list[int] | None = None):
        """
        Create a new XLr object to produce an Excel workbook.

        Handles metadata management and assembly of final file.

        TODO: 
        - Methods for tracking sheets, dataframes, their total counts and max
         indices, and querying which DFs on a sheet or which sheet a DF is on.

        Parameters
        ----------
        file_path : str or Path
            The location of the output.
        """
        self.wkbk = Book(file_path)

        if self.df:
            pass

    @property
    def sheets(self):
        # TODO: Book as iterable of Sheet objects?
        return([s.label for s in self.wkbk])


    def add_df(self,
               df: pd.DataFrame | list[pd.DataFrame],
               df_id: str | list[str] | None = None,
               df_title: str | list[str] | None = None,
               sheet_label: str | list[str] | None = None,
               sheet_idx: int | list[int] | None = None,
               sheet_order: int | list[int] | None = None,
               sheet_offset: int | list[int] | None = None):
        """
        Docstring
        """
        pass

    def _add_df(self,
                df: pd.DataFrame,
                df_id: str | None = None,
                df_title: str | None = None,
                sheet_label: str | None = None,
                sheet_idx: int | None = None,
                sheet_order: int | None = None,
                sheet_offset: int | None = None):
        """
        Docstring
        """
        pass

    def add_sheet(self):
        """
        Add one or more sheets, with or without DFs
        """
        pass

    def _add_sheet(self):
        """
        Add a single sheet, with or without DFs
        """
        pass