"""Generated from Smithy shape ``com.amazonaws.customerprofiles#WorkflowMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.appflow_integration_workflow_metrics


class WorkflowMetrics(TypedDict, closed=True):
    appflow_integration: NotRequired[
        "capo_customer_profiles.types.appflow_integration_workflow_metrics.AppflowIntegrationWorkflowMetrics"
    ]
    """<p>Workflow execution metrics for <code>APPFLOW_INTEGRATION</code> workflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowMetrics:
    out: WorkflowMetrics = {}  # type: ignore[typeddict-item]
    if data.get("AppflowIntegration") is not None:
        import capo_customer_profiles.types.appflow_integration_workflow_metrics

        out["appflow_integration"] = (
            capo_customer_profiles.types.appflow_integration_workflow_metrics._deserialize_json(
                data["AppflowIntegration"]
            )
        )
    return out
