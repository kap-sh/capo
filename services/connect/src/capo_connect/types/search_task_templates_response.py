"""Generated from Smithy shape ``com.amazonaws.connect#SearchTaskTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.task_template_search_summary_list


class SearchTaskTemplatesResponse(TypedDict, closed=True):
    task_templates: "capo_connect.types.task_template_search_summary_list.TaskTemplateSearchSummaryList"
    """<p>Information about the task templates.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of task templates which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchTaskTemplatesResponse:
    out: SearchTaskTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TaskTemplates") is not None:
        import capo_connect.types.task_template_search_summary_list

        out["task_templates"] = (
            capo_connect.types.task_template_search_summary_list._deserialize_json(
                data["TaskTemplates"]
            )
        )
    else:
        out["task_templates"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
