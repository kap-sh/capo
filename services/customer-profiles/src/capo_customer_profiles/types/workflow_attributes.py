"""Generated from Smithy shape ``com.amazonaws.customerprofiles#WorkflowAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.appflow_integration_workflow_attributes


class WorkflowAttributes(TypedDict, closed=True):
    appflow_integration: NotRequired[
        "capo_customer_profiles.types.appflow_integration_workflow_attributes.AppflowIntegrationWorkflowAttributes"
    ]
    """<p>Workflow attributes specific to <code>APPFLOW_INTEGRATION</code> workflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowAttributes:
    out: WorkflowAttributes = {}  # type: ignore[typeddict-item]
    if data.get("AppflowIntegration") is not None:
        import capo_customer_profiles.types.appflow_integration_workflow_attributes

        out["appflow_integration"] = (
            capo_customer_profiles.types.appflow_integration_workflow_attributes._deserialize_json(
                data["AppflowIntegration"]
            )
        )
    return out
