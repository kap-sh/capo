"""Generated from Smithy shape ``com.amazonaws.iot#ListPackageVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.package_version_summary_list


class ListPackageVersionsResponse(TypedDict, closed=True):
    package_version_summaries: NotRequired[
        "capo_iot.types.package_version_summary_list.PackageVersionSummaryList"
    ]
    """<p>Lists the package versions associated to the package.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPackageVersionsResponse:
    out: ListPackageVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("packageVersionSummaries") is not None:
        import capo_iot.types.package_version_summary_list

        out["package_version_summaries"] = (
            capo_iot.types.package_version_summary_list._deserialize_json(
                data["packageVersionSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
