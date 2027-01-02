"""Generated from Smithy shape ``com.amazonaws.sesv2#MetricDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.metric_value_list
    import capo_sesv2.types.query_identifier
    import capo_sesv2.types.timestamp_list


class MetricDataResult(TypedDict, closed=True):
    id: NotRequired["capo_sesv2.types.query_identifier.QueryIdentifier"]
    """<p>The query identifier.</p>"""
    timestamps: NotRequired["capo_sesv2.types.timestamp_list.TimestampList"]
    """<p>A list of timestamps for the metric data results.</p>"""
    values: NotRequired["capo_sesv2.types.metric_value_list.MetricValueList"]
    """<p>A list of values (cumulative / sum) for the metric data results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetricDataResult:
    out: MetricDataResult = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Timestamps") is not None:
        import capo_sesv2.types.timestamp_list

        out["timestamps"] = capo_sesv2.types.timestamp_list._deserialize_json(
            data["Timestamps"]
        )
    if data.get("Values") is not None:
        import capo_sesv2.types.metric_value_list

        out["values"] = capo_sesv2.types.metric_value_list._deserialize_json(
            data["Values"]
        )
    return out
