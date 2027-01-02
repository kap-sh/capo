"""Generated from Smithy shape ``com.amazonaws.codeartifact#UpdatePackageVersionsStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.package_format
    import capo_codeartifact.types.package_name
    import capo_codeartifact.types.package_namespace
    import capo_codeartifact.types.package_version_list
    import capo_codeartifact.types.package_version_revision_map
    import capo_codeartifact.types.package_version_status
    import capo_codeartifact.types.repository_name


class UpdatePackageVersionsStatusRequest(TypedDict, closed=True):
    domain: "capo_codeartifact.types.domain_name.DomainName"
    """<p> The name of the domain that contains the repository that contains the package versions with a status to be updated. </p>"""
    domain_owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. </p>"""
    repository: "capo_codeartifact.types.repository_name.RepositoryName"
    """<p> The repository that contains the package versions with the status you want to update. </p>"""
    format: "capo_codeartifact.types.package_format.PackageFormat"
    """<p> A format that specifies the type of the package with the statuses to update. </p>"""
    namespace: NotRequired["capo_codeartifact.types.package_namespace.PackageNamespace"]
    """<p>The namespace of the package version to be updated. The package component that specifies its namespace depends on its type. For example:</p> <ul> <li> <p> The namespace of a Maven package version is its <code>groupId</code>. </p> </li> <li> <p> The namespace of an npm or Swift package version is its <code>scope</code>. </p> </li> <li> <p>The namespace of a generic package is its <code>namespace</code>.</p> </li> <li> <p> Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. </p> </li> </ul>"""
    package: "capo_codeartifact.types.package_name.PackageName"
    """<p> The name of the package with the version statuses to update. </p>"""
    versions: "capo_codeartifact.types.package_version_list.PackageVersionList"
    """<p> An array of strings that specify the versions of the package with the statuses to update. </p>"""
    version_revisions: NotRequired[
        "capo_codeartifact.types.package_version_revision_map.PackageVersionRevisionMap"
    ]
    """<p> A map of package versions and package version revisions. The map <code>key</code> is the package version (for example, <code>3.5.2</code>), and the map <code>value</code> is the package version revision. </p>"""
    expected_status: NotRequired[
        "capo_codeartifact.types.package_version_status.PackageVersionStatus"
    ]
    """<p> The package version’s expected status before it is updated. If <code>expectedStatus</code> is provided, the package version's status is updated only if its status at the time <code>UpdatePackageVersionsStatus</code> is called matches <code>expectedStatus</code>. </p>"""
    target_status: "capo_codeartifact.types.package_version_status.PackageVersionStatus"
    """<p> The status you want to change the package version status to. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePackageVersionsStatusRequest) -> dict:
    out: dict = {}
    import capo_codeartifact.types.package_version_list

    out["versions"] = capo_codeartifact.types.package_version_list._serialize_json(
        value["versions"]
    )
    if "version_revisions" in value:
        import capo_codeartifact.types.package_version_revision_map

        out["versionRevisions"] = (
            capo_codeartifact.types.package_version_revision_map._serialize_json(
                value["version_revisions"]
            )
        )
    if "expected_status" in value:
        import capo_codeartifact.types.package_version_status

        out["expectedStatus"] = (
            capo_codeartifact.types.package_version_status._serialize_json(
                value["expected_status"]
            )
        )
    import capo_codeartifact.types.package_version_status

    out["targetStatus"] = (
        capo_codeartifact.types.package_version_status._serialize_json(
            value["target_status"]
        )
    )
    return out
