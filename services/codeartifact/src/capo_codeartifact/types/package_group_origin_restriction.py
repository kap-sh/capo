"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupOriginRestriction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.long_optional
    import capo_codeartifact.types.package_group_origin_restriction_mode
    import capo_codeartifact.types.package_group_reference


class PackageGroupOriginRestriction(TypedDict, closed=True):
    mode: NotRequired[
        "capo_codeartifact.types.package_group_origin_restriction_mode.PackageGroupOriginRestrictionMode"
    ]
    """<p>The package group origin restriction setting. If the value of <code>mode</code> is <code>ALLOW</code>, <code>ALLOW_SPECIFIC_REPOSITORIES</code>, or <code>BLOCK</code>, then the value of <code>effectiveMode</code> is the same. Otherwise, when the value is <code>INHERIT</code>, then the value of <code>effectiveMode</code> is the value of <code>mode</code> of the first parent group which does not have a value of <code>INHERIT</code>.</p>"""
    effective_mode: NotRequired[
        "capo_codeartifact.types.package_group_origin_restriction_mode.PackageGroupOriginRestrictionMode"
    ]
    """<p>The effective package group origin restriction setting. If the value of <code>mode</code> is <code>ALLOW</code>, <code>ALLOW_SPECIFIC_REPOSITORIES</code>, or <code>BLOCK</code>, then the value of <code>effectiveMode</code> is the same. Otherwise, when the value of <code>mode</code> is <code>INHERIT</code>, then the value of <code>effectiveMode</code> is the value of <code>mode</code> of the first parent group which does not have a value of <code>INHERIT</code>.</p>"""
    inherited_from: NotRequired[
        "capo_codeartifact.types.package_group_reference.PackageGroupReference"
    ]
    """<p>The parent package group that the package group origin restrictions are inherited from.</p>"""
    repositories_count: NotRequired[
        "capo_codeartifact.types.long_optional.LongOptional"
    ]
    """<p>The number of repositories in the allowed repository list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageGroupOriginRestriction:
    out: PackageGroupOriginRestriction = {}  # type: ignore[typeddict-item]
    if data.get("mode") is not None:
        import capo_codeartifact.types.package_group_origin_restriction_mode

        out["mode"] = (
            capo_codeartifact.types.package_group_origin_restriction_mode._deserialize_json(
                data["mode"]
            )
        )
    if data.get("effectiveMode") is not None:
        import capo_codeartifact.types.package_group_origin_restriction_mode

        out["effective_mode"] = (
            capo_codeartifact.types.package_group_origin_restriction_mode._deserialize_json(
                data["effectiveMode"]
            )
        )
    if data.get("inheritedFrom") is not None:
        import capo_codeartifact.types.package_group_reference

        out["inherited_from"] = (
            capo_codeartifact.types.package_group_reference._deserialize_json(
                data["inheritedFrom"]
            )
        )
    if data.get("repositoriesCount") is not None:
        out["repositories_count"] = data["repositoriesCount"]
    return out
