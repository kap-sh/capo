"""Generated from Smithy shape ``com.amazonaws.novaact#ListActsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_nova_act.types.max_results
    import capo_nova_act.types.next_token
    import capo_nova_act.types.sort_order
    import capo_nova_act.types.uuid_string
    import capo_nova_act.types.workflow_definition_name


class ListActsRequest(TypedDict, closed=True):
    workflow_definition_name: (
        "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName"
    )
    """<p>The name of the workflow definition containing the session.</p>"""
    workflow_run_id: NotRequired["capo_nova_act.types.uuid_string.UuidString"]
    """<p>The unique identifier of the workflow run containing the session.</p>"""
    session_id: NotRequired["capo_nova_act.types.uuid_string.UuidString"]
    """<p>The unique identifier of the session to list acts for.</p>"""
    max_results: NotRequired["capo_nova_act.types.max_results.MaxResults"]
    """<p>The maximum number of acts to return in a single response.</p>"""
    next_token: NotRequired["capo_nova_act.types.next_token.NextToken"]
    """<p>The token for retrieving the next page of results.</p>"""
    sort_order: NotRequired["capo_nova_act.types.sort_order.SortOrder"]
    """<p>The sort order for the returned acts (ascending or descending).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListActsRequest) -> dict:
    out: dict = {}
    if "sort_order" in value:
        import capo_nova_act.types.sort_order

        out["sortOrder"] = capo_nova_act.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
