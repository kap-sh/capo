"""Generated from Smithy shape ``com.amazonaws.datazone#ListEnvironmentActionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.list_environment_action_summaries
    import capo_datazone.types.pagination_token


class ListEnvironmentActionsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.list_environment_action_summaries.ListEnvironmentActionSummaries"
    ]
    """<p>The results of <code>ListEnvironmentActions</code>.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of environment actions is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of environment actions, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListEnvironmentActions</code> to list the next set of environment actions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEnvironmentActionsOutput:
    out: ListEnvironmentActionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.list_environment_action_summaries

        out["items"] = (
            capo_datazone.types.list_environment_action_summaries._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
