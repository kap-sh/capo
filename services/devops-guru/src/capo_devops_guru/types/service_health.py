"""Generated from Smithy shape ``com.amazonaws.devopsguru#ServiceHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.analyzed_resource_count
    import capo_devops_guru.types.service_insight_health
    import capo_devops_guru.types.service_name


class ServiceHealth(TypedDict, closed=True):
    service_name: NotRequired["capo_devops_guru.types.service_name.ServiceName"]
    """<p>The name of the Amazon Web Services service.</p>"""
    insight: NotRequired[
        "capo_devops_guru.types.service_insight_health.ServiceInsightHealth"
    ]
    """<p>Represents the health of an Amazon Web Services service. This is a <code>ServiceInsightHealth</code> that contains the number of open proactive and reactive insights for this service.</p>"""
    analyzed_resource_count: NotRequired[
        "capo_devops_guru.types.analyzed_resource_count.AnalyzedResourceCount"
    ]
    """<p> Number of resources that DevOps Guru is monitoring in an analyzed Amazon Web Services service. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceHealth:
    out: ServiceHealth = {}  # type: ignore[typeddict-item]
    if data.get("ServiceName") is not None:
        import capo_devops_guru.types.service_name

        out["service_name"] = capo_devops_guru.types.service_name._deserialize_json(
            data["ServiceName"]
        )
    if data.get("Insight") is not None:
        import capo_devops_guru.types.service_insight_health

        out["insight"] = (
            capo_devops_guru.types.service_insight_health._deserialize_json(
                data["Insight"]
            )
        )
    if data.get("AnalyzedResourceCount") is not None:
        out["analyzed_resource_count"] = data["AnalyzedResourceCount"]
    return out
