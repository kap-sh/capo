"""Generated from Smithy shape ``com.amazonaws.drs#DescribeRecoverySnapshotsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.iso8601_datetime_string


class DescribeRecoverySnapshotsRequestFilters(TypedDict, closed=True):
    from_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The start date in a date range query.</p>"""
    to_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The end date in a date range query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeRecoverySnapshotsRequestFilters) -> dict:
    out: dict = {}
    if "from_date_time" in value:
        out["fromDateTime"] = value["from_date_time"]
    if "to_date_time" in value:
        out["toDateTime"] = value["to_date_time"]
    return out
