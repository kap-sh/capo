"""Generated from Smithy shape ``com.amazonaws.codeartifact#UpdatePackageGroupOriginConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_allowed_repository_updates
    import capo_codeartifact.types.package_group_description


class UpdatePackageGroupOriginConfigurationResult(TypedDict, closed=True):
    package_group: NotRequired[
        "capo_codeartifact.types.package_group_description.PackageGroupDescription"
    ]
    """<p> The package group and information about it after processing the request. </p>"""
    allowed_repository_updates: NotRequired[
        "capo_codeartifact.types.package_group_allowed_repository_updates.PackageGroupAllowedRepositoryUpdates"
    ]
    """<p>Information about the updated allowed repositories after processing the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePackageGroupOriginConfigurationResult:
    out: UpdatePackageGroupOriginConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("packageGroup") is not None:
        import capo_codeartifact.types.package_group_description

        out["package_group"] = (
            capo_codeartifact.types.package_group_description._deserialize_json(
                data["packageGroup"]
            )
        )
    if data.get("allowedRepositoryUpdates") is not None:
        import capo_codeartifact.types.package_group_allowed_repository_updates

        out["allowed_repository_updates"] = (
            capo_codeartifact.types.package_group_allowed_repository_updates._deserialize_json(
                data["allowedRepositoryUpdates"]
            )
        )
    return out
