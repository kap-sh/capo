"""Generated from Smithy shape ``com.amazonaws.codeartifact#UpdatePackageGroupOriginConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.origin_restrictions
    import capo_codeartifact.types.package_group_allowed_repository_list
    import capo_codeartifact.types.package_group_pattern


class UpdatePackageGroupOriginConfigurationRequest(TypedDict, closed=True):
    domain: "capo_codeartifact.types.domain_name.DomainName"
    """<p> The name of the domain which contains the package group for which to update the origin configuration. </p>"""
    domain_owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. </p>"""
    package_group: "capo_codeartifact.types.package_group_pattern.PackageGroupPattern"
    """<p> The pattern of the package group for which to update the origin configuration. </p>"""
    restrictions: NotRequired[
        "capo_codeartifact.types.origin_restrictions.OriginRestrictions"
    ]
    """<p> The origin configuration settings that determine how package versions can enter repositories. </p>"""
    add_allowed_repositories: NotRequired[
        "capo_codeartifact.types.package_group_allowed_repository_list.PackageGroupAllowedRepositoryList"
    ]
    """<p>The repository name and restrictions to add to the allowed repository list of the specified package group.</p>"""
    remove_allowed_repositories: NotRequired[
        "capo_codeartifact.types.package_group_allowed_repository_list.PackageGroupAllowedRepositoryList"
    ]
    """<p>The repository name and restrictions to remove from the allowed repository list of the specified package group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePackageGroupOriginConfigurationRequest) -> dict:
    out: dict = {}
    if "restrictions" in value:
        import capo_codeartifact.types.origin_restrictions

        out["restrictions"] = (
            capo_codeartifact.types.origin_restrictions._serialize_json(
                value["restrictions"]
            )
        )
    if "add_allowed_repositories" in value:
        import capo_codeartifact.types.package_group_allowed_repository_list

        out["addAllowedRepositories"] = (
            capo_codeartifact.types.package_group_allowed_repository_list._serialize_json(
                value["add_allowed_repositories"]
            )
        )
    if "remove_allowed_repositories" in value:
        import capo_codeartifact.types.package_group_allowed_repository_list

        out["removeAllowedRepositories"] = (
            capo_codeartifact.types.package_group_allowed_repository_list._serialize_json(
                value["remove_allowed_repositories"]
            )
        )
    return out
