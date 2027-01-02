"""Generated from Smithy shape ``com.amazonaws.codeartifact#ListSubPackageGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_summary_list
    import capo_codeartifact.types.pagination_token


class ListSubPackageGroupsResult(TypedDict, closed=True):
    package_groups: NotRequired[
        "capo_codeartifact.types.package_group_summary_list.PackageGroupSummaryList"
    ]
    """<p> A list of sub package groups for the requested package group. </p>"""
    next_token: NotRequired["capo_codeartifact.types.pagination_token.PaginationToken"]
    """<p> If there are additional results, this is the token for the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubPackageGroupsResult:
    out: ListSubPackageGroupsResult = {}  # type: ignore[typeddict-item]
    if data.get("packageGroups") is not None:
        import capo_codeartifact.types.package_group_summary_list

        out["package_groups"] = (
            capo_codeartifact.types.package_group_summary_list._deserialize_json(
                data["packageGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
