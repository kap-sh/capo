"""Generated from Smithy shape ``com.amazonaws.eks#FargateProfileSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.fargate_profile_label
    import capo_eks.types.string


class FargateProfileSelector(TypedDict, closed=True):
    namespace: NotRequired["capo_eks.types.string.String"]
    """<p>The Kubernetes <code>namespace</code> that the selector should match.</p>"""
    labels: NotRequired["capo_eks.types.fargate_profile_label.FargateProfileLabel"]
    """<p>The Kubernetes labels that the selector should match. A pod must contain all of the labels that are specified in the selector for it to be considered a match.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FargateProfileSelector) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["namespace"] = value["namespace"]
    if "labels" in value:
        import capo_eks.types.fargate_profile_label

        out["labels"] = capo_eks.types.fargate_profile_label._serialize_json(
            value["labels"]
        )
    return out


def _deserialize_json(data: dict) -> FargateProfileSelector:
    out: FargateProfileSelector = {}  # type: ignore[typeddict-item]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("labels") is not None:
        import capo_eks.types.fargate_profile_label

        out["labels"] = capo_eks.types.fargate_profile_label._deserialize_json(
            data["labels"]
        )
    return out
