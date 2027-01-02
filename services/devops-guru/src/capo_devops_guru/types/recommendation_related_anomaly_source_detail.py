"""Generated from Smithy shape ``com.amazonaws.devopsguru#RecommendationRelatedAnomalySourceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation_related_cloud_watch_metrics_source_details


class RecommendationRelatedAnomalySourceDetail(TypedDict, closed=True):
    cloud_watch_metrics: NotRequired[
        "capo_devops_guru.types.recommendation_related_cloud_watch_metrics_source_details.RecommendationRelatedCloudWatchMetricsSourceDetails"
    ]
    """<p> An array of <code>CloudWatchMetricsDetail</code> objects that contains information about the analyzed metrics that displayed anomalous behavior. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationRelatedAnomalySourceDetail:
    out: RecommendationRelatedAnomalySourceDetail = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchMetrics") is not None:
        import capo_devops_guru.types.recommendation_related_cloud_watch_metrics_source_details

        out["cloud_watch_metrics"] = (
            capo_devops_guru.types.recommendation_related_cloud_watch_metrics_source_details._deserialize_json(
                data["CloudWatchMetrics"]
            )
        )
    return out
