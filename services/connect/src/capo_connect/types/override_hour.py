"""Generated from Smithy shape ``com.amazonaws.connect#OverrideHour``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.common_human_readable_name
    import capo_connect.types.operational_status
    import capo_connect.types.override_time_slice


class OverrideHour(TypedDict, closed=True):
    start: NotRequired["capo_connect.types.override_time_slice.OverrideTimeSlice"]
    end: NotRequired["capo_connect.types.override_time_slice.OverrideTimeSlice"]
    override_name: NotRequired[
        "capo_connect.types.common_human_readable_name.CommonHumanReadableName"
    ]
    """<p>Unique identifier name for the override.</p>"""
    operational_status: NotRequired[
        "capo_connect.types.operational_status.OperationalStatus"
    ]
    """<p>Indicates whether the status is open or closed during the override period. This status determines how the override modifies the base hours of operation schedule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OverrideHour:
    out: OverrideHour = {}  # type: ignore[typeddict-item]
    if data.get("Start") is not None:
        import capo_connect.types.override_time_slice

        out["start"] = capo_connect.types.override_time_slice._deserialize_json(
            data["Start"]
        )
    if data.get("End") is not None:
        import capo_connect.types.override_time_slice

        out["end"] = capo_connect.types.override_time_slice._deserialize_json(
            data["End"]
        )
    if data.get("OverrideName") is not None:
        out["override_name"] = data["OverrideName"]
    if data.get("OperationalStatus") is not None:
        import capo_connect.types.operational_status

        out["operational_status"] = (
            capo_connect.types.operational_status._deserialize_json(
                data["OperationalStatus"]
            )
        )
    return out
