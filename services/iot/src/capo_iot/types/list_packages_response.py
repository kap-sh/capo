"""Generated from Smithy shape ``com.amazonaws.iot#ListPackagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.package_summary_list


class ListPackagesResponse(TypedDict, closed=True):
    package_summaries: NotRequired[
        "capo_iot.types.package_summary_list.PackageSummaryList"
    ]
    """<p>The software package summary.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPackagesResponse:
    out: ListPackagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("packageSummaries") is not None:
        import capo_iot.types.package_summary_list

        out["package_summaries"] = (
            capo_iot.types.package_summary_list._deserialize_json(
                data["packageSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
