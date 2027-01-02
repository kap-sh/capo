"""Generated from Smithy shape ``com.amazonaws.iam#DisableWorkloadIdentityProviderOutboundSignerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_type_type


class DisableWorkloadIdentityProviderOutboundSignerRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider.</p>"""
    signer_type: "capo_iam.types.workload_identity_outbound_signer_type_type.workloadIdentityOutboundSignerTypeType"
    """<p>The credential format to disable. The value must be <code>X509</code>. IAM rejects <code>JWT</code>, because IAM manages the outbound signers for JWT credentials, and you cannot disable, enable or delete them.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisableWorkloadIdentityProviderOutboundSignerRequest,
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
    import capo_iam.types.workload_identity_outbound_signer_type_type

    capo_iam.types.workload_identity_outbound_signer_type_type._serialize_query(
        value["signer_type"], pairs, f"{key_prefix}SignerType"
    )
