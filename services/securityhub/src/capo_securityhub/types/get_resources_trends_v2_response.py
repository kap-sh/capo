"""Generated from Smithy shape ``com.amazonaws.securityhub#GetResourcesTrendsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.granularity_field
    import capo_securityhub.types.next_token
    import capo_securityhub.types.resources_trends_metrics


class GetResourcesTrendsV2Response(TypedDict, closed=True):
    granularity: NotRequired[
        "capo_securityhub.types.granularity_field.GranularityField"
    ]
    """<p>The time interval granularity for the returned trend data (such as DAILY or WEEKLY).</p>"""
    trends_metrics: NotRequired[
        "capo_securityhub.types.resources_trends_metrics.ResourcesTrendsMetrics"
    ]
    """<p>The collection of time-series trend metrics, including counts of resources across the specified time period.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The token to use for retrieving the next page of results, if more trend data is available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcesTrendsV2Response:
    out: GetResourcesTrendsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("Granularity") is not None:
        import capo_securityhub.types.granularity_field

        out["granularity"] = capo_securityhub.types.granularity_field._deserialize_json(
            data["Granularity"]
        )
    if data.get("TrendsMetrics") is not None:
        import capo_securityhub.types.resources_trends_metrics

        out["trends_metrics"] = (
            capo_securityhub.types.resources_trends_metrics._deserialize_json(
                data["TrendsMetrics"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
