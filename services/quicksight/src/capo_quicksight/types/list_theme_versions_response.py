"""Generated from Smithy shape ``com.amazonaws.quicksight#ListThemeVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.theme_version_summary_list


class ListThemeVersionsResponse(TypedDict, closed=True):
    theme_version_summary_list: NotRequired[
        "capo_quicksight.types.theme_version_summary_list.ThemeVersionSummaryList"
    ]
    """<p>A structure containing a list of all the versions of the specified theme.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThemeVersionsResponse:
    out: ListThemeVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ThemeVersionSummaryList") is not None:
        import capo_quicksight.types.theme_version_summary_list

        out["theme_version_summary_list"] = (
            capo_quicksight.types.theme_version_summary_list._deserialize_json(
                data["ThemeVersionSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
