"""Generated from Smithy shape ``com.amazonaws.m2#PoAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.string20_list


class PoAttributes(TypedDict, closed=True):
    format: "str"
    """<p>The format of the data set records.</p>"""
    encoding: NotRequired["str"]
    """<p>The character set encoding of the data set.</p>"""
    member_file_extensions: "capo_m2.types.string20_list.String20List"
    """<p>An array containing one or more filename extensions, allowing you to specify which files to be included as PDS member.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PoAttributes) -> dict:
    out: dict = {}
    out["format"] = value["format"]
    if "encoding" in value:
        out["encoding"] = value["encoding"]
    import capo_m2.types.string20_list

    out["memberFileExtensions"] = capo_m2.types.string20_list._serialize_json(
        value["member_file_extensions"]
    )
    return out
