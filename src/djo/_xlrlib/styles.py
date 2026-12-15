import re

hex_patt = re.compile(r'^(FF)?[0-9A-F]{6}$', re.IGNORECASE)


### VALID VALUES

COLORS = dict(
    # Grayscale
    black='FF000000',
    darkgray='FF909090',
    darkgrey='FF909090',
    gray='FFC0C0C0',
    grey='FFC0C0C0',
    softgray='FFDEDEDE',
    softgrey='FFDEDEDE',
    white='FFFFFFFF',

    # 'Pure' RGB
    red='FFFF0000',
    green='FF00FF00',
    blue='FF0000FF',

    # 'Pure' Combos
    magenta='FFFF00FF',
    teal='FF00FFFF',
    yellow='FFFFFF00',

    # Saturated
    orange='FFE97132',
    purple='FFA02B93',

    # Desaturated
    softblue='FFB8CCE4',
    softgreen='FFD8E4BC',
    softorange='FFFFCC99',
    softpurple='FFCCC0DA',
    softred='FFE6B8B7',
    softyellow='FFFFFF99',

    # Dark
    darkblue='FF002060',
    darkgreen='FF12501A',
    darkorange='FFBE5014',
    darkpurple='FF782170',
    darkred='FFCC0000',
    darkyellow='FFCDC800'
)

FONT_STYLES = [
    'bold',
    'italic',
    'wraptext'
]

HORIZ_ALIGNS = [
    'center',
    'centercontinuous',
    'distributed',
    'fill',
    'general',
    'justify',
    'left',
    'right'
]

VERT_ALIGNS = [
    'bottom',
    'center',
    'distributed',
    'justify',
    'top'
]

BORDERS = [
    'all',
    'bottom',
    'left',
    'right',
    'top'
]

NUM_FORMATS = dict(
    general='General',
    usd='"$"#,##0.00_-',
    usd2='"$"#,##0.00_-',
    usd3='"$"#,##0.000_-',
    date='mm/dd/yyyy',
    date_iso='yyyy-mm-dd'
)
NUM_FORMATS['date-iso'] = 'yyyy-mm-dd'


### Functions
def color(value:str, validate:bool=False) -> str|None:
    """
    Given a keyword or RGB hex value, return a validated color hex string.

    Parameters
    ----------
    value : str
        6- or 8-digit RGB hex value like 000000-FFFFFF or FF000000-FFFFFFFF,
        or a valid color keyword, EG: black, blue, gray/grey, green, orange, 
        purple, red, yellow, white. Colors other than black/white can also be 
        prefixed with 'dark' or 'soft'.

    validate : bool, default False
        If False, invalid color values result in returning None;
        if True, invalid color values raise a ValueError.

    """

    if COLORS.get(value.lower()):
        return(COLORS.get(value.lower()))

    elif hex_patt.match(value):
        return(value.upper())

    elif validate:
        raise ValueError(f"Invalid color string provided: {value}\n"
                         "Must be a 6-digit RGB hex value (or 8 digits, where the first 2 are FF), "
                         "or a valid color keyword.")

    else:
        return