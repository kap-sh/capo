"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#CreateMigrationWorkflowRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.step_input_parameters
    import capo_migrationhuborchestrator.types.string_list
    import capo_migrationhuborchestrator.types.string_map


class CreateMigrationWorkflowRequest(TypedDict, closed=True):
    name: "str"
    """<p>The name of the migration workflow.</p>"""
    description: NotRequired["str"]
    """<p>The description of the migration workflow.</p>"""
    template_id: "str"
    """<p>The ID of the template.</p>"""
    application_configuration_id: NotRequired["str"]
    """<p>The configuration ID of the application configured in Application Discovery Service.</p>"""
    input_parameters: (
        "capo_migrationhuborchestrator.types.step_input_parameters.StepInputParameters"
    )
    """<p>The input parameters required to create a migration workflow.</p>"""
    step_targets: NotRequired[
        "capo_migrationhuborchestrator.types.string_list.StringList"
    ]
    """<p>The servers on which a step will be run.</p>"""
    tags: NotRequired["capo_migrationhuborchestrator.types.string_map.StringMap"]
    """<p>The tags to add on a migration workflow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMigrationWorkflowRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["templateId"] = value["template_id"]
    if "application_configuration_id" in value:
        out["applicationConfigurationId"] = value["application_configuration_id"]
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
    if "tags" in value:
        import capo_migrationhuborchestrator.types.string_map

        out["tags"] = capo_migrationhuborchestrator.types.string_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateMigrationWorkflowRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_parameters" in value:
        out["input_parameters"] = "*** Sensitive Data Redacted ***"
    return out
