"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#GetTemplateStepGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_migrationhuborchestrator.types.step_group_status
    import capo_migrationhuborchestrator.types.string_list
    import capo_migrationhuborchestrator.types.tools_list


class GetTemplateStepGroupResponse(TypedDict, closed=True):
    template_id: NotRequired["str"]
    """<p>The ID of the template.</p>"""
    id: NotRequired["str"]
    """<p>The ID of the step group.</p>"""
    name: NotRequired["str"]
    """<p>The name of the step group.</p>"""
    description: NotRequired["str"]
    """<p>The description of the step group.</p>"""
    status: NotRequired[
        "capo_migrationhuborchestrator.types.step_group_status.StepGroupStatus"
    ]
    """<p>The status of the step group.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The time at which the step group was created.</p>"""
    last_modified_time: NotRequired["datetime.datetime"]
    """<p>The time at which the step group was last modified.</p>"""
    tools: NotRequired["capo_migrationhuborchestrator.types.tools_list.ToolsList"]
    """<p>List of AWS services utilized in a migration workflow.</p>"""
    previous: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The previous step group.</p>"""
    next: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The next step group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTemplateStepGroupResponse:
    out: GetTemplateStepGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("creationTime") is not None:
        import capo_migrationhuborchestrator.types._prelude.timestamp

        out["creation_time"] = (
            capo_migrationhuborchestrator.types._prelude.timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("lastModifiedTime") is not None:
        import capo_migrationhuborchestrator.types._prelude.timestamp

        out["last_modified_time"] = (
            capo_migrationhuborchestrator.types._prelude.timestamp._deserialize_json(
                data["lastModifiedTime"]
            )
        )
    if data.get("tools") is not None:
        import capo_migrationhuborchestrator.types.tools_list

        out["tools"] = capo_migrationhuborchestrator.types.tools_list._deserialize_json(
            data["tools"]
        )
    if data.get("previous") is not None:
        import capo_migrationhuborchestrator.types.string_list

        out["previous"] = (
            capo_migrationhuborchestrator.types.string_list._deserialize_json(
                data["previous"]
            )
        )
    if data.get("next") is not None:
        import capo_migrationhuborchestrator.types.string_list

        out["next"] = capo_migrationhuborchestrator.types.string_list._deserialize_json(
            data["next"]
        )
    return out
