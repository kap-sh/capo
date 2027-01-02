"""Generated from Smithy shape ``com.amazonaws.timestreamquery#QueryStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.double
    import capo_timestream_query.types.long


class QueryStatus(TypedDict, closed=True):
    progress_percentage: "capo_timestream_query.types.double.Double"
    """<p>The progress of the query, expressed as a percentage.</p>"""
    cumulative_bytes_scanned: "capo_timestream_query.types.long.Long"
    """<p>The amount of data scanned by the query in bytes. This is a cumulative sum and represents the total amount of bytes scanned since the query was started. </p>"""
    cumulative_bytes_metered: "capo_timestream_query.types.long.Long"
    """<p>The amount of data scanned by the query in bytes that you will be charged for. This is a cumulative sum and represents the total amount of data that you will be charged for since the query was started. The charge is applied only once and is either applied when the query completes running or when the query is cancelled. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> QueryStatus:
    out: QueryStatus = {}  # type: ignore[typeddict-item]
    if data.get("ProgressPercentage") is not None:
        out["progress_percentage"] = float(data["ProgressPercentage"])
    else:
        out["progress_percentage"] = 0
    if data.get("CumulativeBytesScanned") is not None:
        out["cumulative_bytes_scanned"] = data["CumulativeBytesScanned"]
    else:
        out["cumulative_bytes_scanned"] = 0
    if data.get("CumulativeBytesMetered") is not None:
        out["cumulative_bytes_metered"] = data["CumulativeBytesMetered"]
    else:
        out["cumulative_bytes_metered"] = 0
    return out
