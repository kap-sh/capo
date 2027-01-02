"""Generated from Smithy shape ``com.amazonaws.eks#Compatibility``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boolean
    import capo_eks.types.string
    import capo_eks.types.string_list


class Compatibility(TypedDict, closed=True):
    cluster_version: NotRequired["capo_eks.types.string.String"]
    """<p>The supported Kubernetes version of the cluster.</p>"""
    platform_versions: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>The supported compute platform.</p>"""
    default_version: "capo_eks.types.boolean.Boolean"
    """<p>The supported default version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Compatibility:
    out: Compatibility = {}  # type: ignore[typeddict-item]
    if data.get("clusterVersion") is not None:
        out["cluster_version"] = data["clusterVersion"]
    if data.get("platformVersions") is not None:
        import capo_eks.types.string_list

        out["platform_versions"] = capo_eks.types.string_list._deserialize_json(
            data["platformVersions"]
        )
    if data.get("defaultVersion") is not None:
        out["default_version"] = data["defaultVersion"]
    else:
        out["default_version"] = False
    return out
