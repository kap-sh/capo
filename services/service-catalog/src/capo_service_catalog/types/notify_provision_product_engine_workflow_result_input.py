"""Generated from Smithy shape ``com.amazonaws.servicecatalog#NotifyProvisionProductEngineWorkflowResultInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.engine_workflow_failure_reason
    import capo_service_catalog.types.engine_workflow_resource_identifier
    import capo_service_catalog.types.engine_workflow_status
    import capo_service_catalog.types.engine_workflow_token
    import capo_service_catalog.types.id
    import capo_service_catalog.types.idempotency_token
    import capo_service_catalog.types.record_outputs


class NotifyProvisionProductEngineWorkflowResultInput(TypedDict, closed=True):
    workflow_token: (
        "capo_service_catalog.types.engine_workflow_token.EngineWorkflowToken"
    )
    """<p> The encrypted contents of the provisioning engine execution payload that Service Catalog sends after the Terraform product provisioning workflow starts. </p>"""
    record_id: "capo_service_catalog.types.id.Id"
    """<p> The identifier of the record. </p>"""
    status: "capo_service_catalog.types.engine_workflow_status.EngineWorkflowStatus"
    """<p> The status of the provisioning engine execution. </p>"""
    failure_reason: NotRequired[
        "capo_service_catalog.types.engine_workflow_failure_reason.EngineWorkflowFailureReason"
    ]
    """<p> The reason why the provisioning engine execution failed. </p>"""
    resource_identifier: NotRequired[
        "capo_service_catalog.types.engine_workflow_resource_identifier.EngineWorkflowResourceIdentifier"
    ]
    """<p> The ID for the provisioned product resources that are part of a resource group. </p>"""
    outputs: NotRequired["capo_service_catalog.types.record_outputs.RecordOutputs"]
    """<p> The output of the provisioning engine execution. </p>"""
    idempotency_token: "capo_service_catalog.types.idempotency_token.IdempotencyToken"
    """<p> The idempotency token that identifies the provisioning engine execution. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: NotifyProvisionProductEngineWorkflowResultInput,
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
    if "resource_identifier" in value:
        import capo_service_catalog.types.engine_workflow_resource_identifier

        out["ResourceIdentifier"] = (
            capo_service_catalog.types.engine_workflow_resource_identifier._serialize_aws_json_1_1(
                value["resource_identifier"]
            )
        )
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
def _serialize_cbor(value: NotifyProvisionProductEngineWorkflowResultInput) -> dict:
    out: dict = {}
    out["WorkflowToken"] = value["workflow_token"]
    out["RecordId"] = value["record_id"]
    import capo_service_catalog.types.engine_workflow_status

    out["Status"] = capo_service_catalog.types.engine_workflow_status._serialize_cbor(
        value["status"]
    )
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    if "resource_identifier" in value:
        import capo_service_catalog.types.engine_workflow_resource_identifier

        out["ResourceIdentifier"] = (
            capo_service_catalog.types.engine_workflow_resource_identifier._serialize_cbor(
                value["resource_identifier"]
            )
        )
    if "outputs" in value:
        import capo_service_catalog.types.record_outputs

        out["Outputs"] = capo_service_catalog.types.record_outputs._serialize_cbor(
            value["outputs"]
        )
    out["IdempotencyToken"] = value["idempotency_token"]
    return out
