"""Generated from Smithy shape ``com.amazonaws.mwaa#Dimension``."""

from typing_extensions import TypedDict


class Dimension(TypedDict, closed=True):
    name: "str"
    """<p> <b>Internal only</b>. The name of the dimension.</p>"""
    value: "str"
    """<p> <b>Internal only</b>. The value of the dimension.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Dimension) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["Value"] = value["value"]
    return out
