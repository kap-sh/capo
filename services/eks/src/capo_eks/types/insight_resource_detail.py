"""Generated from Smithy shape ``com.amazonaws.eks#InsightResourceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.insight_status
    import capo_eks.types.string


class InsightResourceDetail(TypedDict, closed=True):
    insight_status: NotRequired["capo_eks.types.insight_status.InsightStatus"]
    """<p>An object containing more detail on the status of the insight resource.</p>"""
    kubernetes_resource_uri: NotRequired["capo_eks.types.string.String"]
    """<p>The Kubernetes resource URI if applicable.</p>"""
    arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) if applicable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightResourceDetail:
    out: InsightResourceDetail = {}  # type: ignore[typeddict-item]
    if data.get("insightStatus") is not None:
        import capo_eks.types.insight_status

        out["insight_status"] = capo_eks.types.insight_status._deserialize_json(
            data["insightStatus"]
        )
    if data.get("kubernetesResourceUri") is not None:
        out["kubernetes_resource_uri"] = data["kubernetesResourceUri"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
