"""Generated from Smithy shape ``com.amazonaws.m2#PsAttributes``."""

from typing_extensions import NotRequired, TypedDict


class PsAttributes(TypedDict, closed=True):
    format: "str"
    """<p>The format of the data set records.</p>"""
    encoding: NotRequired["str"]
    """<p>The character set encoding of the data set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PsAttributes) -> dict:
    out: dict = {}
    out["format"] = value["format"]
    if "encoding" in value:
        out["encoding"] = value["encoding"]
    return out
