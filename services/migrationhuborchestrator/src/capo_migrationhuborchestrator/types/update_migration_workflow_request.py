"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#UpdateMigrationWorkflowRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.step_input_parameters
    import capo_migrationhuborchestrator.types.string_list


class UpdateMigrationWorkflowRequest(TypedDict, closed=True):
    id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    """<p>The ID of the migration workflow.</p>"""
    name: NotRequired["str"]
    """<p>The name of the migration workflow.</p>"""
    description: NotRequired["str"]
    """<p>The description of the migration workflow.</p>"""
    input_parameters: NotRequired[
        "capo_migrationhuborchestrator.types.step_input_parameters.StepInputParameters"
    ]
    """<p>The input parameters required to update a migration workflow.</p>"""
    step_targets: NotRequired[
        "capo_migrationhuborchestrator.types.string_list.StringList"
    ]
    """<p>The servers on which a step will be run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMigrationWorkflowRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "input_parameters" in value:
        import capo_migrationhuborchestrator.types.step_input_parameters

        out["inputParameters"] = (
            capo_migrationhuborchestrator.types.step_input_parameters._serialize_json(
                value["input_parameters"]
            )
        )
    if "step_targets" in value:
        import capo_migrationhuborchestrator.types.string_list

        out["stepTargets"] = (
            capo_migrationhuborchestrator.types.string_list._serialize_json(
                value["step_targets"]
            )
        )
    return out


def _redact_sensitive(value: UpdateMigrationWorkflowRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_parameters" in value:
        out["input_parameters"] = "*** Sensitive Data Redacted ***"
    return out
