"""Generated from Smithy shape ``com.amazonaws.devopsguru#SearchInsightsFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.insight_severities
    import capo_devops_guru.types.insight_statuses
    import capo_devops_guru.types.resource_collection
    import capo_devops_guru.types.service_collection


class SearchInsightsFilters(TypedDict, closed=True):
    severities: NotRequired[
        "capo_devops_guru.types.insight_severities.InsightSeverities"
    ]
    """<p> An array of severity values used to search for insights. </p>"""
    statuses: NotRequired["capo_devops_guru.types.insight_statuses.InsightStatuses"]
    """<p> An array of status values used to search for insights. </p>"""
    resource_collection: NotRequired[
        "capo_devops_guru.types.resource_collection.ResourceCollection"
    ]
    service_collection: NotRequired[
        "capo_devops_guru.types.service_collection.ServiceCollection"
    ]
    """<p>A collection of the names of Amazon Web Services services.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchInsightsFilters) -> dict:
    out: dict = {}
    if "severities" in value:
        import capo_devops_guru.types.insight_severities

        out["Severities"] = capo_devops_guru.types.insight_severities._serialize_json(
            value["severities"]
        )
    if "statuses" in value:
        import capo_devops_guru.types.insight_statuses

        out["Statuses"] = capo_devops_guru.types.insight_statuses._serialize_json(
            value["statuses"]
        )
    if "resource_collection" in value:
        import capo_devops_guru.types.resource_collection

        out["ResourceCollection"] = (
            capo_devops_guru.types.resource_collection._serialize_json(
                value["resource_collection"]
            )
        )
    if "service_collection" in value:
        import capo_devops_guru.types.service_collection

        out["ServiceCollection"] = (
            capo_devops_guru.types.service_collection._serialize_json(
                value["service_collection"]
            )
        )
    return out
