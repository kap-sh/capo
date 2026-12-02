"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityProviderOutboundSignerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_configuration
    import capo_iam.types.workload_identity_outbound_signer_deletion_status_type


class DeleteWorkloadIdentityProviderOutboundSignerResponse(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The provider's Amazon Resource Name (ARN), exactly as specified in the request.</p>"""
    outbound_signer: "capo_iam.types.workload_identity_outbound_signer_configuration.WorkloadIdentityOutboundSignerConfiguration"
    """<p>The certificate authority whose signer was removed, exactly as specified in the request.</p>"""
    status: "capo_iam.types.workload_identity_outbound_signer_deletion_status_type.workloadIdentityOutboundSignerDeletionStatusType"
    """<p>The status of the deletion. The value is <code>SUCCEEDED</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteWorkloadIdentityProviderOutboundSignerResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityProviderArn",
            str(value["workload_identity_provider_arn"]),
        )
    )
    import capo_iam.types.workload_identity_outbound_signer_configuration

    capo_iam.types.workload_identity_outbound_signer_configuration.serialize_query(
        value["outbound_signer"], pairs, f"{key_prefix}OutboundSigner"
    )
    import capo_iam.types.workload_identity_outbound_signer_deletion_status_type

    capo_iam.types.workload_identity_outbound_signer_deletion_status_type.serialize_query(
        value["status"], pairs, f"{key_prefix}Status"
    )


def deserialize_query(
    el: Element,
) -> DeleteWorkloadIdentityProviderOutboundSignerResponse:
    out: DeleteWorkloadIdentityProviderOutboundSignerResponse = {}  # type: ignore[typeddict-item]
    child_workload_identity_provider_arn = el.find("WorkloadIdentityProviderArn")
    if child_workload_identity_provider_arn is not None:
        out["workload_identity_provider_arn"] = str(
            child_workload_identity_provider_arn.text or ""
        )
    else:
        out["workload_identity_provider_arn"] = ""
    child_outbound_signer = el.find("OutboundSigner")
    if child_outbound_signer is not None:
        import capo_iam.types.workload_identity_outbound_signer_configuration

        out["outbound_signer"] = (
            capo_iam.types.workload_identity_outbound_signer_configuration.deserialize_query(
                child_outbound_signer
            )
        )
    else:
        out["outbound_signer"] = {"$unknown": {"name": ""}}
    child_status = el.find("Status")
    if child_status is not None:
        import capo_iam.types.workload_identity_outbound_signer_deletion_status_type

        out["status"] = (
            capo_iam.types.workload_identity_outbound_signer_deletion_status_type.deserialize_query(
                child_status
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_iam.types.workload_identity_outbound_signer_deletion_status_type.workloadIdentityOutboundSignerDeletionStatusType",
            "",
        )
    return out
