"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#TimeRangeFilterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime


class TimeRangeFilterInput(TypedDict, closed=True):
    start_time: "datetime.datetime"
    """<p>The start time for the time-range filter.</p>"""
    end_time: "datetime.datetime"
    """<p>The end time for the time-range filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeRangeFilterInput) -> dict:
    out: dict = {}
    import capo_sagemaker_geospatial.types._prelude.timestamp

    out["StartTime"] = (
        capo_sagemaker_geospatial.types._prelude.timestamp._serialize_json(
            value["start_time"]
        )
    )
    import capo_sagemaker_geospatial.types._prelude.timestamp

    out["EndTime"] = capo_sagemaker_geospatial.types._prelude.timestamp._serialize_json(
        value["end_time"]
    )
    return out
