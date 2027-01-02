"""Generated from Smithy shape ``com.amazonaws.eks#AddonPodIdentityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string
    import capo_eks.types.string_list


class AddonPodIdentityConfiguration(TypedDict, closed=True):
    service_account: NotRequired["capo_eks.types.string.String"]
    """<p>The Kubernetes Service Account name used by the add-on.</p>"""
    recommended_managed_policies: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>A suggested IAM Policy for the add-on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonPodIdentityConfiguration:
    out: AddonPodIdentityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("serviceAccount") is not None:
        out["service_account"] = data["serviceAccount"]
    if data.get("recommendedManagedPolicies") is not None:
        import capo_eks.types.string_list

        out["recommended_managed_policies"] = (
            capo_eks.types.string_list._deserialize_json(
                data["recommendedManagedPolicies"]
            )
        )
    return out
