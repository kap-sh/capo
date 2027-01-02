"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#WorkflowStepOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.data_type
    import capo_migrationhuborchestrator.types.workflow_step_output_name
    import capo_migrationhuborchestrator.types.workflow_step_output_union


class WorkflowStepOutput(TypedDict, closed=True):
    name: NotRequired[
        "capo_migrationhuborchestrator.types.workflow_step_output_name.WorkflowStepOutputName"
    ]
    """<p>The name of the step.</p>"""
    data_type: NotRequired["capo_migrationhuborchestrator.types.data_type.DataType"]
    """<p>The data type of the output.</p>"""
    required: NotRequired["bool"]
    """<p>Determine if an output is required from a step.</p>"""
    value: NotRequired[
        "capo_migrationhuborchestrator.types.workflow_step_output_union.WorkflowStepOutputUnion"
    ]
    """<p>The value of the output.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowStepOutput) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "data_type" in value:
        out["dataType"] = value["data_type"]
    if "required" in value:
        out["required"] = value["required"]
    if "value" in value:
        import capo_migrationhuborchestrator.types.workflow_step_output_union

        out["value"] = (
            capo_migrationhuborchestrator.types.workflow_step_output_union._serialize_json(
                value["value"]
            )
        )
    return out


def _deserialize_json(data: dict) -> WorkflowStepOutput:
    out: WorkflowStepOutput = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("dataType") is not None:
        out["data_type"] = data["dataType"]
    if data.get("required") is not None:
        out["required"] = data["required"]
    if data.get("value") is not None:
        import capo_migrationhuborchestrator.types.workflow_step_output_union

        out["value"] = (
            capo_migrationhuborchestrator.types.workflow_step_output_union._deserialize_json(
                data["value"]
            )
        )
    return out
