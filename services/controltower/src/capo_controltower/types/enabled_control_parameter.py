"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledControlParameter``."""

from typing_extensions import TypedDict


class EnabledControlParameter(TypedDict, closed=True):
    key: "str"
    """<p>The key of a key/value pair.</p>"""
    value: "object"
    """<p>The value of a key/value pair.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnabledControlParameter) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["value"] = value["value"]
    return out
