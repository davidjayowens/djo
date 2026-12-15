from typing import Literal
from pathlib import Path
import warnings

import re
import pandas as pd

from openpyxl.styles import PatternFill, Border, Side, Alignment, Font
from openpyxl.utils.dataframe import dataframe_to_rows

from .styles import (
    COLORS, FONT_STYLES, HORIZ_ALIGNS, VERT_ALIGNS, BORDERS, NUM_FORMATS,
    color
)

### >> Classes

### Cells
class StyledCell:
    """ Holds individual cell properties/styles. """
    def __init__(self):
        pass


### DataFrames
class Frame:
    """ Holds pandas DataFrame object. """
    def __init__(self,
                 data: pd.DataFrame,
                 id: str | None = None,
                 title: str | None = None,
                 offset: int = 2):
        """ 
        Docstring 
        """
        pass


### Sheets
class Sheet:
    """ 
    Holds one or more Frame objects, 
    with properties/styles of the worksheet.
    """
    ## Special methods
    def __init__(self,
                 label: str | None = None,
                 tab_color: str | None = None,
                 df: pd.DataFrame | list[pd.DataFrame] | None = None,
                 df_idx: int | list[int] | None = None,
                 df_id: str | list[str] | None = None,
                 df_title: str | list[str] | None = None,
                 df_offset: int | list[int] | None = None):
        """ 
        Docstring
        """
        self.label = label
        self.tab_color = tab_color

        self.dfdata = {}    # Like: {df_idx: Frame, ...}
        if df:
            self.add_df(df, df_idx, df_id, df_title, df_offset)

    def __repr__(self):
        # Object representation
        return(f"Sheet(label={self.label}, tab_color={self.tab_color})")

    def __str__(self):
        # print()-friendly version of __repr__
        return("Book\n=========\n"
                f"file_path = {self.file_path}")

    def __iter__(self):
        # When iterating over Sheet instance, return Frames in sort order
        return(self.dfs)


    ## Sheet attributes
    @property
    def label(self):
        return(self._lbl)
    @label.setter
    def label(self, val):
        if not val: # None / empty string / other missingness
            self._lbl = None

        else:
            _val = str(val).strip()

            # Excel sheet label naming rules
            if len(_val) > 31:
                raise ValueError(f"Invalid sheet label '{_val}'. "
                                  "Label exceeds max character limit of 31.")
            elif _val.lower == 'history':
                raise ValueError(f"Invalid sheet label '{_val}'. "
                                  "Label cannot be like 'history' (case-insensitive).")
            elif not re.match(r"^[a-zA-Z0-9`~!@#$%^&()-_+=,.;<>{}| ]+$", _val):
                raise ValueError(f"Invalid sheet label '{_val}'. "
                                  "Label contains one or more invalid characters.")

            self._lbl = _val

    @property
    def tab_color(self):
        return(self._tab_color)
    @tab_color.setter
    def tab_color(self, val):
        if not color(val):
            warnings.warn(f"Invalid color value '{val}'. "
                            'Tab color not set - use update_sheet() to update tab_color.')
        else:
            self._tab_color = color(val)


    ## Frame attributes
    @property
    def df_idxs(self) -> list[int]:
        return(sorted(list(self.dfdata.keys())))

    @property
    def dfs(self):
        return([self.dfdata[i] for i in self.df_idxs])

    @property
    def df_ids(self) -> list[str]:
        return([self.dfdata[i].id for i in self.df_idxs])

    @property
    def df_titles(self) -> list[str]:
        return([self.dfdata[i].title for i in self.df_idxs])

    @property
    def df_offsets(self) -> list[int]:
        return([self.dfdata[i].offset for i in self.df_idxs])


    ## Sheet methods
    def update(self):
        """ 
        Docstring 
        """
        pass


    ## Frame methods
    def _add_df(self,
                df: pd.DataFrame,
                df_idx: int | None = None,
                df_id: str | None = None,
                df_title: str | None = None,
                df_offset: int | None = None):
        """
        TODO: How to assign id based on total number of DFs in the workbook,
        maintain the same ID if it moves to another sheet later?
        - Technically fine if df_id is only unique on per-Sheet basis
        - Adding DF via Book/XLr can enforce uniqueness for the whole workbook

        Add (just) one Frame to the Sheet.

        Parameters
        ----------
        df : pandas DataFrame
            The data to be added to the sheet.

        df_idx : int, optional
            The index of the Frame on the Sheet. Can be any arbitrary integer value;
            Frames are sorted on the sheet in ascending order of df_idx.

        id : str, optional
            Unique identifier used to reference the DataFrame; if no value
            provided, uses 'df#' (like df1, df2), where # is the count of DataFrames
            already present in the workbook + 1.
        """
        self.dfdata[df_idx] = Frame(data = df,
                                    id = df_id,
                                    title = df_title,
                                    offset = df_offset)
    
    def add_df(self,
               df: pd.DataFrame | list[pd.DataFrame] | None = None,
               df_idx: int | list[int] | None = None,
               df_id: str | list[str] | None = None,
               df_title: str | list[str] | None = None,
               df_offset: int | list[int] | None = None):
        """
        TODO: How to assign id based on total number of DFs in the workbook,
        maintain the same ID if it moves to another sheet later?
        - Technically fine if df_id is only unique on per-Sheet basis
        - Adding DF via Book/XLr can enforce uniqueness for the whole workbook

        Add one or more Frames to the Sheet.

        Parameters
        ----------
        df : pandas DataFrame
            The data to be added to the sheet.

        df_idx : int, optional
            The index of the Frame on the Sheet. Can be any arbitrary integer value;
            Frames are sorted on the sheet in ascending order of df_idx.

        id : str, optional
            Unique identifier used to reference the DataFrame; if no value
            provided, uses 'df#' (like df1, df2), where # is the count of DataFrames
            already present in the workbook + 1.
        """
        pass

    def update_df(self):
        pass


