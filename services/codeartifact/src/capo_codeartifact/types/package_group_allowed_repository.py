"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupAllowedRepository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_origin_restriction_type
    import capo_codeartifact.types.repository_name


class PackageGroupAllowedRepository(TypedDict, closed=True):
    repository_name: NotRequired[
        "capo_codeartifact.types.repository_name.RepositoryName"
    ]
    """<p> The name of the allowed repository. </p>"""
    origin_restriction_type: NotRequired[
        "capo_codeartifact.types.package_group_origin_restriction_type.PackageGroupOriginRestrictionType"
    ]
    """<p>The origin configuration restriction type of the allowed repository.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PackageGroupAllowedRepository) -> dict:
    out: dict = {}
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "origin_restriction_type" in value:
        import capo_codeartifact.types.package_group_origin_restriction_type

        out["originRestrictionType"] = (
            capo_codeartifact.types.package_group_origin_restriction_type._serialize_json(
                value["origin_restriction_type"]
            )
        )
    return out
