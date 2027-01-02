"""Generated from Smithy shape ``com.amazonaws.devopsguru#DescribeAccountOverviewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.timestamp


class DescribeAccountOverviewRequest(TypedDict, closed=True):
    from_time: "capo_devops_guru.types.timestamp.Timestamp"
    """<p> The start of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred after this day. </p>"""
    to_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The end of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred before this day. If this is not specified, then the current day is used. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAccountOverviewRequest) -> dict:
    out: dict = {}
    import capo_devops_guru.types.timestamp

    out["FromTime"] = capo_devops_guru.types.timestamp._serialize_json(
        value["from_time"]
    )
    if "to_time" in value:
        import capo_devops_guru.types.timestamp

        out["ToTime"] = capo_devops_guru.types.timestamp._serialize_json(
            value["to_time"]
        )
    return out
