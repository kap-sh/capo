"""Generated from Smithy shape ``com.amazonaws.servicecatalog#NotifyUpdateProvisionedProductEngineWorkflowResultInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.engine_workflow_failure_reason
    import capo_service_catalog.types.engine_workflow_status
    import capo_service_catalog.types.engine_workflow_token
    import capo_service_catalog.types.id
    import capo_service_catalog.types.idempotency_token
    import capo_service_catalog.types.record_outputs


class NotifyUpdateProvisionedProductEngineWorkflowResultInput(TypedDict, closed=True):
    workflow_token: (
        "capo_service_catalog.types.engine_workflow_token.EngineWorkflowToken"
    )
    """<p> The encrypted contents of the update engine execution payload that Service Catalog sends after the Terraform product update workflow starts. </p>"""
    record_id: "capo_service_catalog.types.id.Id"
    """<p> The identifier of the record. </p>"""
    status: "capo_service_catalog.types.engine_workflow_status.EngineWorkflowStatus"
    """<p> The status of the update engine execution. </p>"""
    failure_reason: NotRequired[
        "capo_service_catalog.types.engine_workflow_failure_reason.EngineWorkflowFailureReason"
    ]
    """<p> The reason why the update engine execution failed. </p>"""
    outputs: NotRequired["capo_service_catalog.types.record_outputs.RecordOutputs"]
    """<p> The output of the update engine execution. </p>"""
    idempotency_token: "capo_service_catalog.types.idempotency_token.IdempotencyToken"
    """<p> The idempotency token that identifies the update engine execution. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: NotifyUpdateProvisionedProductEngineWorkflowResultInput,
) -> dict:
    out: dict = {}
    out["WorkflowToken"] = value["workflow_token"]
    out["RecordId"] = value["record_id"]
    import capo_service_catalog.types.engine_workflow_status

    out["Status"] = (
        capo_service_catalog.types.engine_workflow_status._serialize_aws_json_1_1(
            value["status"]
        )
    )
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    if "outputs" in value:
        import capo_service_catalog.types.record_outputs

        out["Outputs"] = (
            capo_service_catalog.types.record_outputs._serialize_aws_json_1_1(
                value["outputs"]
            )
        )
    out["IdempotencyToken"] = value["idempotency_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(
    value: NotifyUpdateProvisionedProductEngineWorkflowResultInput,
) -> dict:
    out: dict = {}
    out["WorkflowToken"] = value["workflow_token"]
    out["RecordId"] = value["record_id"]
    import capo_service_catalog.types.engine_workflow_status

    out["Status"] = capo_service_catalog.types.engine_workflow_status._serialize_cbor(
        value["status"]
    )
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    if "outputs" in value:
        import capo_service_catalog.types.record_outputs

        out["Outputs"] = capo_service_catalog.types.record_outputs._serialize_cbor(
            value["outputs"]
        )
    out["IdempotencyToken"] = value["idempotency_token"]
    return out
