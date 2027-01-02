"""Generated from Smithy shape ``com.amazonaws.quicksight#ListTemplateVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.template_version_summary_list


class ListTemplateVersionsResponse(TypedDict, closed=True):
    template_version_summary_list: NotRequired[
        "capo_quicksight.types.template_version_summary_list.TemplateVersionSummaryList"
    ]
    """<p>A structure containing a list of all the versions of the specified template.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplateVersionsResponse:
    out: ListTemplateVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplateVersionSummaryList") is not None:
        import capo_quicksight.types.template_version_summary_list

        out["template_version_summary_list"] = (
            capo_quicksight.types.template_version_summary_list._deserialize_json(
                data["TemplateVersionSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
