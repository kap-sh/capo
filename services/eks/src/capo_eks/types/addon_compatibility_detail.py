"""Generated from Smithy shape ``com.amazonaws.eks#AddonCompatibilityDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string
    import capo_eks.types.string_list


class AddonCompatibilityDetail(TypedDict, closed=True):
    name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the Amazon EKS add-on.</p>"""
    compatible_versions: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>The list of compatible Amazon EKS add-on versions for the next Kubernetes version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonCompatibilityDetail:
    out: AddonCompatibilityDetail = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("compatibleVersions") is not None:
        import capo_eks.types.string_list

        out["compatible_versions"] = capo_eks.types.string_list._deserialize_json(
            data["compatibleVersions"]
        )
    return out
