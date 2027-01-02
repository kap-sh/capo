"""Generated from Smithy shape ``com.amazonaws.codeartifact#GetAssociatedPackageGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_association_type
    import capo_codeartifact.types.package_group_description


class GetAssociatedPackageGroupResult(TypedDict, closed=True):
    package_group: NotRequired[
        "capo_codeartifact.types.package_group_description.PackageGroupDescription"
    ]
    """<p>The package group that is associated with the requested package.</p>"""
    association_type: NotRequired[
        "capo_codeartifact.types.package_group_association_type.PackageGroupAssociationType"
    ]
    """<p>Describes the strength of the association between the package and package group. A strong match is also known as an exact match, and a weak match is known as a relative match.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssociatedPackageGroupResult:
    out: GetAssociatedPackageGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("packageGroup") is not None:
        import capo_codeartifact.types.package_group_description

        out["package_group"] = (
            capo_codeartifact.types.package_group_description._deserialize_json(
                data["packageGroup"]
            )
        )
    if data.get("associationType") is not None:
        import capo_codeartifact.types.package_group_association_type

        out["association_type"] = (
            capo_codeartifact.types.package_group_association_type._deserialize_json(
                data["associationType"]
            )
        )
    return out
