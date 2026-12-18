"""Generated from Smithy shape ``com.amazonaws.codeartifact#ListPackageVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.list_package_versions_max_results
    import capo_codeartifact.types.package_format
    import capo_codeartifact.types.package_name
    import capo_codeartifact.types.package_namespace
    import capo_codeartifact.types.package_version_origin_type
    import capo_codeartifact.types.package_version_sort_type
    import capo_codeartifact.types.package_version_status
    import capo_codeartifact.types.pagination_token
    import capo_codeartifact.types.repository_name


class ListPackageVersionsRequest(TypedDict, closed=True):
    domain: "capo_codeartifact.types.domain_name.DomainName"
    """<p> The name of the domain that contains the repository that contains the requested package versions. </p>"""
    domain_owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. </p>"""
    repository: "capo_codeartifact.types.repository_name.RepositoryName"
    """<p> The name of the repository that contains the requested package versions. </p>"""
    format: "capo_codeartifact.types.package_format.PackageFormat"
    """<p> The format of the package versions you want to list. </p>"""
    namespace: NotRequired["capo_codeartifact.types.package_namespace.PackageNamespace"]
    """<p>The namespace of the package that contains the requested package versions. The package component that specifies its namespace depends on its type. For example:</p> <note> <p>The namespace is required when deleting package versions of the following formats:</p> <ul> <li> <p>Maven</p> </li> <li> <p>Swift</p> </li> <li> <p>generic</p> </li> </ul> </note> <ul> <li> <p> The namespace of a Maven package version is its <code>groupId</code>. </p> </li> <li> <p> The namespace of an npm or Swift package version is its <code>scope</code>. </p> </li> <li> <p>The namespace of a generic package is its <code>namespace</code>.</p> </li> <li> <p> Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. </p> </li> </ul>"""
    package: "capo_codeartifact.types.package_name.PackageName"
    """<p> The name of the package for which you want to request package versions. </p>"""
    status: NotRequired[
        "capo_codeartifact.types.package_version_status.PackageVersionStatus"
    ]
    """<p> A string that filters the requested package versions by status. </p>"""
    sort_by: NotRequired[
        "capo_codeartifact.types.package_version_sort_type.PackageVersionSortType"
    ]
    """<p> How to sort the requested list of package versions. </p>"""
    max_results: NotRequired[
        "capo_codeartifact.types.list_package_versions_max_results.ListPackageVersionsMaxResults"
    ]
    """<p> The maximum number of results to return per page. </p>"""
    next_token: NotRequired["capo_codeartifact.types.pagination_token.PaginationToken"]
    """<p> The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    origin_type: NotRequired[
        "capo_codeartifact.types.package_version_origin_type.PackageVersionOriginType"
    ]
    """<p>The <code>originType</code> used to filter package versions. Only package versions with the provided <code>originType</code> will be returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPackageVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPackageVersionsRequest:
    out: ListPackageVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("domain") is not None:
        out["domain"] = data["domain"]
    else:
        out["domain"] = ""
    if data.get("domainOwner") is not None:
        out["domain_owner"] = data["domainOwner"]
    if data.get("repository") is not None:
        out["repository"] = data["repository"]
    else:
        out["repository"] = ""
    if data.get("format") is not None:
        import capo_codeartifact.types.package_format

        out["format"] = capo_codeartifact.types.package_format.deserialize_json(
            data["format"]
        )
    else:
        import typing

        out["format"] = typing.cast(
            "capo_codeartifact.types.package_format.PackageFormat", ""
        )
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("package") is not None:
        out["package"] = data["package"]
    else:
        out["package"] = ""
    if data.get("status") is not None:
        import capo_codeartifact.types.package_version_status

        out["status"] = capo_codeartifact.types.package_version_status.deserialize_json(
            data["status"]
        )
    if data.get("sortBy") is not None:
        import capo_codeartifact.types.package_version_sort_type

        out["sort_by"] = (
            capo_codeartifact.types.package_version_sort_type.deserialize_json(
                data["sortBy"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("originType") is not None:
        import capo_codeartifact.types.package_version_origin_type

        out["origin_type"] = (
            capo_codeartifact.types.package_version_origin_type.deserialize_json(
                data["originType"]
            )
        )
    return out
