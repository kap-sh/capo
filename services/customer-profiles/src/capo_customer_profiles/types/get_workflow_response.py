"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetWorkflowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.status
    import capo_customer_profiles.types.string1_to255
    import capo_customer_profiles.types.timestamp
    import capo_customer_profiles.types.uuid
    import capo_customer_profiles.types.workflow_attributes
    import capo_customer_profiles.types.workflow_metrics
    import capo_customer_profiles.types.workflow_type


class GetWorkflowResponse(TypedDict, closed=True):
    workflow_id: NotRequired["capo_customer_profiles.types.uuid.uuid"]
    """<p>Unique identifier for the workflow.</p>"""
    workflow_type: NotRequired[
        "capo_customer_profiles.types.workflow_type.WorkflowType"
    ]
    """<p>The type of workflow. The only supported value is APPFLOW_INTEGRATION.</p>"""
    status: NotRequired["capo_customer_profiles.types.status.Status"]
    """<p>Status of workflow execution.</p>"""
    error_description: NotRequired[
        "capo_customer_profiles.types.string1_to255.string1To255"
    ]
    """<p>Workflow error messages during execution (if any).</p>"""
    start_date: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp that represents when workflow execution started.</p>"""
    last_updated_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp that represents when workflow execution last updated.</p>"""
    attributes: NotRequired[
        "capo_customer_profiles.types.workflow_attributes.WorkflowAttributes"
    ]
    """<p>Attributes provided for workflow execution.</p>"""
    metrics: NotRequired[
        "capo_customer_profiles.types.workflow_metrics.WorkflowMetrics"
    ]
    """<p>Workflow specific execution metrics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkflowResponse:
    out: GetWorkflowResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkflowId") is not None:
        out["workflow_id"] = data["WorkflowId"]
    if data.get("WorkflowType") is not None:
        import capo_customer_profiles.types.workflow_type

        out["workflow_type"] = (
            capo_customer_profiles.types.workflow_type._deserialize_json(
                data["WorkflowType"]
            )
        )
    if data.get("Status") is not None:
        import capo_customer_profiles.types.status

        out["status"] = capo_customer_profiles.types.status._deserialize_json(
            data["Status"]
        )
    if data.get("ErrorDescription") is not None:
        out["error_description"] = data["ErrorDescription"]
    if data.get("StartDate") is not None:
        import capo_customer_profiles.types.timestamp

        out["start_date"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["StartDate"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_updated_at"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    if data.get("Attributes") is not None:
        import capo_customer_profiles.types.workflow_attributes

        out["attributes"] = (
            capo_customer_profiles.types.workflow_attributes._deserialize_json(
                data["Attributes"]
            )
        )
    if data.get("Metrics") is not None:
        import capo_customer_profiles.types.workflow_metrics

        out["metrics"] = (
            capo_customer_profiles.types.workflow_metrics._deserialize_json(
                data["Metrics"]
            )
        )
    return out
