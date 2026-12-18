"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetMatchingWorkflowInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name


class GetMatchingWorkflowInput(TypedDict, closed=True):
    workflow_name: "capo_entityresolution.types.entity_name.EntityName"
    """<p>The name of the workflow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetMatchingWorkflowInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMatchingWorkflowInput:
    out: GetMatchingWorkflowInput = {}  # type: ignore[typeddict-item]
    if data.get("workflowName") is not None:
        out["workflow_name"] = data["workflowName"]
    else:
        out["workflow_name"] = ""
    return out
