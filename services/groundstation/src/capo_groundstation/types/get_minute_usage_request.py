"""Generated from Smithy shape ``com.amazonaws.groundstation#GetMinuteUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.month
    import capo_groundstation.types.year


class GetMinuteUsageRequest(TypedDict, closed=True):
    month: "capo_groundstation.types.month.Month"
    """<p>The month being requested, with a value of 1-12.</p>"""
    year: "capo_groundstation.types.year.Year"
    """<p>The year being requested, in the format of YYYY.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMinuteUsageRequest) -> dict:
    out: dict = {}
    out["month"] = value["month"]
    out["year"] = value["year"]
    return out
