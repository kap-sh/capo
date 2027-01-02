"""Generated from Smithy shape ``com.amazonaws.eks#AddonInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon_version_info_list
    import capo_eks.types.marketplace_information
    import capo_eks.types.string


class AddonInfo(TypedDict, closed=True):
    addon_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the add-on.</p>"""
    type: NotRequired["capo_eks.types.string.String"]
    """<p>The type of the add-on.</p>"""
    addon_versions: NotRequired[
        "capo_eks.types.addon_version_info_list.AddonVersionInfoList"
    ]
    """<p>An object representing information about available add-on versions and compatible Kubernetes versions.</p>"""
    publisher: NotRequired["capo_eks.types.string.String"]
    """<p>The publisher of the add-on.</p>"""
    owner: NotRequired["capo_eks.types.string.String"]
    """<p>The owner of the add-on.</p>"""
    marketplace_information: NotRequired[
        "capo_eks.types.marketplace_information.MarketplaceInformation"
    ]
    """<p>Information about the add-on from the Amazon Web Services Marketplace.</p>"""
    default_namespace: NotRequired["capo_eks.types.string.String"]
    """<p>The default Kubernetes namespace where this addon is typically installed if no custom namespace is specified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonInfo:
    out: AddonInfo = {}  # type: ignore[typeddict-item]
    if data.get("addonName") is not None:
        out["addon_name"] = data["addonName"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("addonVersions") is not None:
        import capo_eks.types.addon_version_info_list

        out["addon_versions"] = (
            capo_eks.types.addon_version_info_list._deserialize_json(
                data["addonVersions"]
            )
        )
    if data.get("publisher") is not None:
        out["publisher"] = data["publisher"]
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    if data.get("marketplaceInformation") is not None:
        import capo_eks.types.marketplace_information

        out["marketplace_information"] = (
            capo_eks.types.marketplace_information._deserialize_json(
                data["marketplaceInformation"]
            )
        )
    if data.get("defaultNamespace") is not None:
        out["default_namespace"] = data["defaultNamespace"]
    return out
