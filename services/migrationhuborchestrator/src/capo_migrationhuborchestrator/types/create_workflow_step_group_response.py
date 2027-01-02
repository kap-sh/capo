"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#CreateWorkflowStepGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_migrationhuborchestrator.types.string_list
    import capo_migrationhuborchestrator.types.tools_list


class CreateWorkflowStepGroupResponse(TypedDict, closed=True):
    workflow_id: NotRequired["str"]
    """<p>The ID of the migration workflow that contains the step group.</p>"""
    name: NotRequired["str"]
    """<p>The name of the step group.</p>"""
    id: NotRequired["str"]
    """<p>The ID of the step group.</p>"""
    description: NotRequired["str"]
    """<p>The description of the step group.</p>"""
    tools: NotRequired["capo_migrationhuborchestrator.types.tools_list.ToolsList"]
    """<p>List of AWS services utilized in a migration workflow.</p>"""
    next: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The next step group.</p>"""
    previous: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The previous step group.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The time at which the step group is created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWorkflowStepGroupResponse:
    out: CreateWorkflowStepGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("workflowId") is not None:
        out["workflow_id"] = data["workflowId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("tools") is not None:
        import capo_migrationhuborchestrator.types.tools_list

        out["tools"] = capo_migrationhuborchestrator.types.tools_list._deserialize_json(
            data["tools"]
        )
    if data.get("next") is not None:
        import capo_migrationhuborchestrator.types.string_list

        out["next"] = capo_migrationhuborchestrator.types.string_list._deserialize_json(
            data["next"]
        )
    if data.get("previous") is not None:
        import capo_migrationhuborchestrator.types.string_list

        out["previous"] = (
            capo_migrationhuborchestrator.types.string_list._deserialize_json(
                data["previous"]
            )
        )
    if data.get("creationTime") is not None:
        import capo_migrationhuborchestrator.types._prelude.timestamp

        out["creation_time"] = (
            capo_migrationhuborchestrator.types._prelude.timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    return out
