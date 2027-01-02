"""Generated from Smithy shape ``com.amazonaws.devopsguru#EndTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.timestamp


class EndTimeRange(TypedDict, closed=True):
    from_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The earliest end time in the time range. </p>"""
    to_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The latest end time in the time range. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EndTimeRange) -> dict:
    out: dict = {}
    if "from_time" in value:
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
