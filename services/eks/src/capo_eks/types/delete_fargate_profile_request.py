"""Generated from Smithy shape ``com.amazonaws.eks#DeleteFargateProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class DeleteFargateProfileRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""
    fargate_profile_name: "capo_eks.types.string.String"
    """<p>The name of the Fargate profile to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteFargateProfileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteFargateProfileRequest:
    out: DeleteFargateProfileRequest = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    else:
        out["cluster_name"] = ""
    if data.get("fargateProfileName") is not None:
        out["fargate_profile_name"] = data["fargateProfileName"]
    else:
        out["fargate_profile_name"] = ""
    return out
