"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#QueryDataPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class QueryDataPoint(TypedDict, closed=True):
    timestamp: "datetime.datetime"
    """<p>The timestamp of the data point.</p>"""
    query_count: "int"
    """<p>The number of queries at this data point.</p>"""
    attributed_resource_count: NotRequired["int"]
    """<p>The number of distinct resources that the dependency's DNS queries are attributed to in the data point's period. For an hourly data point, the count is exact. For a daily data point, a count above 25 can be a lower bound.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: QueryDataPoint) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types._prelude.timestamp

    out["timestamp"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
        value["timestamp"]
    )
    out["queryCount"] = value["query_count"]
    if "attributed_resource_count" in value:
        out["attributedResourceCount"] = value["attributed_resource_count"]
    return out


def deserialize_json(data: dict) -> QueryDataPoint:
    out: QueryDataPoint = {}  # type: ignore[typeddict-item]
    if data.get("timestamp") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["timestamp"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["timestamp"]
            )
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("queryCount") is not None:
        out["query_count"] = data["queryCount"]
    else:
        out["query_count"] = 0
    if data.get("attributedResourceCount") is not None:
        out["attributed_resource_count"] = data["attributedResourceCount"]
    return out
