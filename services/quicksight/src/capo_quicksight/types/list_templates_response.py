"""Generated from Smithy shape ``com.amazonaws.quicksight#ListTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.template_summary_list


class ListTemplatesResponse(TypedDict, closed=True):
    template_summary_list: NotRequired[
        "capo_quicksight.types.template_summary_list.TemplateSummaryList"
    ]
    """<p>A structure containing information about the templates in the list.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplatesResponse:
    out: ListTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplateSummaryList") is not None:
        import capo_quicksight.types.template_summary_list

        out["template_summary_list"] = (
            capo_quicksight.types.template_summary_list._deserialize_json(
                data["TemplateSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
