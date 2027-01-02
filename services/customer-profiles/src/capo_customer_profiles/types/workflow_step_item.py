"""Generated from Smithy shape ``com.amazonaws.customerprofiles#WorkflowStepItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.appflow_integration_workflow_step


class WorkflowStepItem(TypedDict, closed=True):
    appflow_integration: NotRequired[
        "capo_customer_profiles.types.appflow_integration_workflow_step.AppflowIntegrationWorkflowStep"
    ]
    """<p>Workflow step information specific to <code>APPFLOW_INTEGRATION</code> workflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowStepItem:
    out: WorkflowStepItem = {}  # type: ignore[typeddict-item]
    if data.get("AppflowIntegration") is not None:
        import capo_customer_profiles.types.appflow_integration_workflow_step

        out["appflow_integration"] = (
            capo_customer_profiles.types.appflow_integration_workflow_step._deserialize_json(
                data["AppflowIntegration"]
            )
        )
    return out
