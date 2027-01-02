"""Generated from Smithy shape ``com.amazonaws.elasticache#TimeRangeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.t_stamp


class TimeRangeFilter(TypedDict, closed=True):
    start_time: NotRequired["capo_elasticache.types.t_stamp.TStamp"]
    """<p>The start time of the time range filter</p>"""
    end_time: NotRequired["capo_elasticache.types.t_stamp.TStamp"]
    """<p>The end time of the time range filter</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TimeRangeFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "start_time" in value:
        import capo_elasticache.types.t_stamp

        capo_elasticache.types.t_stamp._serialize_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_elasticache.types.t_stamp

        capo_elasticache.types.t_stamp._serialize_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
