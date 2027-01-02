"""Generated from Smithy shape ``com.amazonaws.rds#RestoreWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.t_stamp


class RestoreWindow(TypedDict, closed=True):
    earliest_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The earliest time you can restore an instance to.</p>"""
    latest_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The latest time you can restore an instance to.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RestoreWindow:
    out: RestoreWindow = {}  # type: ignore[typeddict-item]
    child_earliest_time = el.find("EarliestTime")
    if child_earliest_time is not None:
        import capo_rds.types.t_stamp

        out["earliest_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_earliest_time
        )
    child_latest_time = el.find("LatestTime")
    if child_latest_time is not None:
        import capo_rds.types.t_stamp

        out["latest_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_latest_time
        )
    return out