### Workbooks
class Book:
    """
    Holds one or more Sheet objects,
    with properties/styles of the workbook.

    Sheets are primarily referenced by their index, an arbitrary integer value.
    This is their key in the self.sheets dict, as well as their sort order in
    the final workbook file. Indices don't need to be consecutive, but will be
    written to the workbook in ascending order.
    """
    def __init__(self,
                 file_path: str | Path):
        """
        Docstring

        sheetdata = {
            0: Sheet,
            1: Sheet,
            ...
        }
        """
        self.file_path = file_path
        self.sheetdata = {}

    def __repr__(self):
        # Object representation
        return(f"Book(file_path={self.file_path})")

    def __str__(self):
        # print()-friendly version of __repr__
        return("Book\n=========\n"
                f"file_path = {self.file_path}")

    def __iter__(self):
        # When iterating over Book instance, return Sheets in sort order
        return([self.sheetdata[i] for i in self.sheet_idxs])


    @property
    def file_path(self) -> Path:
        return(self._fpath)
    @file_path.setter
    def file_path(self, val:str|Path):
        self._fpath = Path(val).resolve()

        if (not self._fpath.suffix) or (self._fpath.suffix.lower() != '.xlsx'):
            self._fpath = self._fpath.with_suffix('.xlsx')

        # Create containing folder if it doesn't already exist
        # FIXME: Move to .write() method
        #if not self._fpath.parent.exists():
        #    self._fpath.parent.mkdir(parents=True, exist_ok=True)

    @property
    def sheet_idxs(self) -> list[int]:
        return(sorted(list(self.sheetdata.keys())))

    @property
    def sheet_labels(self) -> list[str]:
        return([self.sheetdata[i].label for i in self.sheet_idxs])

    @property
    def sheets(self):
        return([(i, l) for i,l in zip(self.sheet_idxs, self.sheet_labels)])

    @property
    def size(self):
        """ 
        Returns total number of sheets and DataFrames in the workbook
        as a tuple, like: (# sheets, # DFs)
        """
        return((len(self.sheetdata),
                sum([len(self.sheetdata[i].df_ids) for i in self.sheet_idxs])))


    ## Sheet methods
    def add_sheet(self,
                  idx: int | None = None,
                  label: str | None = None,
                  tab_color: str | None = None):
        """
        Add a new Sheet object to the Book.
        """
        # Validation
        if idx in self.sheet_idxs:
            raise ValueError(f"Invalid sheet index {idx=}. Sheet with that index already exists.")
        
        if label in self.sheet_labels:
            raise ValueError(f"Invalid sheet label {label=}. Sheet with that label already exists.")
        
        # if len(label) > 31:
        #     label length validated in Sheet class 

        #if not color(tab_color):
        #    warnings.warn(f'Invalid color value {tab_color=}. '
        #                   'Tab color not set - use update_sheet() to update tab_color.')

        self.sheetdata[idx] = Sheet(label=label, tab_color=tab_color)


    def get_sheet(self,
                  idx: int | None = None,
                  label: str | None = None,
                  validate: bool = False) -> Sheet|None:
        """
        Get a Sheet object in the Book.

        Can search by either idx or label value; must provide at least one,
        and can optionally provide both (both values must match).

        Parameters
        ----------
        idx : int, optional

        label : str, optional

        validate : bool, default False
            If False, returns None if no Sheet found for given idx/label;
            if True, raises ValueError if not Sheet found.
        """
        if (idx and label)\
            and (idx in self.sheet_idxs)\
            and (label == self.sheetdata[idx].label):
            pass
        elif idx and (idx in self.sheet_idxs):
            return(self.sheetdata[idx])
        elif label:
            pass
        else:
            pass
            

    def update_sheet(self,
                     idx: int,
                     new_idx: int | None = None,
                     new_label: str | None = None,
                     new_tab_color: str | None = None):
        pass



### - >> Functions