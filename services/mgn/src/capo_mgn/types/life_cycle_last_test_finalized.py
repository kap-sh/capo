"""Generated from Smithy shape ``com.amazonaws.mgn#LifeCycleLastTestFinalized``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string


class LifeCycleLastTestFinalized(TypedDict, closed=True):
    api_call_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Lifecycle Test finalized API call date and time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastTestFinalized:
    out: LifeCycleLastTestFinalized = {}  # type: ignore[typeddict-item]
    if data.get("apiCallDateTime") is not None:
        out["api_call_date_time"] = data["apiCallDateTime"]
    return out
