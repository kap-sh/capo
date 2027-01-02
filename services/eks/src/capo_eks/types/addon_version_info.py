"""Generated from Smithy shape ``com.amazonaws.eks#AddonVersionInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boolean
    import capo_eks.types.compatibilities
    import capo_eks.types.string
    import capo_eks.types.string_list


class AddonVersionInfo(TypedDict, closed=True):
    addon_version: NotRequired["capo_eks.types.string.String"]
    """<p>The version of the add-on.</p>"""
    architecture: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>The architectures that the version supports.</p>"""
    compute_types: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>Indicates the compute type of the add-on version.</p>"""
    compatibilities: NotRequired["capo_eks.types.compatibilities.Compatibilities"]
    """<p>An object representing the compatibilities of a version.</p>"""
    requires_configuration: "capo_eks.types.boolean.Boolean"
    """<p>Whether the add-on requires configuration.</p>"""
    requires_iam_permissions: "capo_eks.types.boolean.Boolean"
    """<p>Indicates if the add-on requires IAM Permissions to operate, such as networking permissions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonVersionInfo:
    out: AddonVersionInfo = {}  # type: ignore[typeddict-item]
    if data.get("addonVersion") is not None:
        out["addon_version"] = data["addonVersion"]
    if data.get("architecture") is not None:
        import capo_eks.types.string_list

        out["architecture"] = capo_eks.types.string_list._deserialize_json(
            data["architecture"]
        )
    if data.get("computeTypes") is not None:
        import capo_eks.types.string_list

        out["compute_types"] = capo_eks.types.string_list._deserialize_json(
            data["computeTypes"]
        )
    if data.get("compatibilities") is not None:
        import capo_eks.types.compatibilities

        out["compatibilities"] = capo_eks.types.compatibilities._deserialize_json(
            data["compatibilities"]
        )
    if data.get("requiresConfiguration") is not None:
        out["requires_configuration"] = data["requiresConfiguration"]
    else:
        out["requires_configuration"] = False
    if data.get("requiresIamPermissions") is not None:
        out["requires_iam_permissions"] = data["requiresIamPermissions"]
    else:
        out["requires_iam_permissions"] = False
    return out
