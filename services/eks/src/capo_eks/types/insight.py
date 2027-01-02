"""Generated from Smithy shape ``com.amazonaws.eks#Insight``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.additional_info_map
    import capo_eks.types.category
    import capo_eks.types.insight_category_specific_summary
    import capo_eks.types.insight_resource_details
    import capo_eks.types.insight_status
    import capo_eks.types.string
    import capo_eks.types.timestamp


class Insight(TypedDict, closed=True):
    id: NotRequired["capo_eks.types.string.String"]
    """<p>The ID of the insight.</p>"""
    name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the insight.</p>"""
    category: NotRequired["capo_eks.types.category.Category"]
    """<p>The category of the insight.</p>"""
    kubernetes_version: NotRequired["capo_eks.types.string.String"]
    """<p>The Kubernetes minor version associated with an insight if applicable.</p>"""
    last_refresh_time: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The time Amazon EKS last successfully completed a refresh of this insight check on the cluster.</p>"""
    last_transition_time: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The time the status of the insight last changed.</p>"""
    description: NotRequired["capo_eks.types.string.String"]
    """<p>The description of the insight which includes alert criteria, remediation recommendation, and additional resources (contains Markdown).</p>"""
    insight_status: NotRequired["capo_eks.types.insight_status.InsightStatus"]
    """<p>An object containing more detail on the status of the insight resource.</p>"""
    recommendation: NotRequired["capo_eks.types.string.String"]
    """<p>A summary of how to remediate the finding of this insight if applicable. </p>"""
    additional_info: NotRequired["capo_eks.types.additional_info_map.AdditionalInfoMap"]
    """<p>Links to sources that provide additional context on the insight.</p>"""
    resources: NotRequired[
        "capo_eks.types.insight_resource_details.InsightResourceDetails"
    ]
    """<p>The details about each resource listed in the insight check result.</p>"""
    category_specific_summary: NotRequired[
        "capo_eks.types.insight_category_specific_summary.InsightCategorySpecificSummary"
    ]
    """<p>Summary information that relates to the category of the insight. Currently only returned with certain insights having category <code>UPGRADE_READINESS</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Insight:
    out: Insight = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("category") is not None:
        import capo_eks.types.category

        out["category"] = capo_eks.types.category._deserialize_json(data["category"])
    if data.get("kubernetesVersion") is not None:
        out["kubernetes_version"] = data["kubernetesVersion"]
    if data.get("lastRefreshTime") is not None:
        import capo_eks.types.timestamp

        out["last_refresh_time"] = capo_eks.types.timestamp._deserialize_json(
            data["lastRefreshTime"]
        )
    if data.get("lastTransitionTime") is not None:
        import capo_eks.types.timestamp

        out["last_transition_time"] = capo_eks.types.timestamp._deserialize_json(
            data["lastTransitionTime"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("insightStatus") is not None:
        import capo_eks.types.insight_status

        out["insight_status"] = capo_eks.types.insight_status._deserialize_json(
            data["insightStatus"]
        )
    if data.get("recommendation") is not None:
        out["recommendation"] = data["recommendation"]
    if data.get("additionalInfo") is not None:
        import capo_eks.types.additional_info_map

        out["additional_info"] = capo_eks.types.additional_info_map._deserialize_json(
            data["additionalInfo"]
        )
    if data.get("resources") is not None:
        import capo_eks.types.insight_resource_details

        out["resources"] = capo_eks.types.insight_resource_details._deserialize_json(
            data["resources"]
        )
    if data.get("categorySpecificSummary") is not None:
        import capo_eks.types.insight_category_specific_summary

        out["category_specific_summary"] = (
            capo_eks.types.insight_category_specific_summary._deserialize_json(
                data["categorySpecificSummary"]
            )
        )
    return out
