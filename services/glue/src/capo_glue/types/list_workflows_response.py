"""Generated from Smithy shape ``com.amazonaws.glue#ListWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.workflow_names


class ListWorkflowsResponse(TypedDict, closed=True):
    workflows: NotRequired["capo_glue.types.workflow_names.WorkflowNames"]
    """<p>List of names of workflows in the account.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all workflow names have been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWorkflowsResponse:
    out: ListWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workflows") is not None:
        import capo_glue.types.workflow_names

        out["workflows"] = capo_glue.types.workflow_names._deserialize_aws_json_1_1(
            data["Workflows"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
