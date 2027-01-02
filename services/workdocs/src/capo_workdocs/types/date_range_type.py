"""Generated from Smithy shape ``com.amazonaws.workdocs#DateRangeType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.timestamp_type


class DateRangeType(TypedDict, closed=True):
    start_value: NotRequired["capo_workdocs.types.timestamp_type.TimestampType"]
    """<p>Timestamp range start value (in epochs)</p>"""
    end_value: NotRequired["capo_workdocs.types.timestamp_type.TimestampType"]
    """<p>Timestamp range end value (in epochs).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DateRangeType) -> dict:
    out: dict = {}
    if "start_value" in value:
        import capo_workdocs.types.timestamp_type

        out["StartValue"] = capo_workdocs.types.timestamp_type._serialize_json(
            value["start_value"]
        )
    if "end_value" in value:
        import capo_workdocs.types.timestamp_type

        out["EndValue"] = capo_workdocs.types.timestamp_type._serialize_json(
            value["end_value"]
        )
    return out
