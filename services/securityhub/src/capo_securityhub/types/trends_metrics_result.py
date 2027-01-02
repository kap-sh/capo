"""Generated from Smithy shape ``com.amazonaws.securityhub#TrendsMetricsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.timestamp
    import capo_securityhub.types.trends_values


class TrendsMetricsResult(TypedDict, closed=True):
    timestamp: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The timestamp for this data point in the findings trend metrics.</p>"""
    trends_values: NotRequired["capo_securityhub.types.trends_values.TrendsValues"]
    """<p>The finding trend metric values associated with this timestamp, including severity counts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TrendsMetricsResult:
    out: TrendsMetricsResult = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_securityhub.types.timestamp

        out["timestamp"] = capo_securityhub.types.timestamp._deserialize_json(
            data["Timestamp"]
        )
    if data.get("TrendsValues") is not None:
        import capo_securityhub.types.trends_values

        out["trends_values"] = capo_securityhub.types.trends_values._deserialize_json(
            data["TrendsValues"]
        )
    return out
