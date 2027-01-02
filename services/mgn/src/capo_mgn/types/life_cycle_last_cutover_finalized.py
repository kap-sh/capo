"""Generated from Smithy shape ``com.amazonaws.mgn#LifeCycleLastCutoverFinalized``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string


class LifeCycleLastCutoverFinalized(TypedDict, closed=True):
    api_call_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Lifecycle Cutover finalized date and time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastCutoverFinalized:
    out: LifeCycleLastCutoverFinalized = {}  # type: ignore[typeddict-item]
    if data.get("apiCallDateTime") is not None:
        out["api_call_date_time"] = data["apiCallDateTime"]
    return out
