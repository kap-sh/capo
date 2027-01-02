"""Generated from Smithy shape ``com.amazonaws.m2#GdgAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.integer


class GdgAttributes(TypedDict, closed=True):
    limit: "capo_m2.types.integer.Integer"
    """<p>The maximum number of generation data sets, up to 255, in a GDG.</p>"""
    roll_disposition: NotRequired["str"]
    """<p>The disposition of the data set in the catalog.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GdgAttributes) -> dict:
    out: dict = {}
    out["limit"] = value.get("limit", 0)
    if "roll_disposition" in value:
        out["rollDisposition"] = value["roll_disposition"]
    return out
