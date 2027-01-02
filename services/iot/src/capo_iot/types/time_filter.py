"""Generated from Smithy shape ``com.amazonaws.iot#TimeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.string_date_time


class TimeFilter(TypedDict, closed=True):
    after: NotRequired["capo_iot.types.string_date_time.StringDateTime"]
    """<p>Filter to display command executions that started or completed only after a particular date and time.</p>"""
    before: NotRequired["capo_iot.types.string_date_time.StringDateTime"]
    """<p>Filter to display command executions that started or completed only before a particular date and time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeFilter) -> dict:
    out: dict = {}
    if "after" in value:
        out["after"] = value["after"]
    if "before" in value:
        out["before"] = value["before"]
    return out
